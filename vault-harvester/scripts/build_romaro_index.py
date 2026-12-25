"""Build atomic SQLite FTS5 index (romaro_fts.db) + doc_games entity catalog + GAME_CATALOG_INDEX.md."""

from __future__ import annotations

import os
import sqlite3
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterator, List, Tuple

from game_entities import extract_game_mentions
from harvest_telemetry import TelemetryStore
from yoink_common import BUCKETS, FTS_DB_PATH, INDEX_DIR, atomic_write_text, file_lock

TEXT_EXTS = (".md", ".txt")
CHUNK_SIZE = 2000
CHUNK_OVERLAP = 200


def iter_corpus_files() -> Iterator[Tuple[str, Path]]:
    for bucket_name, bucket_dir in BUCKETS.items():
        if not bucket_dir.exists():
            continue
        for p in sorted(bucket_dir.rglob("*")):
            if p.is_file() and p.suffix.lower() in TEXT_EXTS:
                yield bucket_name, p


def extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines()[:10]:
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip() or fallback
    return fallback


def extract_source_url(text: str) -> str:
    for line in text.splitlines()[:12]:
        s = line.strip()
        if s.lower().startswith("source:"):
            return s.split(":", 1)[1].strip()
    return ""


def chunk_text(text: str) -> Iterator[Tuple[int, str]]:
    n = len(text)
    if n == 0:
        return
    start = 0
    idx = 0
    step = max(200, CHUNK_SIZE - CHUNK_OVERLAP)
    while start < n:
        yield idx, text[start : start + CHUNK_SIZE]
        idx += 1
        start += step


def build_index() -> None:
    try:
        with file_lock(INDEX_DIR / "fts_build.lock", timeout=2.0, stale_sec=300.0):
            _build_index_locked()
    except TimeoutError:
        print("[fts5] Another FTS5 build is currently in progress; skipping concurrent rebuild.")


def _build_index_locked() -> None:
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    tmp_db = FTS_DB_PATH.with_name(FTS_DB_PATH.name + ".tmp")
    tmp_db.unlink(missing_ok=True)

    conn = sqlite3.connect(str(tmp_db))
    cur = conn.cursor()
    cur.executescript(
        """
        PRAGMA journal_mode = OFF;
        PRAGMA synchronous = OFF;
        CREATE TABLE docs (
            id INTEGER PRIMARY KEY,
            bucket TEXT NOT NULL,
            path TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            source_url TEXT NOT NULL DEFAULT '',
            bytes INTEGER NOT NULL
        );
        CREATE TABLE chunks (
            id INTEGER PRIMARY KEY,
            doc_id INTEGER NOT NULL REFERENCES docs(id),
            chunk_idx INTEGER NOT NULL,
            content TEXT NOT NULL
        );
        CREATE TABLE doc_games (
            doc_id INTEGER NOT NULL REFERENCES docs(id),
            game_slug TEXT NOT NULL,
            game_name TEXT NOT NULL,
            mention_count INTEGER NOT NULL,
            in_title INTEGER NOT NULL
        );
        CREATE INDEX idx_doc_games_slug ON doc_games(game_slug);
        CREATE INDEX idx_doc_games_name ON doc_games(game_name);
        CREATE VIRTUAL TABLE chunks_fts USING fts5(
            title,
            bucket,
            content,
            content='chunks',
            content_rowid='id',
            tokenize='porter unicode61'
        );
        """
    )

    doc_count = 0
    chunk_count = 0
    canon_count = 0
    games_agg: Dict[str, Dict] = {}

    for bucket, fpath in iter_corpus_files():
        try:
            raw = fpath.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        if not raw.strip():
            continue

        title = extract_title(raw, fpath.stem)
        source_url = extract_source_url(raw)
        cur.execute(
            "INSERT INTO docs (bucket, path, title, source_url, bytes) VALUES (?, ?, ?, ?, ?)",
            (bucket, str(fpath), title, source_url, len(raw.encode("utf-8", errors="replace"))),
        )
        doc_id = cur.lastrowid
        doc_count += 1
        if bucket == "canon":
            canon_count += 1

        # Tag referenced games/franchises
        mentions = extract_game_mentions(title, raw)
        for slug, gname, mcount, in_title in mentions:
            cur.execute(
                "INSERT INTO doc_games (doc_id, game_slug, game_name, mention_count, in_title) VALUES (?, ?, ?, ?, ?)",
                (doc_id, slug, gname, mcount, in_title),
            )
            g_entry = games_agg.setdefault(
                slug,
                {"game": gname, "slug": slug, "total_docs": 0, "sources": defaultdict(int), "sample_titles": []},
            )
            g_entry["total_docs"] += 1
            g_entry["sources"][bucket] += 1
            if len(g_entry["sample_titles"]) < 5 and (in_title or bucket != "canon"):
                g_entry["sample_titles"].append(f"[{bucket}] {title[:90]}")

        for c_idx, c_text in chunk_text(raw):
            cur.execute(
                "INSERT INTO chunks (doc_id, chunk_idx, content) VALUES (?, ?, ?)",
                (doc_id, c_idx, c_text),
            )
            chunk_id = cur.lastrowid
            cur.execute(
                "INSERT INTO chunks_fts (rowid, title, bucket, content) VALUES (?, ?, ?, ?)",
                (chunk_id, title, bucket, c_text),
            )
            chunk_count += 1

    conn.commit()
    cur.execute("INSERT INTO chunks_fts(chunks_fts) VALUES('optimize')")
    conn.commit()
    conn.close()

    os.replace(tmp_db, FTS_DB_PATH)
    db_bytes = FTS_DB_PATH.stat().st_size

    games_list: List[Dict] = sorted(
        (
            {
                "game": v["game"],
                "slug": v["slug"],
                "total_docs": v["total_docs"],
                "sources": dict(v["sources"]),
                "sample_titles": v["sample_titles"],
            }
            for v in games_agg.values()
        ),
        key=lambda x: (-x["total_docs"], x["game"].lower()),
    )

    # Write GAME_CATALOG_INDEX.md
    cat_lines = [
        "# Romaro Database — Per-Game Educational Catalog",
        "",
        f"Total Indexed Documents: **{doc_count}** | Total Games Covered: **{len(games_list)}**",
        "",
        "| Game / Franchise | Total Docs | Sources Breakdown |",
        "| :--- | ---: | :--- |",
    ]
    for g in games_list:
        src_str = ", ".join(f"{k}: {v}" for k, v in sorted(g["sources"].items()))
        cat_lines.append(f"| **{g['game']}** | {g['total_docs']} | {src_str} |")
    atomic_write_text(INDEX_DIR / "GAME_CATALOG_INDEX.md", "\n".join(cat_lines) + "\n")

    # Update live telemetry
    telemetry = TelemetryStore()
    telemetry.update_section("canon", discovered_total=canon_count, downloaded_count=canon_count, est_total_bytes=telemetry.data["sections"]["canon"]["actual_bytes"], status="done")
    telemetry.set_index_stats(doc_count, chunk_count, db_bytes, games_list)
    telemetry.log("INDEX", "fts5", f"Indexed {doc_count} docs, {chunk_count} chunks, {len(games_list)} games ({db_bytes / (1024*1024):.2f} MB)")
    telemetry.flush()

    print(f"[fts5] Built {FTS_DB_PATH} ({db_bytes / (1024*1024):.2f} MB) — {doc_count} docs, {chunk_count} chunks, {len(games_list)} games covered.")


if __name__ == "__main__":
    build_index()
