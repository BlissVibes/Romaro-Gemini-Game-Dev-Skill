"""Recover missing GDC YouTube transcripts from github.com/dklassic/GDC-transcript (.srt -> [HH:MM:SS] .md)."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict

from build_romaro_index import build_index
from harvest_telemetry import TelemetryStore
from yoink_common import (
    BUCKETS,
    INDEX_DIR,
    ManifestStore,
    atomic_write_text,
    clean_vtt_to_md,
    slugify,
)

REPO_URL = "https://github.com/dklassic/GDC-transcript.git"
QUEUE_PATH = INDEX_DIR / "gdconf_youtube_queue.json"
_SRT_TS_COMMA_RE = re.compile(r"(\d{1,2}:\d{2}:\d{2}),(\d{3})")
_VID_FROM_MD_RE = re.compile(r"_([a-z0-9_-]{11})\.md$", re.IGNORECASE)
_VID_FROM_SRT_RE = re.compile(r"([a-z0-9_-]{11})\.srt$", re.IGNORECASE)


def srt_to_vtt(srt_text: str) -> str:
    """Normalize SRT comma timestamps into VTT dot timestamps so clean_vtt_to_md parses cleanly."""
    normalized = _SRT_TS_COMMA_RE.sub(r"\1.\2", srt_text)
    return "WEBVTT\n\n" + normalized


def main() -> None:
    parser = argparse.ArgumentParser(description="Import missing GDC transcripts from dklassic/GDC-transcript.")
    parser.add_argument("--dry-run", action="store_true", help="Count recoverable talks without writing files")
    parser.add_argument("--no-index", action="store_true", help="Skip FTS5 rebuild after importing")
    parser.add_argument("--set-idle-on-finish", action="store_true")
    args = parser.parse_args()

    out_dir = BUCKETS["youtube"]
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = ManifestStore()
    telemetry = TelemetryStore()

    if not QUEUE_PATH.exists():
        raise FileNotFoundError(f"Missing queue file: {QUEUE_PATH}")

    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8", errors="replace"))
    queue_by_id: Dict[str, Dict[str, Any]] = {}
    for entry in queue:
        vid = str(entry.get("id") or "").strip()
        if vid:
            queue_by_id[vid.lower()] = entry

    existing_ids: set[str] = set()
    existing_count = 0
    for md in out_dir.glob("*.md"):
        existing_count += 1
        m = _VID_FROM_MD_RE.search(md.name)
        if m:
            existing_ids.add(m.group(1).lower())

    telemetry.set_overall("running")
    telemetry.update_section("gdc_youtube", status="running", current_item="Cloning dklassic/GDC-transcript...")
    telemetry.log("INFO", "gdc_youtube", f"Checking {REPO_URL} for missing GDC transcripts...")
    telemetry.flush()

    imported = 0
    skipped_empty = 0
    bonus_not_in_queue = 0
    with tempfile.TemporaryDirectory() as tmpdir_str:
        clone_dir = Path(tmpdir_str) / "gdc_transcript"
        subprocess.run(
            ["git", "clone", "--depth", "1", "--filter=blob:none", "--no-checkout", REPO_URL, str(clone_dir)],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(clone_dir), "sparse-checkout", "set", "static/src/subtitle"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(clone_dir), "checkout"],
            check=True,
        )

        srt_dir = clone_dir / "static" / "src" / "subtitle"
        srt_files = sorted(srt_dir.glob("*.srt"), key=lambda p: p.name.lower())
        print(f"[dklassic] Found {len(srt_files)} SRT files in sparse checkout")

        for srt_path in srt_files:
            m = _VID_FROM_SRT_RE.search(srt_path.name)
            if not m:
                continue
            vid_low = m.group(1).lower()
            if vid_low in existing_ids:
                continue
            if vid_low not in queue_by_id:
                bonus_not_in_queue += 1
                continue

            entry = queue_by_id[vid_low]
            vid = str(entry["id"])
            title = " ".join(str(entry.get("title") or vid).split())
            video_url = f"https://www.youtube.com/watch?v={vid}"
            md_dest = out_dir / f"{slugify(title)}_{vid}.md"

            if args.dry_run:
                imported += 1
                continue

            raw_srt = srt_path.read_text(encoding="utf-8", errors="replace")
            md_text = clean_vtt_to_md(
                srt_to_vtt(raw_srt),
                title=title,
                url=video_url,
                extra_meta={"VideoID": vid, "TranscriptSource": "dklassic/GDC-transcript (Whisper SRT)"},
            )
            if len(md_text.strip()) < 80:
                skipped_empty += 1
                continue

            atomic_write_text(md_dest, md_text)
            manifest.record(
                f"yt_gdconf::{vid_low}",
                {
                    "status": "ok",
                    "video_id": vid,
                    "title": title,
                    "file": str(md_dest),
                    "transcript_source": "github:dklassic/GDC-transcript",
                },
            )
            existing_ids.add(vid_low)
            imported += 1

    total_on_disk = existing_count if args.dry_run else len(list(out_dir.glob("*.md")))
    print(
        f"[summary] imported={imported} skipped_empty={skipped_empty} "
        f"bonus_not_in_queue={bonus_not_in_queue} total_on_disk={total_on_disk} dry_run={args.dry_run}"
    )

    telemetry.update_section(
        "gdc_youtube",
        downloaded_count=total_on_disk,
        status="done",
        current_item="",
    )
    telemetry.log(
        "OK",
        "gdc_youtube",
        f"[dklassic] Imported {imported} missing GDC Whisper SRT transcripts (total={total_on_disk}/{len(queue_by_id)}, skipped_empty={skipped_empty}, bonus_not_in_queue={bonus_not_in_queue})",
    )
    if args.set_idle_on_finish:
        telemetry.set_overall("idle")
    telemetry.flush()

    if not args.dry_run and not args.no_index and imported > 0:
        build_index()


if __name__ == "__main__":
    main()
