"""Yoink harvester for timestamped English transcripts from game-dev YouTube channels."""

from __future__ import annotations

import argparse
import json
import re
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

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
    utc_now_iso,
)

SECTION_KEY = "youtube_extra"
QUEUE_PATH = INDEX_DIR / "youtube_extra_queue.json"
POLITE_SLEEP_SEC = 4.0
BACKOFF_SECONDS = (20, 45)
SUB_LANGS = ["en", "en-US", "en-GB", "en-orig"]
_TS_RE = re.compile(r"\[\d{2}:\d{2}:\d{2}\]")

CHANNELS: List[Dict[str, str]] = [
    {
        "slug": "sora_sakurai_en",
        "name": "Masahiro Sakurai on Creating Games",
        "url": "https://www.youtube.com/@sora_sakurai_en/videos",
    },
    {
        "slug": "ai_and_games",
        "name": "AI and Games",
        "url": "https://www.youtube.com/@AIandGames/videos",
    },
    {
        "slug": "gmtk",
        "name": "Game Maker's Toolkit",
        "url": "https://www.youtube.com/@GMTK/videos",
    },
    {
        "slug": "noclip",
        "name": "Noclip",
        "url": "https://www.youtube.com/@NoclipDocs/videos",
    },
    {
        "slug": "new_frame_plus",
        "name": "New Frame Plus",
        "url": "https://www.youtube.com/@NewFramePlus/videos",
    },
    {
        "slug": "steamworks_dev",
        "name": "Steamworks / Steam Dev Days",
        "url": "https://www.youtube.com/@SteamworksDev/videos",
    },
]


def _file_has_timestamps(md_path: Path) -> bool:
    """Return True if an existing transcript contains [HH:MM:SS] caption timestamps."""
    try:
        sample = md_path.read_text(encoding="utf-8", errors="replace")[:8000]
        return bool(_TS_RE.search(sample))
    except OSError:
        return False


def _is_rate_limit_error(msg: str) -> bool:
    low = msg.lower()
    return "429" in low or "too many requests" in low


def _pick_best_vtt(vtts: List[Path]) -> Optional[Path]:
    """Select the preferred English VTT file using case-insensitive matching."""
    if not vtts:
        return None
    priority_suffixes = (".en.vtt", ".en-orig.vtt", ".en-us.vtt", ".en-gb.vtt")
    for suffix in priority_suffixes:
        for path in vtts:
            if path.name.lower().endswith(suffix):
                return path
    return sorted(vtts, key=lambda p: p.name.lower())[0]


def _format_transcript_md(vtt_text: str, title: str, video_url: str) -> str:
    """Convert VTT via clean_vtt_to_md and guarantee exact header + [HH:MM:SS] body."""
    md_text = clean_vtt_to_md(vtt_text, title=title, url=video_url)
    expected_prefix = f"# {title}\nSource: {video_url}\n\n"
    single_nl_prefix = f"# {title}\nSource: {video_url}\n"
    if md_text.startswith(single_nl_prefix) and not md_text.startswith(expected_prefix):
        return expected_prefix + md_text[len(single_nl_prefix):]
    if md_text.startswith(expected_prefix):
        return md_text
    lines = md_text.splitlines()
    body_start = 0
    for idx, line in enumerate(lines):
        if _TS_RE.search(line):
            body_start = idx
            break
    body = "\n".join(lines[body_start:]).strip()
    return expected_prefix + (body + "\n" if body else "")


def _fetch_channel_flat(url: str, slug: str, telemetry: TelemetryStore) -> Dict[str, Any]:
    """Fetch flat playlist entries for one YouTube channel with 429 backoff."""
    opts: Dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "ignoreerrors": True,
    }
    max_attempts = len(BACKOFF_SECONDS) + 1
    last_err = ""
    for attempt in range(1, max_attempts + 1):
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url, download=False)
            raw_entries = (info or {}).get("entries") or []
            seen_ids: set[str] = set()
            entries: List[Dict[str, str]] = []
            for item in raw_entries:
                if not isinstance(item, dict):
                    continue
                vid = str(item.get("id") or "").strip()
                if not vid:
                    continue
                vid_low = vid.lower()
                if vid_low in seen_ids:
                    continue
                seen_ids.add(vid_low)
                title = " ".join(str(item.get("title") or vid).split())
                entries.append(
                    {
                        "id": vid,
                        "title": title,
                        "url": f"https://www.youtube.com/watch?v={vid}",
                        "channel_slug": slug,
                    }
                )
            if not entries:
                return {"status": "error", "error": "no video entries returned", "entries": []}
            return {"status": "ok", "error": "", "entries": entries}
        except Exception as exc:
            last_err = str(exc)
            if _is_rate_limit_error(last_err) and attempt <= len(BACKOFF_SECONDS):
                backoff = BACKOFF_SECONDS[attempt - 1]
                telemetry.log(
                    "WARN",
                    SECTION_KEY,
                    f"429 rate-limit cataloging {slug} (attempt {attempt}/{max_attempts}); backing off {backoff}s",
                )
                telemetry.flush()
                time.sleep(backoff)
                continue
            break
    return {"status": "error", "error": last_err[:200] or "unknown catalog error", "entries": []}


