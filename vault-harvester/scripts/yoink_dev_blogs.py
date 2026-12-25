"""Yoink harvester for open netcode, game balance, and studio engineering blogs."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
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
    html_to_clean_md,
    make_session,
    slugify,
)

TELEMETRY_KEY = "dev_blogs"
TARGET_ROOT = BUCKETS["dev_blogs"]

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".bmp")

RIOT_PRIORITY_KEYWORDS = (
    "netcode",
    "online-play",
    "valorant",
    "tech-blog",
    "architecture",
    "matchmaking",
    "vanguard",
    "anti-cheat",
    "anticheat",
    "server",
    "protocol",
    "the-tech-behind-swarm",
    "spell-casting",
    "missile",
    "balance",
    "latency",
    "tick",
    "cpu-usage",
    "bug-blog",
    "mel-reflect",
    "nexus-blitz",
    "automated-testing",
    "chat-service",
    "skeletal",
    "content-efficiency",
    "client",
    "data-server",
    "rendering",
    "berserk",
)

ACTIVISION_PRIORITY_KEYWORDS = (
    "matchmaking",
    "ranked",
    "toxicity",
    "moderation",
    "multiplayer",
    "bandit",
    "player",
    "network",
    "latency",
    "balance",
    "ai",
    "agent",
    "accessibility",
)


def _clean_title(raw: str, fallback: str = "Untitled") -> str:
    cleaned = re.sub(r"\s+", " ", (raw or "")).strip()
    return cleaned or fallback


def _extract_html_title(soup: BeautifulSoup, fallback: str) -> str:
    for sel in ("article h1", "main h1", "h1", "title"):
        el = soup.select_one(sel)
        if el:
            txt = _clean_title(el.get_text(" ", strip=True), "")
            if txt:
                return txt
    return _clean_title(fallback, "Untitled")


def _ensure_md_header(md_text: str, title: str, source_url: str) -> str:
    safe_title = _clean_title(title, "Untitled")
    expected_prefix = f"# {safe_title}\nSource: {source_url}\n\n"
    if md_text.startswith("# ") and "\nSource: " in md_text[:400]:
        return md_text
    return expected_prefix + md_text.lstrip()


def _md_body_len(md_text: str) -> int:
    parts = md_text.split("\n\n", 1)
    return len(parts[1].strip()) if len(parts) > 1 else 0


# ---------------------------------------------------------------------------
# Discovery functions (each returns List[Tuple[fetch_url, source_url, title]])
# ---------------------------------------------------------------------------


def discover_gaffer(
    session, limiter: RateLimiter, blocked_hosts: Set[str]
) -> List[Tuple[str, str, str]]:
    """Discover articles from gafferongames.com homepage and sitemap."""
    host = "gafferongames.com"
    items: List[Tuple[str, str, str]] = []
    seen: Set[str] = set()

    st, resp, reason = fetch_with_backoff("https://gafferongames.com/", session, limiter)
    if st == "blocked":
        blocked_hosts.add(host)
        return []
    if st == "ok" and resp is not None:
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", href=True):
            abs_url = urljoin("https://gafferongames.com/", a["href"].strip()).split("#")[0]
            low = abs_url.lower()
            if "/post/" in low and not low.rstrip("/").endswith("/post"):
                norm = low.rstrip("/")
                if norm not in seen:
                    seen.add(norm)
                    lbl = _clean_title(a.get_text(" ", strip=True), Path(urlparse(abs_url).path).stem)
                    items.append((abs_url, abs_url, lbl))

    st_sm, r_sm, _ = fetch_with_backoff("https://gafferongames.com/sitemap.xml", session, limiter)
    if st_sm == "blocked":
        blocked_hosts.add(host)
        return items
    if st_sm == "ok" and r_sm is not None:
        for loc in re.findall(r"<loc>(.*?)</loc>", r_sm.text, re.IGNORECASE):
            u = loc.strip().split("#")[0]
            low = u.lower()
            if "/post/" in low and not low.rstrip("/").endswith("/post"):
                norm = low.rstrip("/")
                if norm not in seen:
                    seen.add(norm)
                    slug = Path(urlparse(u).path.rstrip("/")).name.replace("_", " ").replace("-", " ")
                    items.append((u, u, slug.title() or "Gaffer Post"))
    return items


def discover_raphkoster(
    session, limiter: RateLimiter, blocked_hosts: Set[str]
) -> List[Tuple[str, str, str]]:
    """Discover Raph Koster's Laws of Online World Design, Essays, and Presentations."""
    host = "www.raphkoster.com"
    items: List[Tuple[str, str, str]] = []
    seen: Set[str] = set()

    def _add(url: str, label: str) -> None:
        clean = url.split("#")[0].split("?")[0]
        low = clean.lower()
        if "raphkoster.com" not in low:
            return
        if any(low.endswith(ext) for ext in IMAGE_EXTS) or "/wp-content/uploads/" in low:
            return
        norm = low.rstrip("/")
        if norm not in seen:
            seen.add(norm)
            items.append((clean, clean, _clean_title(label, Path(urlparse(clean).path.rstrip("/")).name or "Essay")))

    seed_pages = [
        ("https://www.raphkoster.com/games/laws-of-online-world-design/", "Laws of Online World Design"),
        ("https://www.raphkoster.com/games/essays/", "Game Design Essays"),
        ("https://www.raphkoster.com/games/presentations/", "Game Design Presentations"),
    ]

    for seed_url, seed_label in seed_pages:
        st, resp, _ = fetch_with_backoff(seed_url, session, limiter)
        if st == "blocked":
            blocked_hosts.add(host)
            return items
        if st != "ok" or resp is None:
            continue

        if "laws-of-online-world-design" in seed_url.lower():
            _add(seed_url, seed_label)

        soup = BeautifulSoup(resp.text, "html.parser")
        container = soup.select_one(".entry-content") or soup.select_one("article") or soup.select_one("main") or soup
        for a in container.find_all("a", href=True):
            href = urljoin(seed_url, a["href"].strip()).split("#")[0].split("?")[0]
            h_low = href.lower()
            if "raphkoster.com" not in h_low:
                continue
            if any(h_low.endswith(ext) for ext in IMAGE_EXTS) or "/wp-content/uploads/" in h_low:
                continue
            if (
                "/gaming2/laws-of-online-world-design/" in h_low
                or "/gaming2/essays/" in h_low
                or "/gaming2/presentations/" in h_low
                or re.search(r"raphkoster\.com/\d{4}/\d{2}/", h_low)
            ):
                lbl = a.get_text(" ", strip=True)
                _add(href, lbl)
    return items


