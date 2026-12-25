"""Tier 2 Yoink harvester for foundational swarm, crowd, locomotion, and constraint physics papers."""

from __future__ import annotations

import argparse
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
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

TELEMETRY_KEY = "papers_swarms"
MANIFEST_NAMESPACE = "papers_swarms"
TARGET_BUCKET = BUCKETS["papers_swarms"]

ARXIV_API_URL = "https://export.arxiv.org/api/query"
ARXIV_QUERY = (
    '"crowd simulation" OR "boids" OR "position based dynamics" '
    'OR "game balancing" OR "multiplayer matchmaking"'
)
ARXIV_MAX_RESULTS = 35

ORANGEDUCK_KEYWORDS = (
    "motion",
    "matching",
    "inertial",
    "spring",
    "damper",
    "pfnn",
    "phase",
    "locomotion",
    "animation",
    "character",
    "inverse-kinematics",
    "inverse kinematics",
    "foot-locking",
    "foot locking",
    "control-operators",
    "control operators",
    "movement",
    "displacement",
    "quaternion",
    "sdf",
    "collision",
    "polar",
    "decomposition",
    "pose",
    "rig",
    "skeleton",
    "cloth",
    "physics",
    "flow",
    "neural",
    "lerp",
    "slerp",
    "deform",
    "ragdoll",
    "joint",
)

KESEN_KEYWORDS = (
    "crowd",
    "swarm",
    "flocking",
    "locomotion",
    "character animation",
    "motion matching",
    "position based",
    "ragdoll",
    "cloth",
    "rope",
    "tentacle",
)

PAYWALL_HOSTS = (
    "dl.acm.org",
    "portal.acm.org",
    "ieeexplore.ieee.org",
    "link.springer.com",
    "sciencedirect.com",
    "onlinelibrary.wiley.com",
)

SKIP_PROJECT_HOSTS = (
    "youtube.com",
    "youtu.be",
    "vimeo.com",
    "twitter.com",
    "x.com",
)


@dataclass
class HarvestItem:
    source_tag: str
    subdir: str
    kind: str  # "html", "pdf", "arxiv", "kesen_paper"
    url: str
    title: str
    slug: str
    extra_urls: List[str] = field(default_factory=list)
    abstract: str = ""
    authors: str = ""
    published: str = ""


@dataclass
class RunStats:
    discovered: int = 0
    downloaded: int = 0
    skipped: int = 0
    errors: int = 0
    blocked_hosts: Set[str] = field(default_factory=set)


def _host_of(url: str) -> str:
    return urlparse(url).netloc.lower()


def _is_paywall(url: str) -> bool:
    low = url.lower()
    return any(h in low for h in PAYWALL_HOSTS)


def _normalize_arxiv_pdf(url: str) -> Optional[str]:
    low = url.lower()
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]+\.[0-9]+(?:v\d+)?|[a-z-]+/\d+(?:v\d+)?)", low)
    if not m:
        return None
    arxiv_id = m.group(1)
    if arxiv_id.endswith(".pdf"):
        arxiv_id = arxiv_id[:-4]
    return f"https://arxiv.org/pdf/{arxiv_id}.pdf"


def _is_valid_pdf(path: Path) -> bool:
    try:
        with open(path, "rb") as fh:
            head = fh.read(16)
        return b"%pdf-" in head.lower()
    except OSError:
        return False


def _ensure_md_header(md_text: str, title: str, source_url: str) -> str:
    clean_title = " ".join((title or "Untitled").split())
    expected_prefix = f"# {clean_title}\nSource: {source_url}\n\n"
    if md_text.startswith(expected_prefix):
        return md_text
    lines = md_text.splitlines()
    if lines and lines[0].startswith("# "):
        idx = 1
        if idx < len(lines) and lines[idx].lower().startswith("source:"):
            idx += 1
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        body = "\n".join(lines[idx:])
        return expected_prefix + body
    return expected_prefix + md_text


def _safe_fetch(
    url: str,
    session,
    limiter: RateLimiter,
    stats: RunStats,
    telemetry: TelemetryStore,
    timeout: int = 30,
):
    host = _host_of(url)
    if host and host in stats.blocked_hosts:
        return "blocked", None, f"host {host} already marked blocked"
    st, resp, reason = fetch_with_backoff(url, session, limiter, timeout=timeout)
    if st == "blocked":
        if host:
            stats.blocked_hosts.add(host)
        telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED {host or url}: {reason}")
        telemetry.flush()
    return st, resp, reason