def load_or_fetch_catalog(telemetry: TelemetryStore, refresh: bool = False) -> Dict[str, Any]:
    """Load cached flat channel catalog or scan channels via yt-dlp --flat-playlist."""
    cached_channels: Dict[str, Any] = {}
    if QUEUE_PATH.exists() and not refresh:
        try:
            loaded = json.loads(QUEUE_PATH.read_text(encoding="utf-8", errors="replace"))
            if isinstance(loaded, dict) and isinstance(loaded.get("channels"), dict):
                cached_channels = loaded["channels"]
        except Exception:
            cached_channels = {}

    result_channels: Dict[str, Any] = {}
    fetched_any = False
    for idx, ch in enumerate(CHANNELS):
        slug = ch["slug"]
        cached = cached_channels.get(slug)
        if (
            not refresh
            and isinstance(cached, dict)
            and str(cached.get("status", "")).lower() == "ok"
            and isinstance(cached.get("entries"), list)
            and len(cached["entries"]) > 0
        ):
            result_channels[slug] = cached
            continue

        if fetched_any:
            time.sleep(POLITE_SLEEP_SEC)
        fetched_any = True

        telemetry.update_section(SECTION_KEY, current_item=f"Cataloging {slug}")
        telemetry.flush()

        res = _fetch_channel_flat(ch["url"], slug, telemetry)
        entries = res["entries"]
        result_channels[slug] = {
            "slug": slug,
            "name": ch["name"],
            "url": ch["url"],
            "status": res["status"],
            "error": res["error"],
            "count": len(entries),
            "entries": entries,
        }
        if res["status"] == "ok":
            telemetry.log("INFO", SECTION_KEY, f"Cataloged {slug}: {len(entries)} videos ({ch['name']})")
        else:
            telemetry.log("ERR", SECTION_KEY, f"Catalog failed for {slug} ({ch['url']}): {res['error']}")
        telemetry.flush()
        print(f"[catalog] {slug}: status={res['status']} count={len(entries)} {res['error']}".strip())

    catalog = {
        "updated_at": utc_now_iso(),
        "channels": result_channels,
    }
    atomic_write_json(QUEUE_PATH, catalog)
    return catalog