def discover_riot(
    session, limiter: RateLimiter, blocked_hosts: Set[str]
) -> List[Tuple[str, str, str]]:
    """Discover Riot Games Technology Blog articles from live pages + Wayback CDX."""
    items_by_slug: Dict[str, Tuple[str, str, str, int]] = {}

    def _score_slug(slug_low: str) -> int:
        return sum(1 for kw in RIOT_PRIORITY_KEYWORDS if kw in slug_low)

    def _register(fetch_url: str, source_url: str, title: str) -> None:
        path = urlparse(source_url).path.rstrip("/")
        slug = Path(path).name.lower()
        slug = re.sub(r"[^a-z0-9_-]+$", "", slug)
        if not slug or slug in ("news", "en", "feed", "rss"):
            return
        score = _score_slug(slug)
        if slug not in items_by_slug or score > items_by_slug[slug][3]:
            items_by_slug[slug] = (fetch_url, source_url, _clean_title(title, slug.replace("-", " ").title()), score)

    # 1. Live Riot Tech homepage -> map /en/news/<slug> to www.riotgames.com/en/news/<slug>
    st, resp, _ = fetch_with_backoff("https://technology.riotgames.com/", session, limiter)
    if st == "blocked":
        blocked_hosts.add("technology.riotgames.com")
    elif st == "ok" and resp is not None:
        for m in re.findall(r"/en/news/([a-z0-9_-]+)", resp.text, re.IGNORECASE):
            slug = m.lower()
            src = f"https://technology.riotgames.com/en/news/{slug}"
            fetch_u = f"https://www.riotgames.com/en/news/{slug}"
            _register(fetch_u, src, slug.replace("-", " ").title())

    # 2. Live www.riotgames.com/en/news tech-filtered articles
    st_rw, resp_rw, _ = fetch_with_backoff("https://www.riotgames.com/en/news", session, limiter)
    if st_rw == "blocked":
        blocked_hosts.add("www.riotgames.com")
    elif st_rw == "ok" and resp_rw is not None:
        for m in re.findall(r"/en/news/([a-z0-9-]+)", resp_rw.text, re.IGNORECASE):
            slug = m.lower()
            if _score_slug(slug) > 0:
                u = f"https://www.riotgames.com/en/news/{slug}"
                _register(u, u, slug.replace("-", " ").title())

    # 3. Wayback CDX for classic technology.riotgames.com/news/* (VALORANT/League architecture/netcode)
    cdx_url = "https://web.archive.org/cdx/search/cdx"
    try:
        limiter.wait()
        r = session.get(
            cdx_url,
            params={
                "url": "technology.riotgames.com/news/*",
                "output": "json",
                "fl": "original,mimetype,statuscode,timestamp",
                "filter": ["statuscode:200", "mimetype:text/html"],
                "collapse": "urlkey",
                "limit": "200",
            },
            timeout=25,
        )
        if r.ok and r.text.strip():
            rows = r.json()[1:]
            for orig, _, _, ts in rows:
                clean_orig = re.sub(r"(%20|%0a|&)+$", "", orig.split("?")[0].split("#")[0].strip(), flags=re.IGNORECASE).rstrip("/")
                low = clean_orig.lower()
                if "/news/" not in low:
                    continue
                if any(tok in low for tok in ("/page/", "/tag/", "/author/", "/feed", "/404-tech-blog")):
                    continue
                slug = Path(urlparse(clean_orig).path.rstrip("/")).name.lower()
                if not slug or slug in items_by_slug:
                    continue
                wb_url = f"https://web.archive.org/web/{ts}id_/{clean_orig}"
                _register(wb_url, clean_orig, slug.replace("-", " ").title())
    except Exception:
        pass

    ordered = sorted(items_by_slug.values(), key=lambda x: (-x[3], x[1].lower()))
    return [(f, s, t) for f, s, t, _ in ordered]