def discover_reynolds(session, limiter: RateLimiter, stats: RunStats, telemetry: TelemetryStore) -> List[HarvestItem]:
    items: List[HarvestItem] = [
        HarvestItem(
            source_tag="reynolds",
            subdir="reynolds",
            kind="html",
            url="https://www.red3d.com/cwr/boids/",
            title="Boids (Flocks, Herds, and Schools: a Distributed Behavioral Model) - Craig Reynolds",
            slug="reynolds_boids",
        ),
        HarvestItem(
            source_tag="reynolds",
            subdir="reynolds",
            kind="html",
            url="https://www.red3d.com/cwr/steer/gdc99/",
            title="Steering Behaviors For Autonomous Characters (GDC 1999) - Craig Reynolds",
            slug="reynolds_steering_behaviors_gdc99",
        ),
        HarvestItem(
            source_tag="reynolds",
            subdir="reynolds",
            kind="html",
            url="https://www.red3d.com/cwr/steer/",
            title="Steering Behaviors For Autonomous Characters (Index & Notes) - Craig Reynolds",
            slug="reynolds_steering_behaviors_index",
        ),
        HarvestItem(
            source_tag="reynolds",
            subdir="reynolds",
            kind="html",
            url="https://www.red3d.com/cwr/papers/1987/boids.html",
            title="Flocks, Herds, and Schools: A Distributed Behavioral Model (SIGGRAPH 1987 Abstract) - Craig Reynolds",
            slug="reynolds_1987_boids_abstract",
        ),
        HarvestItem(
            source_tag="reynolds",
            subdir="reynolds",
            kind="pdf",
            url="https://www.red3d.com/cwr/papers/1987/SIGGRAPH87.pdf",
            title="Flocks, Herds, and Schools: A Distributed Behavioral Model (SIGGRAPH 1987 Paper) - Craig Reynolds",
            slug="reynolds_1987_siggraph87_boids",
        ),
    ]
    return items


def discover_orangeduck(session, limiter: RateLimiter, stats: RunStats, telemetry: TelemetryStore) -> List[HarvestItem]:
    base = "https://theorangeduck.com"
    index_urls = [
        f"{base}/page/all",
        f"{base}/page/publications",
        f"{base}/",
    ]
    page_titles: Dict[str, str] = {}
    pdf_links: Dict[str, str] = {}

    for idx_url in index_urls:
        st, resp, reason = _safe_fetch(idx_url, session, limiter, stats, telemetry)
        if st != "ok" or resp is None:
            if st != "blocked":
                telemetry.log("WARN", TELEMETRY_KEY, f"OrangeDuck index failed ({idx_url}): {reason}")
            continue
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"].strip()
            abs_url = urljoin(idx_url, href)
            low = abs_url.lower()
            lbl = " ".join(a.get_text(" ", strip=True).split())

            if low.endswith(".pdf") and not _is_paywall(low):
                pdf_title = lbl if lbl and not lbl.lower().startswith("[") else Path(urlparse(abs_url).path).stem
                if low not in pdf_links or len(pdf_title) > len(pdf_links[low]):
                    pdf_links[low] = pdf_title
                continue

            if "theorangeduck.com/page/" in low:
                path_low = urlparse(abs_url).path.lower().rstrip("/")
                if path_low in (
                    "/page/projects",
                    "/page/publications",
                    "/page/writing",
                    "/page/about",
                    "/page/all",
                    "/page/microblog",
                ):
                    continue
                canonical = abs_url.split("#")[0]
                key = canonical.lower()
                # Prefer descriptive titles over short hex hash labels like 0xd9fb
                is_hex_lbl = bool(re.fullmatch(r"0x[0-9a-f]+", lbl.lower()))
                prev = page_titles.get(key, "")
                if key not in page_titles or (not is_hex_lbl and (not prev or re.fullmatch(r"0x[0-9a-f]+", prev.lower()))):
                    page_titles[key] = lbl or Path(path_low).name

    items: List[HarvestItem] = []
    seen_urls: Set[str] = set()

    for url_low, title in sorted(page_titles.items(), key=lambda kv: kv[0]):
        comb = f"{title} {url_low}".lower()
        if any(kw in comb for kw in ORANGEDUCK_KEYWORDS):
            if url_low not in seen_urls:
                seen_urls.add(url_low)
                slug = slugify(f"orangeduck_{Path(urlparse(url_low).path).name}", 80)
                items.append(
                    HarvestItem(
                        source_tag="orangeduck",
                        subdir="orangeduck",
                        kind="html",
                        url=url_low,
                        title=f"{title} - Daniel Holden",
                        slug=slug,
                    )
                )

    for pdf_low, title in sorted(pdf_links.items(), key=lambda kv: kv[0]):
        if pdf_low not in seen_urls:
            seen_urls.add(pdf_low)
            stem = Path(urlparse(pdf_low).path).stem
            items.append(
                HarvestItem(
                    source_tag="orangeduck",
                    subdir="orangeduck",
                    kind="pdf",
                    url=pdf_low,
                    title=f"{title or stem} - Daniel Holden",
                    slug=slugify(f"orangeduck_pdf_{stem}", 80),
                )
            )
    return items


