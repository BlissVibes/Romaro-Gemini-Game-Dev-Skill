"""Fast (<50ms) SQLite FTS5 + Per-Game Lookup CLI with URL & Timestamp Citations for romaro_fts.db."""

from __future__ import annotations

import argparse
import os
import re
import sqlite3
import time
from pathlib import Path
from typing import Dict, List

import json
DEFAULT_DB = (
    Path(os.environ.get("ROMARO_VAULT_DIR") or Path(__file__).resolve().parent.parent).resolve()
    / "index"
    / "romaro_fts.db"
)
_TS_RE = re.compile(r"\[(\d{2}):(\d{2}):(\d{2})\]")
_LOC_RE = re.compile(r"---\s*\[(Page\s+\d+|Slide\s+\d+)\]\s*---", re.IGNORECASE)


def _has_source_url_column(conn: sqlite3.Connection) -> bool:
    cols = {r[1].lower() for r in conn.execute("PRAGMA table_info(docs)").fetchall()}
    return "source_url" in cols


def _extract_citation(source_url: str, chunk_text: str, match_pos: int) -> Dict[str, str]:
    """Extract nearest [HH:MM:SS] YouTube deep-link or [Page N]/[Slide N] locator."""
    src = (source_url or "").strip()
    locator = ""
    cite_url = src

    ts_matches = list(_TS_RE.finditer(chunk_text))
    if ts_matches:
        chosen = ts_matches[0]
        if match_pos >= 0:
            before = [m for m in ts_matches if m.start() <= match_pos]
            if before:
                chosen = before[-1]
        hh, mm, ss = int(chosen.group(1)), int(chosen.group(2)), int(chosen.group(3))
        total_sec = hh * 3600 + mm * 60 + ss
        locator = f"[{hh:02d}:{mm:02d}:{ss:02d}]"
        src_low = src.lower()
        if src and ("youtube.com/watch" in src_low or "youtu.be/" in src_low):
            sep = "&" if "?" in src else "?"
            cite_url = f"{src}{sep}t={total_sec}s"
        return {"source_url": src, "locator": locator, "cite_url": cite_url}

    loc_matches = list(_LOC_RE.finditer(chunk_text))
    if loc_matches:
        chosen_loc = loc_matches[0]
        if match_pos >= 0:
            before_loc = [m for m in loc_matches if m.start() <= match_pos]
            if before_loc:
                chosen_loc = before_loc[-1]
        locator = chosen_loc.group(1)

    return {"source_url": src, "locator": locator, "cite_url": cite_url}


def list_games(db_path: Path = DEFAULT_DB, limit: int = 100) -> List[Dict]:
    if not db_path.exists():
        raise FileNotFoundError(f"FTS5 index not found: {db_path}")
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        SELECT g.game_name, g.game_slug, COUNT(DISTINCT g.doc_id) AS doc_count,
               GROUP_CONCAT(DISTINCT d.bucket) AS buckets
        FROM doc_games g
        JOIN docs d ON d.id = g.doc_id
        GROUP BY g.game_slug
        ORDER BY doc_count DESC, LOWER(g.game_name) ASC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def query_by_game(game: str, query: str = "", bucket: str = "", limit: int = 20, db_path: Path = DEFAULT_DB) -> List[Dict]:
    if not db_path.exists():
        raise FileNotFoundError(f"FTS5 index not found: {db_path}")
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    src_sel = "COALESCE(d.source_url, '') AS source_url" if _has_source_url_column(conn) else "'' AS source_url"
    g_low = game.strip().lower()
    g_slug = "".join(ch if ch.isalnum() else "_" for ch in g_low).strip("_")

    sql = f"""
        SELECT DISTINCT d.id, d.bucket, d.title, d.path, {src_sel}, g.game_name, g.in_title, g.mention_count
        FROM doc_games g
        JOIN docs d ON d.id = g.doc_id
        WHERE (LOWER(g.game_name) LIKE ? OR LOWER(g.game_slug) LIKE ?)
    """
    params: list = [f"%{g_low}%", f"%{g_slug}%"]
    if bucket.strip():
        sql += " AND LOWER(d.bucket) LIKE ?"
        params.append(f"%{bucket.strip().lower()}%")
    if query.strip():
        sql += " AND d.id IN (SELECT c.doc_id FROM chunks_fts JOIN chunks c ON c.id = chunks_fts.rowid WHERE chunks_fts MATCH ?)"
        params.append(query.strip())
    sql += " ORDER BY g.in_title DESC, g.mention_count DESC, LOWER(d.bucket) ASC LIMIT ?"
    params.append(limit)

    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()

    if not rows:
        return query_fts(f"{game} {query}".strip(), bucket=bucket, limit=limit, db_path=db_path)
    return rows