def discover_activision(
    session, limiter: RateLimiter, blocked_hosts: Set[str]
) -> List[Tuple[str, str, str]]:
    """Discover open publications and PDFs from research.activision.com/publications."""
    host = "research.activision.com"
    url = "https://research.activision.com/publications"
    st, resp, _ = fetch_with_backoff(url, session, limiter)
    if st == "blocked":
        blocked_hosts.add(host)
        return []
    if st != "ok" or resp is None:
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    seen: Set[str] = set()
    scored: List[Tuple[int, str, str]] = []

    for a in soup.find_all("a", href=True):
        abs_url = urljoin(url, a["href"].strip()).split("#")[0].split("?")[0]
        low = abs_url.lower()
        if "/publications/" not in low or low.rstrip("/").endswith("/publications"):
            continue
        norm = low.rstrip("/")
        if norm in seen:
            continue
        seen.add(norm)
        lbl = a.get_text(" ", strip=True)
        if not lbl or lbl.lower() == "learn more":
            lbl = Path(urlparse(abs_url).path.rstrip("/")).name.replace("-", " ").replace("_", " ").title()
        score = sum(1 for kw in ACTIVISION_PRIORITY_KEYWORDS if kw in (norm + " " + lbl.lower()))
        scored.append((score, abs_url, _clean_title(lbl, "Activision Publication")))

    scored.sort(key=lambda x: (-x[0], x[1].lower()))
    return [(u, u, t) for _, u, t in scored]