def _download_vtt(video_url: str, tmpdir: Path, slug: str, vid: str, telemetry: TelemetryStore) -> str:
    """Download English VTT subtitles for one video. Returns 'ok', '429', or 'error'."""
    sub_opts: Dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": SUB_LANGS,
        "subtitlesformat": "vtt",
        "sleep_interval_subtitles": 2,
        "outtmpl": str(tmpdir / "%(id)s.%(ext)s"),
    }
    max_attempts = len(BACKOFF_SECONDS) + 1
    saw_429 = False
    for attempt in range(1, max_attempts + 1):
        try:
            with yt_dlp.YoutubeDL(sub_opts) as ydl:
                ydl.download([video_url])
            return "ok"
        except Exception as exc:
            msg = str(exc)
            if _is_rate_limit_error(msg):
                saw_429 = True
                if attempt <= len(BACKOFF_SECONDS):
                    backoff = BACKOFF_SECONDS[attempt - 1]
                    telemetry.log(
                        "WARN",
                        SECTION_KEY,
                        f"429 rate-limit on {slug}/{vid} (attempt {attempt}/{max_attempts}); backing off {backoff}s",
                    )
                    telemetry.flush()
                    time.sleep(backoff)
                    continue
            telemetry.log("ERR", SECTION_KEY, f"Failed {slug}/{vid}: {msg[:140]}")
            return "429" if saw_429 else "error"
    return "429" if saw_429 else "error"


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest timestamped English transcripts from dev YouTube channels.")
    parser.add_argument("--limit-per-channel", type=int, default=0, help="Max newly saved transcripts per channel (0 = all)")
    parser.add_argument("--prescan", action="store_true", help="Catalog channels only and update telemetry without downloading")
    parser.add_argument("--set-idle-on-finish", action="store_true", help="Set overall_state=idle when finished")
    parser.add_argument("--refresh-catalog", action="store_true", help="Force re-fetch of flat playlist catalog")
    parser.add_argument("--no-whisper", action="store_true", help="Disable faster-whisper fallback for captionless videos")
    parser.add_argument("--whisper-only", action="store_true", help="Bypass /api/timedtext completely and transcribe audio directly via GPU faster-whisper")
    parser.add_argument("--whisper-model", type=str, default="", help="faster-whisper model (empty = auto-detect best local model)")
    parser.add_argument("--rebuild-every", type=int, default=50, help="Rebuild FTS5 every N newly saved transcripts (0 = disabled)")
    args = parser.parse_args()

    manifest = ManifestStore(namespace=SECTION_KEY)
    telemetry = TelemetryStore()
    telemetry.update_section(SECTION_KEY, status="running")
    telemetry.flush()

    catalog = load_or_fetch_catalog(telemetry, refresh=args.refresh_catalog)
    channels_data: Dict[str, Any] = catalog.get("channels", {})

    discovered_total = sum(len((channels_data.get(ch["slug"]) or {}).get("entries", [])) for ch in CHANNELS)
    telemetry.update_section(
        SECTION_KEY,
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * 95_000,
        status="prescanned" if args.prescan else "running",
        current_item="",
    )
    telemetry.log("INFO", SECTION_KEY, f"Total dev YouTube catalog: {discovered_total} videos across {len(CHANNELS)} channels")
    telemetry.flush()

    if args.prescan:
        for ch in CHANNELS:
            cinfo = channels_data.get(ch["slug"]) or {}
            print(f"  {ch['slug']}: {len(cinfo.get('entries', []))} videos (status={cinfo.get('status')})")
        return

    base_dir = BUCKETS["youtube_extra"]
    base_dir.mkdir(parents=True, exist_ok=True)

    existing_total = 0
    channel_queues: List[tuple[Dict[str, str], int, List[tuple[Dict[str, Any], Path, bool]]]] = []

    for ch in CHANNELS:
        slug = ch["slug"]
        ch_dir = base_dir / slug
        ch_dir.mkdir(parents=True, exist_ok=True)
        entries = (channels_data.get(slug) or {}).get("entries", [])
        ch_existing = 0
        work: List[tuple[Dict[str, Any], Path, bool]] = []
        for entry in entries:
            vid = str(entry.get("id") or "").strip()
            if not vid:
                continue
            title = " ".join(str(entry.get("title") or vid).split())
            md_dest = ch_dir / f"{slugify(title)}_{vid}.md"
            if md_dest.exists() and _file_has_timestamps(md_dest):
                existing_total += 1
                ch_existing += 1
                item_id = f"yt_extra::{slug.lower()}::{vid.lower()}"
                if not manifest.is_fresh(item_id):
                    manifest.record(
                        item_id,
                        {"status": "ok", "channel": slug, "video_id": vid, "title": title, "file": str(md_dest)},
                    )
                continue
            is_backfill = md_dest.exists() and not _file_has_timestamps(md_dest)
            work.append((entry, md_dest, is_backfill))
        channel_queues.append((ch, ch_existing, work))

    count = existing_total
    newly_saved_total = 0
    skips = 0
    errs = 0
    per_channel_stats: Dict[str, Dict[str, int]] = {}

    telemetry.set_overall("running")
    telemetry.update_section(
        SECTION_KEY,
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * 95_000,
        downloaded_count=count,
        skipped_count=skips,
        error_count=errs,
        status="running",
    )
    telemetry.flush()

    for ch, ch_existing, work in channel_queues:
        slug = ch["slug"]
        entries = (channels_data.get(slug) or {}).get("entries", [])
        ch_saved = 0
        ch_skipped = 0
        ch_errors = 0
        ch_attempted = 0
        consecutive_429 = 0

        if not entries:
            per_channel_stats[slug] = {"discovered": 0, "existing": 0, "downloaded": 0, "skipped": 0, "errors": 1}
            continue

        for entry, md_dest, is_backfill in work:
            if args.limit_per_channel > 0 and (ch_existing + ch_attempted) >= args.limit_per_channel:
                break

            vid = str(entry["id"])
            title = " ".join(str(entry.get("title") or vid).split())
            video_url = f"https://www.youtube.com/watch?v={vid}"
            item_id = f"yt_extra::{slug.lower()}::{vid.lower()}"
            ch_attempted += 1

            prefix = "[Backfill] " if is_backfill else ""
            telemetry.update_section(SECTION_KEY, current_item=f"{prefix}[{slug}] {title[:36]}")
            telemetry.flush()

            with tempfile.TemporaryDirectory() as tmpdir_str:
                tmpdir = Path(tmpdir_str)
                vtt_path = None
                if not args.whisper_only:
                    dl_status = _download_vtt(video_url, tmpdir, slug, vid, telemetry)
                    if dl_status != "ok":
                        errs += 1
                        ch_errors += 1
                        telemetry.update_section(SECTION_KEY, error_count=errs)
                        telemetry.flush()
                        if dl_status == "429":
                            consecutive_429 += 1
                            if consecutive_429 == 3:
                                telemetry.log("WARN", SECTION_KEY, f"3 consecutive 429s on {slug}; cooling down 30s")
                                telemetry.flush()
                                time.sleep(30.0)
                            elif consecutive_429 >= 5:
                                telemetry.log("WARN", SECTION_KEY, f"Stopping {slug} batch after {consecutive_429} consecutive 429s")
                                telemetry.flush()
                                time.sleep(POLITE_SLEEP_SEC)
                                break
                        else:
                            consecutive_429 = 0
                        time.sleep(POLITE_SLEEP_SEC)
                        continue

                    consecutive_429 = 0
                    vtts = [p for p in tmpdir.iterdir() if p.is_file() and p.name.lower().endswith(".vtt")]
                    vtt_path = _pick_best_vtt(vtts)

                md_text = ""
                used_whisper = False
                if vtt_path is not None:
                    vtt_text = vtt_path.read_text(encoding="utf-8", errors="replace")
                    md_text = _format_transcript_md(vtt_text, title=title, video_url=video_url)

                if (vtt_path is None or not _TS_RE.search(md_text)) and (args.whisper_only or not args.no_whisper):
                    telemetry.update_section(SECTION_KEY, current_item=f"[Whisper] [{slug}] {title[:30]}")
                    telemetry.flush()
                    try:
                        md_text = transcribe_youtube_audio_whisper(
                            video_url,
                            title=title,
                            tmpdir=tmpdir,
                            extra_meta={"Channel": ch["name"], "VideoID": vid},
                            model_size=args.whisper_model,
                        )
                        used_whisper = bool(md_text.strip() and _TS_RE.search(md_text))
                    except Exception as exc:
                        errs += 1
                        ch_errors += 1
                        telemetry.update_section(SECTION_KEY, error_count=errs)
                        telemetry.log("WARN", SECTION_KEY, f"Whisper fallback failed for {slug}/{vid}: {str(exc)[:120]}")
                        telemetry.flush()

                if not _TS_RE.search(md_text):
                    skips += 1
                    ch_skipped += 1
                    telemetry.log("WARN", SECTION_KEY, f"No English VTT/Whisper transcript for {slug}/{vid} ({title[:50]})")
                    telemetry.update_section(SECTION_KEY, skipped_count=skips)
                    telemetry.flush()
                    print(f"[skip] {slug}/{vid}: no English transcript")
                    time.sleep(POLITE_SLEEP_SEC)
                    continue

                if used_whisper:
                    telemetry.log("OK", SECTION_KEY, f"[Whisper] Transcribed {slug}/{vid}")

                atomic_write_text(md_dest, md_text)
                manifest.record(
                    item_id,
                    {"status": "ok", "channel": slug, "video_id": vid, "title": title, "file": str(md_dest)},
                )
                newly_saved_total += 1
                ch_saved += 1
                if not is_backfill:
                    count += 1
                telemetry.log("OK", SECTION_KEY, f"Saved {slug}/{md_dest.name}")
                telemetry.update_section(
                    SECTION_KEY,
                    downloaded_count=count,
                    skipped_count=skips,
                    error_count=errs,
                )
                telemetry.flush()
                print(f"[ok] {slug}/{md_dest.name} ({md_dest.stat().st_size} bytes)")
                if args.rebuild_every > 0 and newly_saved_total % args.rebuild_every == 0:
                    try:
                        build_index()
                    except Exception as exc:
                        telemetry.log("WARN", SECTION_KEY, f"Periodic FTS5 rebuild skipped: {exc}")
                        telemetry.flush()
                time.sleep(1.0 if used_whisper else POLITE_SLEEP_SEC)

        per_channel_stats[slug] = {
            "discovered": len(entries),
            "existing": ch_existing,
            "downloaded": ch_saved,
            "skipped": ch_skipped,
            "errors": ch_errors,
        }
        print(
            f"[channel] {slug}: discovered={len(entries)}, existing={ch_existing}, "
            f"newly_downloaded={ch_saved}, skipped={ch_skipped}, errors={ch_errors}"
        )

    telemetry.update_section(
        SECTION_KEY,
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * 95_000,
        downloaded_count=count,
        skipped_count=skips,
        error_count=errs,
        status="done",
        current_item="",
    )
    if args.set_idle_on_finish:
        telemetry.set_overall("idle")
        telemetry.log("OK", "orchestrator", "Dev YouTube channels harvest complete.")
    telemetry.flush()

    print(
        f"\n[summary] discovered_total={discovered_total}, newly_downloaded={newly_saved_total}, "
        f"total_on_disk={count}, skipped={skips}, errors={errs}"
    )
    print(json.dumps(per_channel_stats, indent=2))


if __name__ == "__main__":
    main()
