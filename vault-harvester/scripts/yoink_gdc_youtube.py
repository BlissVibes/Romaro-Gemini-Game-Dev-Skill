"""Tier 2 Yoink harvester for @GDCFestivalofGaming YouTube transcripts using yt-dlp (--skip-download)."""

from __future__ import annotations

import argparse
import json
import re
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List

import yt_dlp

from build_romaro_index import build_index
from harvest_telemetry import TelemetryStore
from yoink_common import (
    BUCKETS,
    INDEX_DIR,
    ManifestStore,
    atomic_write_json,
    atomic_write_text,
    clean_vtt_to_md,
    slugify,
    transcribe_youtube_audio_whisper,
)

CHANNEL_URL = "https://www.youtube.com/@GDCFestivalofGaming/videos"
QUEUE_PATH = INDEX_DIR / "gdconf_youtube_queue.json"
_TS_RE = re.compile(r"\[\d{2}:\d{2}:\d{2}\]")


def _file_has_timestamps(md_path: Path) -> bool:
    """Return True if an existing transcript already contains [HH:MM:SS] caption timestamps."""
    try:
        sample = md_path.read_text(encoding="utf-8", errors="replace")[:6000]
        return bool(_TS_RE.search(sample))
    except OSError:
        return False


def load_or_fetch_catalog(scan_limit: int) -> List[Dict[str, Any]]:
    if QUEUE_PATH.exists():
        try:
            cached = json.loads(QUEUE_PATH.read_text(encoding="utf-8", errors="replace"))
            if isinstance(cached, list) and len(cached) > 25 and (scan_limit <= 0 or len(cached) >= scan_limit):
                return cached
        except Exception:
            pass

    opts: Dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "ignoreerrors": True,
    }
    if scan_limit > 0:
        opts["playlistend"] = scan_limit

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(CHANNEL_URL, download=False)
    entries = [e for e in (info or {}).get("entries", []) if e and e.get("id")]
    atomic_write_json(QUEUE_PATH, entries)
    return entries


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest English transcripts from @GDCFestivalofGaming YouTube.")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--scan-limit", type=int, default=0, help="0 = full channel")
    parser.add_argument("--filter", type=str, default="")
    parser.add_argument("--rebuild-every", type=int, default=75, help="Rebuild FTS5 every N newly saved transcripts (0 = disabled)")
    parser.add_argument("--set-idle-on-finish", action="store_true")
    parser.add_argument("--prescan", action="store_true")
    parser.add_argument("--no-whisper", action="store_true", help="Disable faster-whisper fallback for captionless videos")
    parser.add_argument("--whisper-only", action="store_true", help="Bypass /api/timedtext completely and transcribe audio directly via GPU faster-whisper")
    parser.add_argument("--whisper-model", type=str, default="", help="faster-whisper model (empty = auto-detect best local model)")
    args = parser.parse_args()

    manifest = ManifestStore()
    telemetry = TelemetryStore()
    entries = load_or_fetch_catalog(args.scan_limit)
    needle = args.filter.strip().lower()
    if needle:
        entries = [e for e in entries if needle in str(e.get("title", "")).lower()]

    telemetry.update_section(
        "gdc_youtube",
        discovered_total=len(entries),
        est_total_bytes=len(entries) * 140_000,
        status="prescanned" if args.prescan else "running",
    )
    telemetry.log("INFO", "gdc_youtube", f"Cataloged {len(entries)} @GDCFestivalofGaming videos")
    telemetry.flush()
    if args.prescan:
        return

    out_dir = BUCKETS["youtube"]
    out_dir.mkdir(parents=True, exist_ok=True)

    # Partition work: 1) forward new videos after cursor, 2) missed new videos before cursor, 3) backfill un-timestamped
    indexed_paths = []
    last_existing_idx = -1
    existing_on_disk = 0
    for i, entry in enumerate(entries):
        vid = entry["id"]
        title = str(entry.get("title") or vid)
        md_dest = out_dir / f"{slugify(title)}_{vid}.md"
        exists = md_dest.exists()
        if exists:
            last_existing_idx = i
            existing_on_disk += 1
        indexed_paths.append((i, entry, md_dest, exists))

    forward_after_cursor = [(entry, md_dest, False) for i, entry, md_dest, exists in indexed_paths if not exists and i > last_existing_idx]
    missed_before_cursor = [(entry, md_dest, False) for i, entry, md_dest, exists in indexed_paths if not exists and i <= last_existing_idx]
    backfill_queue = [(entry, md_dest, True) for _, entry, md_dest, exists in indexed_paths if exists and not _file_has_timestamps(md_dest)]
    work_queue = forward_after_cursor + missed_before_cursor + backfill_queue

    count = existing_on_disk
    newly_processed = 0
    skips = 0
    errs = 0
    consecutive_429 = 0

    telemetry.set_overall("running")
    telemetry.update_section("gdc_youtube", downloaded_count=count, status="running")
    telemetry.log(
        "INFO",
        "gdc_youtube",
        f"Queue: {len(forward_after_cursor)} forward new, {len(missed_before_cursor)} earlier missed, {len(backfill_queue)} timestamp backfill",
    )
    telemetry.flush()

    aborted_429 = False
    for entry, md_dest, is_backfill in work_queue:
        if args.limit > 0 and newly_processed >= args.limit:
            break
        vid = entry["id"]
        title = str(entry.get("title") or vid)
        item_id = f"yt_gdconf::{vid.lower()}"

        prefix = "[Backfill] " if is_backfill else ""
        telemetry.update_section("gdc_youtube", current_item=f"{prefix}{title[:40]}")
        telemetry.flush()

        video_url = f"https://www.youtube.com/watch?v={vid}"
        with tempfile.TemporaryDirectory() as tmpdir:
            vtts: List[Path] = []
            if not args.whisper_only:
                sub_opts = {
                    "quiet": True,
                    "no_warnings": True,
                    "skip_download": True,
                    "writesubtitles": True,
                    "writeautomaticsub": True,
                    "subtitleslangs": ["en"],
                    "subtitlesformat": "vtt",
                    "sleep_interval_subtitles": 2,
                    "outtmpl": str(Path(tmpdir) / "%(id)s.%(ext)s"),
                }
                downloaded_ok = False
                msg = ""
                for attempt, backoff in enumerate((20, 45, 90), start=1):
                    try:
                        with yt_dlp.YoutubeDL(sub_opts) as ydl:
                            ydl.download([video_url])
                        downloaded_ok = True
                        break
                    except Exception as exc:
                        msg = str(exc)
                        if "429" in msg and attempt < 3:
                            telemetry.log("WARN", "gdc_youtube", f"429 rate-limit on {vid} (attempt {attempt}/3); backing off {backoff}s")
                            telemetry.flush()
                            time.sleep(backoff)
                            continue
                        errs += 1
                        telemetry.log("ERR", "gdc_youtube", f"Failed {vid}: {msg[:120]}")
                        telemetry.update_section("gdc_youtube", error_count=errs)
                        telemetry.flush()
                        time.sleep(2.0)
                        break

                if not downloaded_ok:
                    if "429" in msg:
                        consecutive_429 += 1
                        if consecutive_429 >= 3:
                            telemetry.log(
                                "WARN",
                                "gdc_youtube",
                                "YouTube IP subtitle cooldown active (3 consecutive 429s) — stopping cleanly so cooldown resets. Re-run later to resume.",
                            )
                            telemetry.flush()
                            aborted_429 = True
                            break
                    else:
                        consecutive_429 = 0
                    continue
                consecutive_429 = 0
                vtts = list(Path(tmpdir).glob("*.vtt"))

            md_text = ""
            used_whisper = False
            if vtts:
                vtt_text = vtts[0].read_text(encoding="utf-8", errors="replace")
                md_text = clean_vtt_to_md(vtt_text, title=title, url=video_url, extra_meta={"VideoID": vid})
            elif args.whisper_only or not args.no_whisper:
                telemetry.update_section("gdc_youtube", current_item=f"[Whisper] {title[:36]}")
                telemetry.flush()
                try:
                    md_text = transcribe_youtube_audio_whisper(
                        video_url,
                        title=title,
                        tmpdir=Path(tmpdir),
                        extra_meta={"VideoID": vid},
                        model_size=args.whisper_model,
                    )
                    used_whisper = bool(md_text.strip())
                except Exception as exc:
                    errs += 1
                    telemetry.update_section("gdc_youtube", error_count=errs)
                    telemetry.log("WARN", "gdc_youtube", f"Whisper fallback failed for {vid}: {str(exc)[:120]}")
                    telemetry.flush()

            if not md_text.strip():
                skips += 1
                telemetry.update_section("gdc_youtube", skipped_count=skips)
                telemetry.flush()
                time.sleep(1.5)
                continue

            atomic_write_text(md_dest, md_text)
            manifest.record(
                item_id,
                {
                    "status": "ok",
                    "video_id": vid,
                    "title": title,
                    "file": str(md_dest),
                    "transcript_source": f"whisper:{args.whisper_model or 'auto'}" if used_whisper else "vtt",
                },
            )
            newly_processed += 1
            if not is_backfill:
                count += 1
            if used_whisper:
                tag = "[Whisper+Backfill]" if is_backfill else "[Whisper]"
                telemetry.log("OK", "gdc_youtube", f"{tag} Transcribed {md_dest.name}")
            elif is_backfill:
                telemetry.log("OK", "gdc_youtube", f"[Backfill] Upgraded timestamps: {md_dest.name}")
            else:
                telemetry.log("OK", "gdc_youtube", f"Saved {md_dest.name}")
            telemetry.update_section("gdc_youtube", downloaded_count=count, skipped_count=skips, error_count=errs)
            telemetry.flush()

            if args.rebuild_every > 0 and (newly_processed == 5 or newly_processed % args.rebuild_every == 0):
                try:
                    build_index()
                except Exception as exc:
                    telemetry.log("WARN", "gdc_youtube", f"Periodic FTS5 rebuild skipped: {exc}")
                    telemetry.flush()

            time.sleep(1.0 if used_whisper else 4.5)

    final_status = "paused_429" if aborted_429 else "done"
    telemetry.update_section("gdc_youtube", downloaded_count=count, skipped_count=skips, error_count=errs, status=final_status, current_item="")
    if args.set_idle_on_finish:
        telemetry.set_overall("idle")
        if aborted_429:
            telemetry.log("WARN", "orchestrator", "GDC YouTube paused on 429 cooldown; re-run later to resume.")
        else:
            telemetry.log("OK", "orchestrator", "GDC YouTube timestamped transcript harvest & backfill complete.")
    telemetry.flush()
    if args.rebuild_every > 0 and newly_processed > 0:
        try:
            build_index()
        except Exception:
            pass


if __name__ == "__main__":
    main()
