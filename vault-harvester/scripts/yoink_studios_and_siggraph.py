"""Tier 2 Yoink harvester for Valve (English), Bungie (Wayback Halo + Destiny Advances), and Multiplayer-Only RealTimeRendering."""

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
    extract_pptx_to_md,
    fetch_with_backoff,
    make_session,
    slugify,
)

DOC_EXTS = (".pdf", ".pptx", ".ppt")
NON_ENGLISH_VALVE_TOKENS = (
    "hbook-br",
    "hbook-fr",
    "hbook-de",
    "hbook-it",
    "hbook-pl",
    "hbook-ru",
    "hbook-sch",
    "hbook-es",
    "_jp.pdf",
    "_kr.pdf",
    "_tc.pdf",
)
MP_BALANCE_KEYWORDS = (
    "multiplayer",
    "balancing",
    "game balance",
    "illustrative rendering",
    "team fortress",
    "combat readability",
    "silhouette",
    "competitive",
)


def _is_english_valve(url: str) -> bool:
    low = url.lower()
    return not any(tok in low for tok in NON_ENGLISH_VALVE_TOKENS)


def discover_valve(session, limiter: RateLimiter) -> List[Tuple[str, str]]:
    url = "https://www.valvesoftware.com/en/publications"
    st, resp, _ = fetch_with_backoff(url, session, limiter)
    if st != "ok" or resp is None:
        return []
    soup = BeautifulSoup(resp.text, "html.parser")
    found: List[Tuple[str, str]] = []
    seen: Set[str] = set()
    for a in soup.find_all("a", href=True):
        abs_url = urljoin(url, a["href"].strip())
        path_low = urlparse(abs_url).path.lower()
        if any(path_low.endswith(ext) for ext in (".pdf", ".pptx")) and _is_english_valve(abs_url):
            if abs_url.lower() not in seen:
                seen.add(abs_url.lower())
                lbl = a.get_text(" ", strip=True) or Path(path_low).stem
                found.append((abs_url, lbl))
    return found


def discover_bungie(session, limiter: RateLimiter) -> List[Tuple[str, str]]:
    found: List[Tuple[str, str]] = []
    seen: Set[str] = set()

    # 1. Wayback CDX API for legacy Halo/GDC Bungie publications
    cdx_url = "https://web.archive.org/cdx/search/cdx"
    try:
        limiter.wait()
        r = session.get(
            cdx_url,
            params={
                "url": "bungie.net/images/Inside/publications/*",
                "output": "json",
                "fl": "original,mimetype,statuscode,timestamp",
                "collapse": "urlkey",
                "limit": "120",
            },
            timeout=20,
        )
        if r.ok and r.text.strip():
            rows = r.json()
            for row in rows[1:]:
                orig, _, code, ts = row[0], row[1], row[2], row[3]
                orig_low = orig.lower()
                if code == "200" and any(orig_low.endswith(ext) for ext in (".pdf", ".pptx")):
                    wb_url = f"https://web.archive.org/web/{ts}id_/{orig}"
                    if orig_low not in seen:
                        seen.add(orig_low)
                        found.append((wb_url, Path(urlparse(orig).path).stem))
    except Exception:
        pass

    # 2. Bungie Halo/Destiny decks hosted on advances.realtimerendering.com
    st, r_adv, _ = fetch_with_backoff("https://advances.realtimerendering.com/", session, limiter)
    if st == "ok" and r_adv is not None:
        soup = BeautifulSoup(r_adv.text, "html.parser")
        subpages = []
        for a in soup.find_all("a", href=True):
            u = urljoin("https://advances.realtimerendering.com/", a["href"].strip())
            if re.search(r"advances\.realtimerendering\.com/s20\d{2}/", u, re.IGNORECASE) and u.lower() not in [x.lower() for x in subpages]:
                subpages.append(u)
        for sp in subpages:
            st2, r2, _ = fetch_with_backoff(sp, session, limiter)
            if st2 != "ok" or r2 is None:
                continue
            sp_soup = BeautifulSoup(r2.text, "html.parser")
            for tag in sp_soup.find_all(["li", "p", "div", "tr"]):
                ctx = tag.get_text(" ", strip=True).lower()
                for a in tag.find_all("a", href=True):
                    href = urljoin(sp, a["href"].strip())
                    h_low = href.lower()
                    if any(h_low.endswith(ext) for ext in (".pdf", ".pptx")):
                        if any(k in (ctx[:240] + " " + h_low) for k in ("bungie", "halo", "destiny", "tatarchuk")):
                            if h_low not in seen:
                                seen.add(h_low)
                                found.append((href, a.get_text(" ", strip=True) or Path(urlparse(href).path).stem))
    return found