def discover_macklin(session, limiter: RateLimiter, stats: RunStats, telemetry: TelemetryStore) -> List[HarvestItem]:
    urls_to_try = [
        "https://mmacklin.com/publications.html",
        "https://blog.mmacklin.com/publications/",
        "https://blog.mmacklin.com/",
    ]
    found_pdfs: Dict[str, Tuple[str, str]] = {}  # url_low -> (url, title)

    for page_url in urls_to_try:
        st, resp, reason = _safe_fetch(page_url, session, limiter, stats, telemetry)
        if st != "ok" or resp is None:
            telemetry.log("INFO", TELEMETRY_KEY, f"Macklin page {page_url} skipped: {reason}")
            continue
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", href=True):
            abs_url = urljoin(page_url, a["href"].strip())
            low = abs_url.lower()
            if _is_paywall(low):
                continue

            arxiv_pdf = _normalize_arxiv_pdf(abs_url)
            if arxiv_pdf:
                target_url = arxiv_pdf
            elif urlparse(abs_url).path.lower().endswith(".pdf"):
                target_url = abs_url
            else:
                continue

            # Gather context title from enclosing paragraph/list item
            parent = a.find_parent(["li", "p", "div", "tr"])
            ctx_txt = " ".join(parent.get_text(" ", strip=True).split()) if parent else ""
            a_txt = " ".join(a.get_text(" ", strip=True).split())
            stem = Path(urlparse(target_url).path).stem
            label = ctx_txt[:140] if len(ctx_txt) > 12 else (a_txt or stem)
            if a_txt and a_txt.lower() not in ("[pdf]", "pdf", "[paper]", "paper"):
                label = f"{label} ({a_txt})" if a_txt not in label else label
            t_low = target_url.lower()
            if t_low not in found_pdfs:
                found_pdfs[t_low] = (target_url, label)

    items: List[HarvestItem] = []
    for t_low, (orig_url, label) in sorted(found_pdfs.items(), key=lambda kv: kv[0]):
        stem = Path(urlparse(orig_url).path).stem
        items.append(
            HarvestItem(
                source_tag="macklin",
                subdir="macklin",
                kind="pdf",
                url=orig_url,
                title=f"{label} - Miles Macklin",
                slug=slugify(f"macklin_{stem}", 80),
            )
        )
    return items