def discover_guerrilla(
    session, limiter: RateLimiter, blocked_hosts: Set[str]
) -> List[Tuple[str, str, str]]:
    """Discover technical articles & PDFs from guerrilla-games.com/read and tech tags."""
    host = "www.guerrilla-games.com"
    seen: Set[str] = set()
    items: List[Tuple[str, str, str]] = []

    def _collect_from_page(page_url: str) -> bool:
        st, resp, _ = fetch_with_backoff(page_url, session, limiter)
        if st == "blocked":
            blocked_hosts.add(host)
            return False
        if st != "ok" or resp is None:
            return False
        soup = BeautifulSoup(resp.text, "html.parser")
        added = 0
        for a in soup.find_all("a", href=True):
            abs_url = urljoin(page_url, a["href"].strip()).split("#")[0].split("?")[0]
            low = abs_url.lower()
            if "/read/" not in low or low.rstrip("/").endswith("/read"):
                continue
            norm = low.rstrip("/")
            if norm not in seen:
                seen.add(norm)
                lbl = _clean_title(a.get_text(" ", strip=True), Path(urlparse(abs_url).path).name.replace("-", " ").title())
                items.append((abs_url, abs_url, lbl))
                added += 1
        return added > 0

    # Prioritize publication and Decima engineering tags first
    _collect_from_page("https://www.guerrilla-games.com/tags/publication")
    if host in blocked_hosts:
        return items
    _collect_from_page("https://www.guerrilla-games.com/tags/decima")
    if host in blocked_hosts:
        return items

    for page_num in range(1, 10):
        page_url = "https://www.guerrilla-games.com/read" if page_num == 1 else f"https://www.guerrilla-games.com/read?page={page_num}"
        ok = _collect_from_page(page_url)
        if host in blocked_hosts or not ok:
            break

    return items


# ---------------------------------------------------------------------------
# Harvesting functions
# ---------------------------------------------------------------------------


