"""Tier 2 Yoink harvester for open GDC Vault /free sessions, slide decks, and metadata."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import parse_qs, urljoin, urlparse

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

FREE_URL = "https://www.gdcvault.com/free"
FREE_SLIDES_URL = "https://www.gdcvault.com/free//?&media=s"
MIN_VALID_MD_BYTES = 300


def _clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _extract_free_sessions(html_text: str, base_url: str) -> List[Tuple[str, str]]:
    soup = BeautifulSoup(html_text, "html.parser")
    sessions: List[Tuple[str, str]] = []
    seen_ids: Set[str] = set()
    for a in soup.find_all("a", href=True):
        abs_url = urljoin(base_url, a["href"].strip())
        low = abs_url.lower()
        if "/play/" not in low:
            continue
        m = re.search(r"/play/(\d+)", abs_url, re.IGNORECASE)
        key = m.group(1) if m else low
        if key in seen_ids:
            continue
        seen_ids.add(key)
        title = _clean_ws(a.get_text(" ", strip=True)) or Path(urlparse(abs_url).path).name
        sessions.append((abs_url, title))
    return sessions


def _extract_free_subpages(html_text: str, base_url: str) -> List[str]:
    soup = BeautifulSoup(html_text, "html.parser")
    pages: List[str] = []
    seen: Set[str] = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        abs_url = urljoin(base_url, href)
        parsed = urlparse(abs_url)
        low_path = parsed.path.lower().rstrip("/")
        if not low_path.startswith("/free/"):
            continue
        if any(x in low_path for x in ("/free/sponsor",)):
            continue
        canon = f"{parsed.scheme}://{parsed.netloc}{parsed.path}".rstrip("/") + "/"
        if canon.lower() not in seen:
            seen.add(canon.lower())
            pages.append(canon)

    def _sort_key(u: str) -> Tuple[int, int, str]:
        low = u.lower()
        m = re.search(r"(?:gdc|showcase|vr|xr|adc|cgdc)[^/]*-(\d{2})(?:/|$)", low)
        yr = 0
        if m:
            y2 = int(m.group(1))
            yr = (1900 + y2) if y2 >= 90 else (2000 + y2)
        is_main_gdc = 1 if re.search(r"/free/gdc-\d{2}/$", low) else 0
        return (-yr, -is_main_gdc, low)

    pages.sort(key=_sort_key)
    return pages


def _extract_pagination_links(html_text: str, base_url: str) -> List[str]:
    soup = BeautifulSoup(html_text, "html.parser")
    out: List[str] = []
    seen: Set[str] = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        low = href.lower()
        if any(tok in low for tok in ("page=", "p=", "/free/")):
            if "page=" in low or re.search(r"[?&]p=\d+", low):
                abs_url = urljoin(base_url, href)
                if abs_url.lower() not in seen:
                    seen.add(abs_url.lower())
                    out.append(abs_url)
    return out


def _extract_session_metadata(soup: BeautifulSoup, fallback_title: str) -> Tuple[str, Dict[str, str], List[str]]:
    meta: Dict[str, str] = {}

    # Layout 1: dl.player-info and dl.overview-section
    for dt in soup.select("dl.player-info dt, dl.overview-section dt"):
        dd = dt.find_next_sibling("dd")
        if not dd:
            continue
        k = _clean_ws(dt.get_text(" ", strip=True)).rstrip(":")
        v = _clean_ws(dd.get_text(" ", strip=True))
        if k and v and k.lower() not in {ek.lower() for ek in meta}:
            meta[k] = v

    # Layout 2: #player table rows (used on slide-only / officeapps embed pages)
    for tr in soup.select("#player table tr"):
        cells = tr.find_all(["td", "th"])
        if len(cells) >= 2:
            k = _clean_ws(cells[0].get_text(" ", strip=True)).rstrip(":")
            v = _clean_ws(cells[1].get_text(" ", strip=True))
            if k and v and k.lower() not in {ek.lower() for ek in meta}:
                meta[k] = v

    # Fallback overview selectors if still missing
    has_overview = any(k.lower() in ("overview", "description", "abstract") for k in meta)
    if not has_overview:
        for sel in ("#overview", ".session_overview", ".overview-section", ".transcript", "#transcript"):
            node = soup.select_one(sel)
            if node:
                txt = _clean_ws(node.get_text(" ", strip=True))
                if len(txt) > 40:
                    meta["Overview"] = txt[:25000]
                    break

    tags: List[str] = []
    seen_tags: Set[str] = set()
    for li in soup.select("#tags li"):
        t = _clean_ws(li.get_text(" ", strip=True))
        if t and t.lower() not in seen_tags:
            seen_tags.add(t.lower())
            tags.append(t)

    # Determine cleanest session title
    title = ""
    for k, v in meta.items():
        if k.lower() == "session name" and v:
            title = v
            break
    if not title and soup.title:
        t_raw = _clean_ws(soup.title.get_text(" ", strip=True))
        t_clean = re.sub(r"^gdc\s+vault\s*-\s*", "", t_raw, flags=re.IGNORECASE).strip()
        if t_clean and t_clean.lower() != "gdc vault":
            title = t_clean
    if not title:
        title = fallback_title

    return title, meta, tags


def _discover_slide_urls(
    html_text: str,
    soup: BeautifulSoup,
    sess_url: str,
    session,
    limiter: RateLimiter,
) -> Tuple[List[str], bool]:
    """Return (candidate_deck_urls, was_blocked)."""
    candidates: List[str] = []
    seen: Set[str] = set()

    def _add(u: str) -> None:
        if not u:
            return
        abs_u = urljoin(sess_url, u.strip())
        low = abs_u.lower()
        if low not in seen:
            seen.add(low)
            candidates.append(abs_u)

    # 1. Direct links on session page
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        abs_u = urljoin(sess_url, href)
        path_low = urlparse(abs_u).path.lower()
        if path_low.endswith((".pdf", ".pptx", ".ppt")) or "mediaproxy.php" in abs_u.lower():
            _add(abs_u)

    # 2. Embedded iframes (Office Web Viewer or mediaProxy.php)
    for fr in soup.find_all("iframe", src=True):
        src = fr["src"].strip()
        abs_src = urljoin(sess_url, src)
        low_src = abs_src.lower()
        if "view.officeapps.live.com" in low_src:
            qs = parse_qs(urlparse(abs_src).query)
            for embedded in qs.get("src", []):
                _add(embedded)
        elif "mediaproxy" in low_src:
            st, resp, _ = fetch_with_backoff(abs_src, session, limiter, timeout=30, stream=True)
            if st == "blocked":
                return candidates, True
            if st == "ok" and resp is not None:
                try:
                    final_url = resp.url
                    ctype = resp.headers.get("Content-Type", "").lower()
                    final_low = final_url.lower()
                    if (
                        "application/pdf" in ctype
                        or "presentation" in ctype
                        or "powerpoint" in ctype
                        or final_low.endswith((".pdf", ".pptx", ".ppt"))
                    ):
                        _add(final_url)
                    elif "text/html" in ctype or "xml" in ctype:
                        chunk = resp.raw.read(65536) if resp.raw else resp.content[:65536]
                        body = chunk.decode("utf-8", errors="replace")
                        for m in re.findall(r"https?://[^\s\"'<>]+\.(?:pdf|pptx?)", body, re.IGNORECASE):
                            _add(m)
                finally:
                    resp.close()

    # 3. Regex fallback in session HTML
    for m in re.findall(r"https?://[^\s\"'<>]+\.(?:pdf|pptx?)", html_text, re.IGNORECASE):
        _add(m)

    return candidates, False


def _download_and_extract_deck(
    deck_url: str,
    out_dir: Path,
    sess_id: str,
    title: str,
    session,
    limiter: RateLimiter,
    max_mb: int,
) -> Tuple[str, Optional[Path], str]:
    """Download a deck and extract text. Returns (status, local_path, extracted_md)."""
    low_path = urlparse(deck_url).path.lower()
    if low_path.endswith(".pptx"):
        ext = ".pptx"
    elif low_path.endswith(".ppt"):
        ext = ".ppt"
    else:
        ext = ".pdf"

    deck_dest = out_dir / f"{sess_id}_{slugify(title, 50)}{ext}"
    d_st, d_msg = atomic_download(deck_url, deck_dest, session, limiter, max_mb=max_mb)
    if d_st != "ok":
        return d_st, None, d_msg

    # Verify extension by magic bytes if mediaProxy returned non-extension URL
    try:
        head = deck_dest.read_bytes()[:8]
        if head.startswith(b"%PDF") and ext != ".pdf":
            new_dest = deck_dest.with_suffix(".pdf")
            deck_dest.replace(new_dest)
            deck_dest = new_dest
            ext = ".pdf"
        elif head.startswith(b"PK\x03\x04") and ext == ".pdf":
            new_dest = deck_dest.with_suffix(".pptx")
            deck_dest.replace(new_dest)
            deck_dest = new_dest
            ext = ".pptx"
    except OSError:
        pass

    extracted = ""
    if ext == ".pdf":
        try:
            extracted = extract_pdf_to_md(deck_dest, title=title, source_url=deck_url)
        except Exception:
            extracted = ""
    elif ext == ".pptx":
        try:
            extracted = extract_pptx_to_md(deck_dest, title=title, source_url=deck_url)
        except Exception:
            extracted = ""
    return "ok", deck_dest, extracted


def _discover_all_sessions(
    session,
    limiter: RateLimiter,
    telemetry: TelemetryStore,
    target_limit: int,
) -> Tuple[List[Tuple[str, str]], List[str]]:
    """Crawl /free, /free//?&media=s, pagination, and conference /free/ subpages."""
    all_sessions: List[Tuple[str, str]] = []
    seen_ids: Set[str] = set()
    blocked_hosts: List[str] = []
    crawl_queue: List[str] = [FREE_SLIDES_URL, FREE_URL]
    crawled: Set[str] = set()
    subpages_added = False

    # Collect enough sessions to exceed the 263 landing page and serve target_limit cleanly
    desired_discovered = max(target_limit * 3, 750) if target_limit > 0 else 5000
    max_pages_to_crawl = 20 if target_limit > 0 else 80

    while crawl_queue and len(crawled) < max_pages_to_crawl and len(all_sessions) < desired_discovered:
        url = crawl_queue.pop(0)
        norm_url = url.lower()
        if norm_url in crawled:
            continue
        crawled.add(norm_url)

        st, resp, reason = fetch_with_backoff(url, session, limiter)
        if st == "blocked":
            host = urlparse(url).netloc.lower()
            if host not in blocked_hosts:
                blocked_hosts.append(host)
            telemetry.log("WARN", "gdcvault_free", f"BLOCKED on {url}: {reason}")
            break
        if st != "ok" or resp is None:
            telemetry.log("WARN", "gdcvault_free", f"Listing fetch failed {url}: {reason}")
            continue

        for sess_url, title in _extract_free_sessions(resp.text, url):
            m = re.search(r"/play/(\d+)", sess_url, re.IGNORECASE)
            sid = m.group(1) if m else sess_url.lower()
            if sid not in seen_ids:
                seen_ids.add(sid)
                all_sessions.append((sess_url, title))

        for p_url in _extract_pagination_links(resp.text, url):
            if p_url.lower() not in crawled:
                crawl_queue.append(p_url)

        if not subpages_added and url == FREE_URL:
            subpages_added = True
            for sub in _extract_free_subpages(resp.text, FREE_URL):
                if sub.lower() not in crawled:
                    crawl_queue.append(sub)

    return all_sessions, blocked_hosts


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest open GDC Vault /free sessions and slide decks.")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--max-mb", type=int, default=150)
    parser.add_argument("--prescan", action="store_true")
    args = parser.parse_args()

    manifest = ManifestStore(namespace="gdcvault_deep")
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(0.9)

    sessions, blocked_hosts = _discover_all_sessions(session, limiter, telemetry, args.limit)
    if not sessions:
        telemetry.log("ERR", "gdcvault_free", "No GDC Vault /free sessions discovered")
        telemetry.update_section("gdcvault_free", status="error")
        telemetry.flush()
        print("SUMMARY discovered=0 downloaded=0 skipped=0 errors=1 blocked_hosts=" + ",".join(blocked_hosts))
        return

    telemetry.update_section(
        "gdcvault_free",
        discovered_total=len(sessions),
        est_total_bytes=len(sessions) * 1_800_000,
        status="prescanned" if args.prescan else "running",
    )
    telemetry.log("INFO", "gdcvault_free", f"Discovered {len(sessions)} unique GDC Vault /free sessions")
    telemetry.flush()
    if args.prescan:
        print(f"PRESCAN discovered={len(sessions)} blocked_hosts={','.join(blocked_hosts)}")
        return

    out_dir = BUCKETS["gdcvault"]
    out_dir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    skipped = 0
    errs = 0

    for sess_url, link_title in sessions:
        if args.limit > 0 and downloaded >= args.limit:
            break
        m = re.search(r"/play/(\d+)", sess_url, re.IGNORECASE)
        sess_id = m.group(1) if m else slugify(sess_url, 24)
        item_id = f"gdcvault::{sess_id}"

        existing_for_id = sorted(out_dir.glob(f"{sess_id}_*.md"))
        has_valid_existing = any(p.exists() and p.stat().st_size >= MIN_VALID_MD_BYTES for p in existing_for_id)
        if manifest.is_fresh(item_id) and has_valid_existing:
            skipped += 1
            continue

        telemetry.update_section("gdcvault_free", current_item=f"{sess_id}_{slugify(link_title, 35)}")
        telemetry.flush()

        s_st, s_resp, s_reason = fetch_with_backoff(sess_url, session, limiter)
        if s_st == "blocked":
            host = urlparse(sess_url).netloc.lower()
            if host not in blocked_hosts:
                blocked_hosts.append(host)
            telemetry.log("WARN", "gdcvault_free", f"BLOCKED on {sess_id}: {s_reason}")
            break
        if s_st != "ok" or s_resp is None:
            errs += 1
            continue

        soup = BeautifulSoup(s_resp.text, "html.parser")
        title, meta, tags = _extract_session_metadata(soup, link_title)
        md_dest = out_dir / f"{sess_id}_{slugify(title, 60)}.md"

        sections: List[str] = [f"# {title}", f"Source: {sess_url}", ""]
        for k, v in meta.items():
            if k.lower() in ("session name", "overview", "description", "abstract"):
                continue
            sections.append(f"- **{k}:** {v}")
        if tags:
            sections.append(f"- **Tags:** {', '.join(tags)}")
        if len(sections) > 3:
            sections.append("")

        overview_txt = ""
        for k, v in meta.items():
            if k.lower() in ("overview", "description", "abstract"):
                overview_txt = v
                break
        if overview_txt:
            sections.append("## Overview")
            sections.append("")
            sections.append(overview_txt[:25000])
            sections.append("")

        slide_urls, deck_blocked = _discover_slide_urls(s_resp.text, soup, sess_url, session, limiter)
        if deck_blocked:
            host = urlparse(sess_url).netloc.lower()
            if host not in blocked_hosts:
                blocked_hosts.append(host)
            telemetry.log("WARN", "gdcvault_free", f"BLOCKED checking slides on {sess_id}")
            break

        deck_saved_path: Optional[Path] = None
        for deck_url in slide_urls:
            d_st, local_deck, deck_txt = _download_and_extract_deck(
                deck_url, out_dir, sess_id, title, session, limiter, args.max_mb
            )
            if d_st == "blocked":
                d_host = urlparse(deck_url).netloc.lower()
                if d_host not in blocked_hosts:
                    blocked_hosts.append(d_host)
                telemetry.log("WARN", "gdcvault_free", f"BLOCKED downloading deck {deck_url}")
                continue
            if d_st == "ok" and local_deck is not None:
                deck_saved_path = local_deck
                sections.append(f"## Slide Deck ({local_deck.name})")
                sections.append(f"Deck URL: {deck_url}")
                sections.append("")
                if deck_txt.strip():
                    sections.append(deck_txt[:150000])
                    sections.append("")
                break

        atomic_write_text(md_dest, "\n".join(sections))
        # Remove any old differently-named tiny stub for this session ID
        for old_p in existing_for_id:
            if old_p != md_dest and old_p.exists() and old_p.stat().st_size < MIN_VALID_MD_BYTES:
                old_p.unlink(missing_ok=True)

        manifest.record(
            item_id,
            {
                "status": "ok",
                "url": sess_url,
                "title": title,
                "file": str(md_dest),
                "deck_file": str(deck_saved_path) if deck_saved_path else "",
            },
        )
        downloaded += 1
        telemetry.log("OK", "gdcvault_free", f"Saved {md_dest.name} ({md_dest.stat().st_size} bytes)")
        telemetry.update_section(
            "gdcvault_free",
            downloaded_count=downloaded,
            skipped_count=skipped,
            error_count=errs,
        )
        telemetry.flush()

    telemetry.update_section(
        "gdcvault_free",
        discovered_total=len(sessions),
        downloaded_count=downloaded,
        skipped_count=skipped,
        error_count=errs,
        status="done",
        current_item="",
    )
    telemetry.flush()
    print(
        f"SUMMARY discovered={len(sessions)} downloaded={downloaded} "
        f"skipped={skipped} errors={errs} blocked_hosts={','.join(blocked_hosts) or 'none'}"
    )


if __name__ == "__main__":
    main()