def discover_arxiv(session, limiter: RateLimiter, stats: RunStats, telemetry: TelemetryStore) -> List[HarvestItem]:
    limiter.wait()
    items: List[HarvestItem] = []
    try:
        resp = session.get(
            ARXIV_API_URL,
            params={
                "search_query": ARXIV_QUERY,
                "start": 0,
                "max_results": ARXIV_MAX_RESULTS,
                "sortBy": "relevance",
                "sortOrder": "descending",
            },
            timeout=30,
        )
        if resp.status_code in (401, 403, 429):
            stats.blocked_hosts.add("export.arxiv.org")
            telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED export.arxiv.org: HTTP {resp.status_code}")
            return items
        resp.raise_for_status()
    except Exception as exc:
        stats.errors += 1
        telemetry.log("ERR", TELEMETRY_KEY, f"arXiv API error: {exc}")
        return items

    try:
        root = ET.fromstring(resp.text)
    except ET.ParseError as exc:
        stats.errors += 1
        telemetry.log("ERR", TELEMETRY_KEY, f"arXiv XML parse error: {exc}")
        return items

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entry in root.findall("atom:entry", ns):
        raw_id = (entry.findtext("atom:id", "", ns) or "").strip()
        title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
        summary = " ".join((entry.findtext("atom:summary", "", ns) or "").split())
        published = (entry.findtext("atom:published", "", ns) or "").strip()
        authors = ", ".join(
            " ".join((a.findtext("atom:name", "", ns) or "").split())
            for a in entry.findall("atom:author", ns)
            if (a.findtext("atom:name", "", ns) or "").strip()
        )
        pdf_url = ""
        for link in entry.findall("atom:link", ns):
            l_title = (link.attrib.get("title") or "").lower()
            l_type = (link.attrib.get("type") or "").lower()
            href = (link.attrib.get("href") or "").strip()
            if l_title == "pdf" or l_type == "application/pdf":
                pdf_url = href
                break
        if not pdf_url and raw_id:
            pdf_url = _normalize_arxiv_pdf(raw_id) or ""
        if not pdf_url:
            continue
        if pdf_url.startswith("http://"):
            pdf_url = "https://" + pdf_url[len("http://"):]
        if not pdf_url.lower().endswith(".pdf"):
            pdf_url = pdf_url + ".pdf"

        arxiv_id = Path(urlparse(raw_id or pdf_url).path).name.replace(".pdf", "")
        items.append(
            HarvestItem(
                source_tag="arxiv",
                subdir="arxiv",
                kind="arxiv",
                url=pdf_url,
                title=title or arxiv_id,
                slug=slugify(f"arxiv_{arxiv_id}_{title[:45]}", 80),
                extra_urls=[raw_id] if raw_id else [],
                abstract=summary,
                authors=authors,
                published=published,
            )
        )
    return items[:ARXIV_MAX_RESULTS]


def _normalize_kesen_url(url: str) -> str:
    # www.realtimerendering.com/kesen/* returns 403 while kesen.realtimerendering.com/* serves the exact pages openly.
    return re.sub(
        r"^https?://www\.realtimerendering\.com/kesen/",
        "https://kesen.realtimerendering.com/",
        url,
        flags=re.IGNORECASE,
    )


def discover_kesen(session, limiter: RateLimiter, stats: RunStats, telemetry: TelemetryStore) -> List[HarvestItem]:
    root_url = "https://kesen.realtimerendering.com/"
    st, resp, reason = _safe_fetch(root_url, session, limiter, stats, telemetry)
    if st != "ok" or resp is None:
        telemetry.log("WARN", TELEMETRY_KEY, f"Ke-Sen root failed: {reason}")
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    sig_pages: List[str] = []
    seen_pages: Set[str] = set()

    for a in soup.find_all("a", href=True):
        abs_url = _normalize_kesen_url(urljoin(root_url, a["href"].strip()))
        low = abs_url.lower()
        m = re.search(r"/siga?(20\d{2})(?:papers)?\.html?$", low)
        if m:
            year = int(m.group(1))
            if year >= 2019 and low not in seen_pages:
                seen_pages.add(low)
                sig_pages.append(abs_url)

    items: List[HarvestItem] = []
    seen_titles: Set[str] = set()

    for sp in sig_pages:
        st2, r2, reason2 = _safe_fetch(sp, session, limiter, stats, telemetry)
        if st2 != "ok" or r2 is None:
            continue
        sp_soup = BeautifulSoup(r2.text, "html.parser")
        conf_tag = Path(urlparse(sp).path).stem

        for dt in sp_soup.find_all("dt"):
            title = " ".join(dt.get_text(" ", strip=True).split())
            if not title:
                continue
            dd = dt.find_next_sibling("dd")
            dd_txt = " ".join(dd.get_text(" ", strip=True).split()) if dd else ""
            comb = f"{title} {dd_txt}".lower()
            if not any(kw in comb for kw in KESEN_KEYWORDS):
                continue

            t_key = title.lower()
            if t_key in seen_titles:
                continue
            seen_titles.add(t_key)

            candidate_urls: List[str] = []
            seen_cands: Set[str] = set()
            for container in (dt, dd):
                if container is None:
                    continue
                for a in container.find_all("a", href=True):
                    href = urljoin(sp, a["href"].strip())
                    h_low = href.lower()
                    if not h_low.startswith("http"):
                        continue
                    if _is_paywall(h_low) or any(sk in h_low for sk in SKIP_PROJECT_HOSTS):
                        continue
                    if h_low not in seen_cands:
                        seen_cands.add(h_low)
                        candidate_urls.append(href)

            if not candidate_urls:
                continue

            items.append(
                HarvestItem(
                    source_tag="kesen_siggraph",
                    subdir="kesen_siggraph",
                    kind="kesen_paper",
                    url=candidate_urls[0],
                    title=f"{title} ({conf_tag})",
                    slug=slugify(f"kesen_{conf_tag}_{title[:55]}", 80),
                    extra_urls=candidate_urls,
                )
            )
    return items