def query_fts(query: str, bucket: str = "", limit: int = 8, db_path: Path = DEFAULT_DB) -> List[Dict]:
    if not db_path.exists():
        raise FileNotFoundError(f"FTS5 index not found: {db_path}")
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    src_sel = "COALESCE(d.source_url, '') AS source_url" if _has_source_url_column(conn) else "'' AS source_url"
    cur = conn.cursor()

    sql = f"""
        SELECT d.bucket, d.title, d.path, {src_sel}, c.chunk_idx, bm25(chunks_fts) AS score, c.content
        FROM chunks_fts
        JOIN chunks c ON c.id = chunks_fts.rowid
        JOIN docs d ON d.id = c.doc_id
        WHERE chunks_fts MATCH ?
    """
    params: list = [query]
    if bucket.strip():
        sql += " AND LOWER(d.bucket) LIKE ?"
        params.append(f"%{bucket.strip().lower()}%")
    sql += " ORDER BY score LIMIT ?"
    params.append(limit)

    try:
        rows = cur.execute(sql, params).fetchall()
    except sqlite3.OperationalError:
        tokens = [f'"{t}"' for t in query.replace('"', " ").split() if t.upper() not in ("AND", "OR", "NOT")]
        if not tokens:
            conn.close()
            raise
        params[0] = " OR ".join(tokens)
        rows = cur.execute(sql, params).fetchall()
    conn.close()

    out = []
    terms = [t.strip('"').lower() for t in query.split() if t.upper() not in ("AND", "OR", "NOT")]
    for r in rows:
        d = dict(r)
        text = d["content"]
        low = text.lower()
        pos = -1
        for t in terms:
            idx = low.find(t)
            if idx != -1 and (pos == -1 or idx < pos):
                pos = idx
        start = max(0, pos - 90) if pos != -1 else 0
        d["snip"] = ("... " if start > 0 else "") + text[start : start + 260].strip() + " ..."
        d.update(_extract_citation(d.get("source_url", ""), text, pos))
        out.append(d)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Romaro Game Design FTS5 Database & Per-Game Catalog.")
    parser.add_argument("query", nargs="*", help="FTS5 search query")
    parser.add_argument("-q", "--query-flag", dest="query_flag", default="")
    parser.add_argument("--game", default="", help="Pull all educational material for a specific game/franchise")
    parser.add_argument("--list-games", action="store_true", help="List all games covered in the database")
    parser.add_argument("--bucket", default="", help="Filter bucket (canon, youtube, gdcvault, studios, siggraph, archiveorg)")
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--db", default=str(DEFAULT_DB))
    args = parser.parse_args()

    dbp = Path(args.db)
    t0 = time.perf_counter()

    if args.list_games:
        games = list_games(dbp, limit=max(args.limit, 100))
        elapsed = (time.perf_counter() - t0) * 1000.0
        if args.json:
            print(json.dumps({"elapsed_ms": round(elapsed, 2), "games": games}, indent=2))
            return
        print(f"Games Covered ({len(games)}) | {elapsed:.1f} ms:\n")
        for g in games:
            print(f"- {g['game_name']} ({g['doc_count']} docs) [{g['buckets']}]")
        return

    q = (args.query_flag or " ".join(args.query)).strip()
    if args.game.strip():
        results = query_by_game(args.game, query=q, bucket=args.bucket, limit=args.limit, db_path=dbp)
        elapsed = (time.perf_counter() - t0) * 1000.0
        if args.json:
            print(json.dumps({"elapsed_ms": round(elapsed, 2), "game": args.game, "results": results}, indent=2, ensure_ascii=False))
            return
        print(f"Game Lookup: {args.game!r} | Hits: {len(results)} | Time: {elapsed:.1f} ms\n")
        for idx, r in enumerate(results, start=1):
            print(f"{idx}. [{r['bucket']}] {r['title']} (mentions={r.get('mention_count', '-')}, in_title={r.get('in_title', '-')})")
            if r.get("source_url"):
                print(f"   Source: {r['source_url']}")
            print(f"   Path: {r['path']}\n")
        return

    if not q:
        parser.error("Provide a search query, --game <name>, or --list-games.")

    results = query_fts(q, bucket=args.bucket, limit=args.limit, db_path=dbp)
    elapsed = (time.perf_counter() - t0) * 1000.0
    if args.json:
        print(json.dumps({"elapsed_ms": round(elapsed, 2), "results": results}, indent=2, ensure_ascii=False))
        return
    print(f"Query: {q!r} | Hits: {len(results)} | Time: {elapsed:.1f} ms\n")
    for idx, r in enumerate(results, start=1):
        print(f"{idx}. [{r['bucket']}] {r['title']} (chunk {r['chunk_idx']}, bm25={r['score']:.2f})")
        if r.get("cite_url") or r.get("locator"):
            loc = f" ({r['locator']})" if r.get("locator") else ""
            print(f"   Cite: {r.get('cite_url') or r.get('source_url') or '-'}{loc}")
        print(f"   Path: {r['path']}")
        body = r["content"] if args.full else r["snip"]
        print(f"   {body.replace(chr(10), ' ')}\n")


if __name__ == "__main__":
    main()