def _harvest_html_or_pdf_site(
    site_key: str,
    subdir_name: str,
    items: List[Tuple[str, str, str]],
    limit_per_site: int,
    max_mb: int,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
    blocked_hosts: Set[str],
    counters: Dict[str, int],
    check_pdfs: bool = False,
) -> None:
    out_dir = TARGET_ROOT / subdir_name
    out_dir.mkdir(parents=True, exist_ok=True)
    site_count = 0

    for fetch_url, source_url, label in items:
        if limit_per_site > 0 and site_count >= limit_per_site:
            break

        host = urlparse(fetch_url).netloc.lower()
        if host in blocked_hosts:
            break

        slug = slugify(Path(urlparse(source_url).path.rstrip("/")).name or label, 80)
        item_id = f"{site_key}::{source_url.lower()}"
        md_dest = out_dir / f"{slug}.md"

        if manifest.is_fresh(item_id) and md_dest.exists():
            counters["skipped"] += 1
            site_count += 1
            continue

        telemetry.update_section(TELEMETRY_KEY, status="running", current_item=f"{subdir_name}/{slug}.md")
        telemetry.flush()

        st, resp, reason = fetch_with_backoff(fetch_url, session, limiter)
        if st == "blocked":
            blocked_hosts.add(host)
            counters["errors"] += 1
            telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED host {host} on {slug}: {reason}")
            telemetry.update_section(TELEMETRY_KEY, error_count=counters["errors"])
            telemetry.flush()
            break
        if st != "ok" or resp is None:
            counters["errors"] += 1
            telemetry.log("ERR", TELEMETRY_KEY, f"{subdir_name}/{slug}: {reason}")
            telemetry.update_section(TELEMETRY_KEY, error_count=counters["errors"])
            telemetry.flush()
            continue

        ctype = resp.headers.get("Content-Type", "").lower()
        if "application/pdf" in ctype or fetch_url.lower().endswith(".pdf"):
            pdf_dest = out_dir / f"{slug}.pdf"
            d_st, d_msg = atomic_download(fetch_url, pdf_dest, session, limiter, max_mb=max_mb)
            if d_st == "blocked":
                blocked_hosts.add(host)
                counters["errors"] += 1
                telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED PDF host {host}: {d_msg}")
                break
            if d_st == "skipped":
                counters["skipped"] += 1
                telemetry.log("SKIP", TELEMETRY_KEY, f"{slug}.pdf: {d_msg}")
                continue
            if d_st != "ok":
                counters["errors"] += 1
                telemetry.log("ERR", TELEMETRY_KEY, f"{slug}.pdf: {d_msg}")
                continue
            md_text = extract_pdf_to_md(pdf_dest, title=label, source_url=source_url)
            md_text = _ensure_md_header(md_text, label, source_url)
            atomic_write_text(md_dest, md_text)
            manifest.record(item_id, {"status": "ok", "site": site_key, "url": source_url, "file": str(md_dest), "pdf": str(pdf_dest)})
            counters["downloaded"] += 1
            site_count += 1
            telemetry.log("OK", TELEMETRY_KEY, f"Saved {subdir_name}/{md_dest.name}")
            telemetry.update_section(TELEMETRY_KEY, downloaded_count=counters["downloaded"], skipped_count=counters["skipped"], error_count=counters["errors"])
            telemetry.flush()
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        title = _extract_html_title(soup, label)
        md_html = html_to_clean_md(resp.text, title, source_url)
        md_parts = [md_html]

        pdf_saved: Optional[str] = None
        if check_pdfs:
            pdf_urls: List[str] = []
            seen_pdfs: Set[str] = set()
            for a in soup.find_all("a", href=True):
                href = urljoin(fetch_url, a["href"].strip())
                h_low = href.lower()
                if ".pdf" in urlparse(h_low).path and h_low not in seen_pdfs:
                    seen_pdfs.add(h_low)
                    pdf_urls.append(href)
            for idx, pdf_url in enumerate(pdf_urls[:2]):
                pdf_host = urlparse(pdf_url).netloc.lower()
                if pdf_host in blocked_hosts:
                    continue
                pdf_name = slugify(Path(urlparse(pdf_url).path).stem or f"{slug}_{idx+1}", 75) + ".pdf"
                pdf_dest = out_dir / pdf_name
                d_st, d_msg = atomic_download(pdf_url, pdf_dest, session, limiter, max_mb=max_mb)
                if d_st == "blocked":
                    blocked_hosts.add(pdf_host)
                    telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED PDF host {pdf_host}: {d_msg}")
                    continue
                if d_st == "ok":
                    pdf_saved = str(pdf_dest)
                    try:
                        pdf_md = extract_pdf_to_md(pdf_dest, title=f"{title} (PDF)", source_url=pdf_url)
                        if _md_body_len(pdf_md) > 60:
                            md_parts.append("\n## Attached PDF Content\n\n" + pdf_md)
                    except Exception as exc:
                        telemetry.log("WARN", TELEMETRY_KEY, f"PDF extract warning {pdf_name}: {exc}")

        final_md = _ensure_md_header("\n".join(md_parts), title, source_url)
        if _md_body_len(final_md) < 80 and not pdf_saved:
            counters["skipped"] += 1
            telemetry.log("SKIP", TELEMETRY_KEY, f"{subdir_name}/{slug}: sparse/empty content")
            telemetry.update_section(TELEMETRY_KEY, skipped_count=counters["skipped"])
            telemetry.flush()
            continue

        atomic_write_text(md_dest, final_md)
        meta = {"status": "ok", "site": site_key, "url": source_url, "title": title, "file": str(md_dest)}
        if pdf_saved:
            meta["pdf"] = pdf_saved
        manifest.record(item_id, meta)
        counters["downloaded"] += 1
        site_count += 1
        telemetry.log("OK", TELEMETRY_KEY, f"Saved {subdir_name}/{md_dest.name}")
        telemetry.update_section(
            TELEMETRY_KEY,
            downloaded_count=counters["downloaded"],
            skipped_count=counters["skipped"],
            error_count=counters["errors"],
        )
        telemetry.flush()


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest netcode, game balance, and studio engineering blogs.")
    parser.add_argument(
        "--site",
        choices=["all", "gaffer", "raphkoster", "riot", "activision", "guerrilla"],
        default="all",
    )
    parser.add_argument("--limit-per-site", type=int, default=50)
    parser.add_argument("--max-mb", type=int, default=100)
    parser.add_argument("--prescan", action="store_true", help="Discover totals without downloading")
    args = parser.parse_args()

    manifest = ManifestStore(namespace="dev_blogs")
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(1.2)
    blocked_hosts: Set[str] = set()

    sites = ["gaffer", "raphkoster", "riot", "activision", "guerrilla"] if args.site == "all" else [args.site]
    discovered_map: Dict[str, List[Tuple[str, str, str]]] = {}

    telemetry.update_section(TELEMETRY_KEY, status="prescanning" if args.prescan else "running", current_item="discovering dev blogs")
    telemetry.flush()

    if "gaffer" in sites:
        discovered_map["gaffer"] = discover_gaffer(session, limiter, blocked_hosts)
    if "raphkoster" in sites:
        discovered_map["raphkoster"] = discover_raphkoster(session, limiter, blocked_hosts)
    if "riot" in sites:
        discovered_map["riot"] = discover_riot(session, limiter, blocked_hosts)
    if "activision" in sites:
        discovered_map["activision"] = discover_activision(session, limiter, blocked_hosts)
    if "guerrilla" in sites:
        discovered_map["guerrilla"] = discover_guerrilla(session, limiter, blocked_hosts)

    total_discovered = sum(len(v) for v in discovered_map.values())
    capped_total = sum(min(len(v), args.limit_per_site) if args.limit_per_site > 0 else len(v) for v in discovered_map.values())

    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=total_discovered,
        est_total_bytes=capped_total * 220_000,
        status="prescanned" if args.prescan else "running",
        current_item="",
    )
    summary_parts = [f"{k}={len(v)}" for k, v in discovered_map.items()]
    telemetry.log("INFO", TELEMETRY_KEY, f"Discovered {total_discovered} items ({', '.join(summary_parts)})")
    if blocked_hosts:
        telemetry.log("WARN", TELEMETRY_KEY, f"Blocked hosts during discovery: {sorted(blocked_hosts)}")
    telemetry.flush()

    if args.prescan:
        print(f"PRESCAN discovered={total_discovered} ({', '.join(summary_parts)}) blocked={sorted(blocked_hosts)}")
        return

    counters = {"downloaded": 0, "skipped": 0, "errors": 0}
    site_cfg = [
        ("gaffer", "gafferongames", False),
        ("raphkoster", "raphkoster", False),
        ("riot", "riot_tech", False),
        ("activision", "activision_research", True),
        ("guerrilla", "guerrilla_tech", True),
    ]
    for s_key, subdir, check_pdfs in site_cfg:
        if s_key not in discovered_map:
            continue
        _harvest_html_or_pdf_site(
            site_key=s_key,
            subdir_name=subdir,
            items=discovered_map[s_key],
            limit_per_site=args.limit_per_site,
            max_mb=args.max_mb,
            manifest=manifest,
            telemetry=telemetry,
            session=session,
            limiter=limiter,
            blocked_hosts=blocked_hosts,
            counters=counters,
            check_pdfs=check_pdfs,
        )

    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=total_discovered,
        downloaded_count=counters["downloaded"],
        skipped_count=counters["skipped"],
        error_count=counters["errors"],
        status="done",
        current_item="",
    )
    telemetry.log(
        "OK",
        TELEMETRY_KEY,
        f"Completed dev_blogs harvest: discovered={total_discovered}, downloaded={counters['downloaded']}, skipped={counters['skipped']}, errors={counters['errors']}, blocked={sorted(blocked_hosts)}",
    )
    telemetry.flush()

    print(
        f"DONE discovered={total_discovered} downloaded={counters['downloaded']} "
        f"skipped={counters['skipped']} errors={counters['errors']} blocked_hosts={sorted(blocked_hosts)}"
    )


if __name__ == "__main__":
    main()