def _title_tokens(title: str) -> Set[str]:
    clean = re.sub(r"\([^)]*\)$", "", title.lower())
    return {w for w in re.findall(r"[a-z0-9]{4,}", clean) if w not in {"with", "from", "using", "based", "real", "time", "paper"}}


def _resolve_kesen_pdf(
    item: HarvestItem,
    session,
    limiter: RateLimiter,
    stats: RunStats,
    telemetry: TelemetryStore,
) -> Optional[str]:
    # 1. Check direct PDF or arXiv links first
    for u in item.extra_urls:
        u_low = u.lower()
        if _is_paywall(u_low):
            continue
        arxiv_pdf = _normalize_arxiv_pdf(u)
        if arxiv_pdf:
            return arxiv_pdf
        if urlparse(u).path.lower().endswith(".pdf"):
            return u

    # 2. Fetch up to 2 project pages to locate open author PDF
    tokens = _title_tokens(item.title)
    for proj_url in item.extra_urls[:2]:
        host = _host_of(proj_url)
        if not proj_url.lower().startswith("http") or (host and host in stats.blocked_hosts):
            continue
        st, resp, _ = _safe_fetch(proj_url, session, limiter, stats, telemetry, timeout=20)
        if st != "ok" or resp is None:
            continue
        ctype = resp.headers.get("Content-Type", "").lower()
        if "application/pdf" in ctype:
            return proj_url
        if "text/html" not in ctype:
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        candidates: List[Tuple[int, str]] = []
        for a in soup.find_all("a", href=True):
            href = urljoin(proj_url, a["href"].strip())
            h_low = href.lower()
            if _is_paywall(h_low):
                continue
            arxiv_pdf = _normalize_arxiv_pdf(href)
            pdf_target = arxiv_pdf or (href if urlparse(href).path.lower().endswith(".pdf") else None)
            if not pdf_target:
                continue
            p_low = pdf_target.lower()
            a_txt = a.get_text(" ", strip=True).lower()
            parent = a.find_parent(["li", "p", "div", "tr", "td"])
            ctx = (parent.get_text(" ", strip=True).lower()[:300] if parent else "") + " " + a_txt + " " + p_low
            overlap = sum(1 for tok in tokens if tok in ctx)
            score = overlap * 10
            if any(w in (a_txt + " " + p_low) for w in ("paper", "preprint", "author", "camera")):
                score += 4
            if any(w in (a_txt + " " + p_low) for w in ("supp", "supplemental", "slides", "poster", "bibtex")):
                score -= 5
            candidates.append((score, pdf_target))

        if not candidates:
            continue
        candidates.sort(key=lambda x: x[0], reverse=True)
        best_score, best_url = candidates[0]
        # On multi-paper publications pages (>3 PDFs), require title-token overlap to avoid saving an unrelated paper
        unique_pdfs = {c[1].lower() for c in candidates}
        if len(unique_pdfs) > 3 and best_score < 10:
            continue
        return best_url
    return None