def discover_realtimerendering_mp(session, limiter: RateLimiter) -> List[Tuple[str, str]]:
    """Scan advances.realtimerendering.com and keep ONLY multiplayer balancing / combat readability talks."""
    root_url = "https://advances.realtimerendering.com/"
    st, resp, _ = fetch_with_backoff(root_url, session, limiter)
    if st != "ok" or resp is None:
        return []
    soup = BeautifulSoup(resp.text, "html.parser")
    subpages = []
    for a in soup.find_all("a", href=True):
        u = urljoin(root_url, a["href"].strip())
        if re.search(r"advances\.realtimerendering\.com/s20\d{2}/", u, re.IGNORECASE) and u.lower() not in [x.lower() for x in subpages]:
            subpages.append(u)

    found: List[Tuple[str, str]] = []
    seen: Set[str] = set()
    for sp in subpages:
        st2, r2, _ = fetch_with_backoff(sp, session, limiter)
        if st2 != "ok" or r2 is None:
            continue
        sp_soup = BeautifulSoup(r2.text, "html.parser")
        for tag in sp_soup.find_all(["li", "p", "tr"]):
            ctx = tag.get_text(" ", strip=True).lower()
            for a in tag.find_all("a", href=True):
                href = urljoin(sp, a["href"].strip())
                h_low = href.lower()
                if any(h_low.endswith(ext) for ext in (".pdf", ".pptx")):
                    if any(kw in (ctx[:260] + " " + h_low) for kw in MP_BALANCE_KEYWORDS):
                        if h_low not in seen:
                            seen.add(h_low)
                            lbl = a.get_text(" ", strip=True) or Path(urlparse(href).path).stem
                            found.append((href, lbl))
    return found


def _download_items(
    items: List[Tuple[str, str]],
    target_dir: Path,
    source_tag: str,
    telemetry_key: str,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
    limit: int,
    max_mb: int,
) -> int:
    count = 0
    skips = 0
    errs = 0
    for url, label in items:
        if limit > 0 and count >= limit:
            break
        item_id = f"{source_tag}::{url.lower()}"
        ext = Path(urlparse(url).path).suffix.lower() or ".pdf"
        fname = slugify(Path(urlparse(url).path).stem or label) + ext
        dest = target_dir / fname
        md_dest = dest.with_suffix(".md")

        if manifest.is_fresh(item_id) and dest.exists() and md_dest.exists():
            count += 1
            continue

        telemetry.update_section(telemetry_key, status="running", current_item=fname)
        telemetry.flush()

        status, msg = atomic_download(url, dest, session, limiter, max_mb=max_mb)
        if status == "blocked":
            errs += 1
            telemetry.log("WARN", telemetry_key, f"BLOCKED {fname}: {msg}")
            continue
        if status == "skipped":
            skips += 1
            telemetry.log("SKIP", telemetry_key, f"{fname}: {msg}")
            continue
        if status != "ok":
            errs += 1
            telemetry.log("ERR", telemetry_key, f"{fname}: {msg}")
            continue

        try:
            md_text = (
                extract_pdf_to_md(dest, title=label, source_url=url)
                if ext == ".pdf"
                else extract_pptx_to_md(dest, title=label, source_url=url)
            )
            if md_text.strip():
                atomic_write_text(md_dest, md_text)
        except Exception as exc:
            telemetry.log("WARN", telemetry_key, f"Extract warning {fname}: {exc}")

        manifest.record(item_id, {"status": "ok", "source": source_tag, "url": url, "file": str(dest)})
        count += 1
        telemetry.log("OK", telemetry_key, f"Saved {fname}")
        telemetry.update_section(
            telemetry_key,
            downloaded_count=count,
            skipped_count=skips,
            error_count=errs,
        )
        telemetry.flush()
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest Valve, Bungie, and Multiplayer-Only RealTimeRendering docs.")
    parser.add_argument("--source", choices=["all", "valve", "bungie", "realtimerendering_mp"], default="all")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--max-mb", type=int, default=150)
    parser.add_argument("--prescan", action="store_true", help="Discover totals without downloading")
    args = parser.parse_args()

    manifest = ManifestStore()
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(1.0)

    if args.source in ("all", "valve", "bungie"):
        v_items = discover_valve(session, limiter) if args.source in ("all", "valve") else []
        b_items = discover_bungie(session, limiter) if args.source in ("all", "bungie") else []
        total_vb = len(v_items) + len(b_items)
        telemetry.update_section(
            "studios_valve_bungie",
            discovered_total=total_vb,
            est_total_bytes=total_vb * 4_500_000,
            status="prescanned" if args.prescan else "running",
        )
        telemetry.log("INFO", "studios_valve_bungie", f"Discovered {len(v_items)} Valve + {len(b_items)} Bungie docs")
        telemetry.flush()
        if not args.prescan:
            c1 = _download_items(v_items, BUCKETS["studios"] / "valve", "valve", "studios_valve_bungie", manifest, telemetry, session, limiter, args.limit, args.max_mb)
            c2 = _download_items(b_items, BUCKETS["studios"] / "bungie", "bungie", "studios_valve_bungie", manifest, telemetry, session, limiter, args.limit, args.max_mb)
            telemetry.update_section("studios_valve_bungie", downloaded_count=c1 + c2, status="done", current_item="")
            telemetry.flush()

    if args.source in ("all", "realtimerendering_mp"):
        mp_items = discover_realtimerendering_mp(session, limiter)
        telemetry.update_section(
            "siggraph_mp_only",
            discovered_total=len(mp_items),
            est_total_bytes=len(mp_items) * 5_000_000,
            status="prescanned" if args.prescan else "running",
        )
        telemetry.log("INFO", "siggraph_mp_only", f"Discovered {len(mp_items)} multiplayer-balance/readability Advances decks")
        telemetry.flush()
        if not args.prescan:
            c3 = _download_items(mp_items, BUCKETS["siggraph"] / "realtimerendering", "realtimerendering", "siggraph_mp_only", manifest, telemetry, session, limiter, args.limit, args.max_mb)
            telemetry.update_section("siggraph_mp_only", downloaded_count=c3, status="done", current_item="")
            telemetry.flush()


if __name__ == "__main__":
    main()
