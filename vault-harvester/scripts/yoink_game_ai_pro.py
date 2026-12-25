"""Yoink harvester for official free Game AI Pro chapter PDFs (Volumes 1, 2, 3, and Online Edition 2021)."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import List, Set, Tuple
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from harvest_telemetry import TelemetryStore
from yoink_common import (
    BUCKETS,
    ManifestStore,
    RateLimiter,
    atomic_download,
    atomic_write_text,
    extract_pdf_to_md,
    fetch_with_backoff,
    make_session,
    slugify,
)

BASE_URL = "https://www.gameaipro.com/"
TELEMETRY_KEY = "game_ai_pro"
EST_BYTES_PER_DOC = 1_200_000


def _infer_volume_label(url: str) -> str:
    low = url.lower()
    if "/gameaiproonlineedition2021/" in low:
        return "Game AI Pro Online Edition 2021"
    if "/gameaipro3/" in low:
        return "Game AI Pro 3"
    if "/gameaipro2/" in low:
        return "Game AI Pro 2"
    if "/gameaipro/" in low:
        return "Game AI Pro 1"
    return "Game AI Pro"


def _is_gameaipro_host(url: str) -> bool:
    host = urlparse(url).netloc.lower()
    return host == "gameaipro.com" or host.endswith(".gameaipro.com")


def discover_game_ai_pro(
    session,
    limiter: RateLimiter,
    telemetry: TelemetryStore,
) -> Tuple[List[Tuple[str, str]], Set[str]]:
    """Crawl gameaipro.com root and any local HTML listing pages for free chapter PDFs."""
    queue: List[str] = [BASE_URL]
    seen_pages: Set[str] = set()
    seen_pdfs: Set[str] = set()
    discovered: List[Tuple[str, str]] = []
    blocked_hosts: Set[str] = set()

    while queue:
        page_url = queue.pop(0)
        page_key = page_url.lower().rstrip("/")
        if page_key in seen_pages:
            continue
        seen_pages.add(page_key)

        st, resp, reason = fetch_with_backoff(page_url, session, limiter)
        if st == "blocked":
            host = urlparse(page_url).netloc.lower()
            blocked_hosts.add(host)
            telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED {page_url}: {reason}")
            telemetry.flush()
            return discovered, blocked_hosts
        if st != "ok" or resp is None:
            telemetry.log("ERR", TELEMETRY_KEY, f"Discovery failed for {page_url}: {reason}")
            continue

        html_text = resp.content.decode("utf-8", errors="replace")
        soup = BeautifulSoup(html_text, "html.parser")

        for a in soup.find_all("a", href=True):
            raw_href = a["href"].strip()
            if not raw_href or raw_href.startswith("#"):
                continue
            abs_url = urljoin(page_url, raw_href)
            parsed = urlparse(abs_url)
            if parsed.scheme.lower() not in ("http", "https"):
                continue
            path_low = parsed.path.lower()

            if path_low.endswith(".pdf"):
                if abs_url.lower() in seen_pdfs:
                    continue
                seen_pdfs.add(abs_url.lower())
                raw_title = re.sub(r"\s+", " ", a.get_text(" ", strip=True)).strip()
                if not raw_title:
                    raw_title = Path(parsed.path).stem.replace("_", " ")
                vol_label = _infer_volume_label(abs_url)
                if vol_label.lower() in raw_title.lower():
                    title = raw_title
                else:
                    title = f"{vol_label}: {raw_title}"
                discovered.append((abs_url, title))
            elif _is_gameaipro_host(abs_url) and (path_low.endswith(".html") or path_low.endswith(".htm")):
                sub_key = abs_url.lower().rstrip("/")
                if sub_key not in seen_pages:
                    queue.append(abs_url)

    return discovered, blocked_hosts


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest official free Game AI Pro chapter PDFs (Volumes 1-3 + 2021 Online Edition).")
    parser.add_argument("--limit", type=int, default=0, help="Max chapters to process (0 = all)")
    parser.add_argument("--max-mb", type=int, default=50, help="Max PDF size in MB")
    parser.add_argument("--prescan", action="store_true", help="Discover totals without downloading")
    args = parser.parse_args()

    manifest = ManifestStore(namespace="gameaipro")
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(1.0)

    items, blocked_hosts = discover_game_ai_pro(session, limiter, telemetry)
    discovered_total = len(items)

    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
        status="prescanned" if args.prescan else "running",
    )
    telemetry.log("INFO", TELEMETRY_KEY, f"Discovered {discovered_total} Game AI Pro PDFs")
    telemetry.flush()

    if blocked_hosts and discovered_total == 0:
        telemetry.update_section(TELEMETRY_KEY, status="done", current_item="")
        telemetry.flush()
        print(
            f"Summary: discovered=0 downloaded=0 skipped=0 errors=0 blocked_hosts={sorted(blocked_hosts)}"
        )
        return

    if args.prescan:
        print(
            f"Prescan complete: discovered={discovered_total} est_total_bytes={discovered_total * EST_BYTES_PER_DOC} blocked_hosts={sorted(blocked_hosts)}"
        )
        return

    out_dir = BUCKETS["gameaipro"]
    out_dir.mkdir(parents=True, exist_ok=True)

    downloaded = 0
    cached_fresh = 0
    skipped = 0
    errors = 0
    processed = 0

    for url, title in items:
        if args.limit > 0 and processed >= args.limit:
            break

        stem = slugify(Path(urlparse(url).path).stem, max_len=90)
        dest = out_dir / f"{stem}.pdf"
        md_dest = out_dir / f"{stem}.md"
        item_id = f"gameaipro::{url.lower()}"

        if manifest.is_fresh(item_id) and dest.exists() and md_dest.exists():
            cached_fresh += 1
            processed += 1
            continue

        telemetry.update_section(TELEMETRY_KEY, status="running", current_item=dest.name)
        telemetry.flush()

        status, msg = atomic_download(url, dest, session, limiter, max_mb=args.max_mb)
        if status == "blocked":
            host = urlparse(url).netloc.lower()
            blocked_hosts.add(host)
            telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED {dest.name}: {msg}")
            telemetry.update_section(
                TELEMETRY_KEY,
                discovered_total=discovered_total,
                est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
                downloaded_count=downloaded + cached_fresh,
                skipped_count=skipped,
                error_count=errors,
                status="done",
                current_item="",
            )
            telemetry.flush()
            break
        if status == "skipped":
            skipped += 1
            processed += 1
            telemetry.log("SKIP", TELEMETRY_KEY, f"{dest.name}: {msg}")
            telemetry.update_section(
                TELEMETRY_KEY,
                discovered_total=discovered_total,
                est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
                downloaded_count=downloaded + cached_fresh,
                skipped_count=skipped,
                error_count=errors,
            )
            telemetry.flush()
            continue
        if status != "ok":
            errors += 1
            processed += 1
            telemetry.log("ERR", TELEMETRY_KEY, f"{dest.name}: {msg}")
            telemetry.update_section(
                TELEMETRY_KEY,
                discovered_total=discovered_total,
                est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
                downloaded_count=downloaded + cached_fresh,
                skipped_count=skipped,
                error_count=errors,
            )
            telemetry.flush()
            continue

        try:
            md_text = extract_pdf_to_md(dest, title=title, source_url=url)
            expected_prefix = f"# {title}\nSource: {url}\n\n"
            if not md_text.startswith(expected_prefix):
                body = md_text.lstrip()
                md_text = expected_prefix + body
            atomic_write_text(md_dest, md_text)
        except Exception as exc:
            errors += 1
            processed += 1
            telemetry.log("ERR", TELEMETRY_KEY, f"PDF extract failed {dest.name}: {exc}")
            telemetry.update_section(
                TELEMETRY_KEY,
                discovered_total=discovered_total,
                est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
                downloaded_count=downloaded + cached_fresh,
                skipped_count=skipped,
                error_count=errors,
            )
            telemetry.flush()
            continue

        manifest.record(
            item_id,
            {
                "status": "ok",
                "url": url,
                "title": title,
                "pdf": str(dest),
                "file": str(md_dest),
            },
        )
        downloaded += 1
        processed += 1
        telemetry.log("OK", TELEMETRY_KEY, f"Saved {md_dest.name}")
        telemetry.update_section(
            TELEMETRY_KEY,
            discovered_total=discovered_total,
            est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
            downloaded_count=downloaded + cached_fresh,
            skipped_count=skipped,
            error_count=errors,
        )
        telemetry.flush()

    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * EST_BYTES_PER_DOC,
        downloaded_count=downloaded + cached_fresh,
        skipped_count=skipped,
        error_count=errors,
        status="done",
        current_item="",
    )
    telemetry.flush()

    print(
        f"Summary: discovered={discovered_total} newly_downloaded={downloaded} cached_fresh={cached_fresh} skipped={skipped} errors={errors} blocked_hosts={sorted(blocked_hosts)}"
    )


if __name__ == "__main__":
    main()