def _process_html_item(
    item: HarvestItem,
    dest_dir: Path,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
    stats: RunStats,
) -> str:
    md_dest = dest_dir / f"{item.slug}.md"
    item_id = f"{item.source_tag}::{item.url.lower()}"
    if manifest.is_fresh(item_id) and md_dest.exists():
        return "skipped"

    telemetry.update_section(TELEMETRY_KEY, status="running", current_item=md_dest.name)
    telemetry.flush()

    st, resp, reason = _safe_fetch(item.url, session, limiter, stats, telemetry)
    if st == "blocked":
        return "blocked"
    if st != "ok" or resp is None:
        telemetry.log("ERR", TELEMETRY_KEY, f"HTML error {item.url}: {reason}")
        return "error"

    md_text = html_to_clean_md(resp.text, title=item.title, source_url=item.url)
    md_text = _ensure_md_header(md_text, item.title, item.url)
    if len(md_text.strip()) < 80:
        telemetry.log("SKIP", TELEMETRY_KEY, f"Empty HTML content: {item.url}")
        return "skipped"

    atomic_write_text(md_dest, md_text)
    manifest.record(item_id, {"status": "ok", "source": item.source_tag, "url": item.url, "file": str(md_dest)})
    telemetry.log("OK", TELEMETRY_KEY, f"Saved {md_dest.name}")
    return "downloaded"


def _process_pdf_item(
    item: HarvestItem,
    pdf_url: str,
    dest_dir: Path,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
    stats: RunStats,
    max_mb: int,
) -> str:
    host = _host_of(pdf_url)
    if host and host in stats.blocked_hosts:
        return "blocked"

    pdf_dest = dest_dir / f"{item.slug}.pdf"
    md_dest = dest_dir / f"{item.slug}.md"
    item_id = f"{item.source_tag}::{pdf_url.lower()}"
    if manifest.is_fresh(item_id) and pdf_dest.exists() and md_dest.exists():
        return "skipped"

    telemetry.update_section(TELEMETRY_KEY, status="running", current_item=md_dest.name)
    telemetry.flush()

    st, msg = atomic_download(pdf_url, pdf_dest, session, limiter, max_mb=max_mb)
    if st == "blocked":
        if host:
            stats.blocked_hosts.add(host)
        telemetry.log("WARN", TELEMETRY_KEY, f"BLOCKED {host or pdf_url}: {msg}")
        return "blocked"
    if st == "skipped":
        telemetry.log("SKIP", TELEMETRY_KEY, f"{pdf_dest.name}: {msg}")
        return "skipped"
    if st != "ok":
        telemetry.log("ERR", TELEMETRY_KEY, f"{pdf_dest.name}: {msg}")
        return "error"

    if not _is_valid_pdf(pdf_dest):
        pdf_dest.unlink(missing_ok=True)
        telemetry.log("SKIP", TELEMETRY_KEY, f"Non-PDF payload from {pdf_url}")
        return "skipped"

    source_url = item.extra_urls[0] if (item.kind == "arxiv" and item.extra_urls) else pdf_url
    try:
        pdf_md = extract_pdf_to_md(pdf_dest, title=item.title, source_url=source_url)
    except Exception as exc:
        telemetry.log("ERR", TELEMETRY_KEY, f"PDF extract failed {pdf_dest.name}: {exc}")
        return "error"

    if item.kind == "arxiv":
        meta_parts = []
        if item.authors:
            meta_parts.append(f"**Authors:** {item.authors}")
        if item.published:
            meta_parts.append(f"**Published:** {item.published}")
        if pdf_url:
            meta_parts.append(f"**PDF:** {pdf_url}")
        if item.abstract:
            meta_parts.append(f"\n## Abstract\n\n{item.abstract}\n")
        # Strip duplicate header from extract_pdf_to_md before merging abstract + body
        body_lines = pdf_md.splitlines()
        idx = 0
        if body_lines and body_lines[0].startswith("# "):
            idx = 1
            if idx < len(body_lines) and body_lines[idx].lower().startswith("source:"):
                idx += 1
            while idx < len(body_lines) and not body_lines[idx].strip():
                idx += 1
        merged = "\n".join(meta_parts) + "\n\n## Full Text\n\n" + "\n".join(body_lines[idx:])
        md_text = _ensure_md_header(merged, item.title, source_url)
    else:
        md_text = _ensure_md_header(pdf_md, item.title, source_url)

    atomic_write_text(md_dest, md_text)
    manifest.record(
        item_id,
        {"status": "ok", "source": item.source_tag, "url": pdf_url, "file": str(md_dest)},
    )
    telemetry.log("OK", TELEMETRY_KEY, f"Saved {md_dest.name}")
    return "downloaded"


def main() -> None:
    parser = argparse.ArgumentParser(description="Harvest swarm, crowd, locomotion, and constraint physics papers.")
    parser.add_argument("--prescan", action="store_true", help="Discover candidate items without downloading")
    parser.add_argument("--limit", type=int, default=0, help="Max downloaded items across this run (0 = unlimited)")
    parser.add_argument("--max-mb", type=int, default=150, help="Max single-PDF download size in MB")
    args = parser.parse_args()

    TARGET_BUCKET.mkdir(parents=True, exist_ok=True)
    manifest = ManifestStore(namespace=MANIFEST_NAMESPACE)
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(1.2)
    stats = RunStats()

    telemetry.update_section(TELEMETRY_KEY, status="running", current_item="discovering sources")
    telemetry.flush()

    reynolds_items = discover_reynolds(session, limiter, stats, telemetry)
    orangeduck_items = discover_orangeduck(session, limiter, stats, telemetry)
    macklin_items = discover_macklin(session, limiter, stats, telemetry)
    arxiv_items = discover_arxiv(session, limiter, stats, telemetry)
    kesen_items = discover_kesen(session, limiter, stats, telemetry)

    all_items = reynolds_items + orangeduck_items + macklin_items + arxiv_items + kesen_items
    stats.discovered = len(all_items)

    summary_msg = (
        f"Discovered {stats.discovered} items "
        f"(Reynolds={len(reynolds_items)}, OrangeDuck={len(orangeduck_items)}, "
        f"Macklin={len(macklin_items)}, arXiv={len(arxiv_items)}, KeSen={len(kesen_items)})"
    )
    telemetry.log("INFO", TELEMETRY_KEY, summary_msg)
    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=stats.discovered,
        est_total_bytes=stats.discovered * 1_500_000,
        status="prescanned" if args.prescan else "running",
        current_item="" if args.prescan else "starting downloads",
    )
    telemetry.flush()
    print(summary_msg)

    if args.prescan:
        return

    for item in all_items:
        if args.limit > 0 and stats.downloaded >= args.limit:
            break

        dest_dir = TARGET_BUCKET / item.subdir
        dest_dir.mkdir(parents=True, exist_ok=True)

        if item.kind == "html":
            outcome = _process_html_item(item, dest_dir, manifest, telemetry, session, limiter, stats)
        elif item.kind in ("pdf", "arxiv"):
            outcome = _process_pdf_item(item, item.url, dest_dir, manifest, telemetry, session, limiter, stats, args.max_mb)
        elif item.kind == "kesen_paper":
            resolved_pdf = _resolve_kesen_pdf(item, session, limiter, stats, telemetry)
            if not resolved_pdf:
                outcome = "skipped"
                telemetry.log("SKIP", TELEMETRY_KEY, f"No open PDF found for Ke-Sen paper: {item.title[:60]}")
            else:
                outcome = _process_pdf_item(item, resolved_pdf, dest_dir, manifest, telemetry, session, limiter, stats, args.max_mb)
        else:
            outcome = "skipped"

        if outcome == "downloaded":
            stats.downloaded += 1
        elif outcome == "skipped":
            stats.skipped += 1
        elif outcome in ("error", "blocked"):
            stats.errors += 1

        telemetry.update_section(
            TELEMETRY_KEY,
            downloaded_count=stats.downloaded,
            skipped_count=stats.skipped,
            error_count=stats.errors,
        )
        telemetry.flush()

    telemetry.update_section(
        TELEMETRY_KEY,
        discovered_total=stats.discovered,
        downloaded_count=stats.downloaded,
        skipped_count=stats.skipped,
        error_count=stats.errors,
        status="done",
        current_item="",
    )
    telemetry.log(
        "OK",
        TELEMETRY_KEY,
        f"Finished papers_swarms: discovered={stats.discovered}, downloaded={stats.downloaded}, "
        f"skipped={stats.skipped}, errors={stats.errors}, blocked_hosts={sorted(stats.blocked_hosts)}",
    )
    telemetry.flush()

    print(
        f"RESULT discovered={stats.discovered} downloaded={stats.downloaded} "
        f"skipped={stats.skipped} errors={stats.errors} blocked_hosts={sorted(stats.blocked_hosts)}"
    )


if __name__ == "__main__":
    main()
