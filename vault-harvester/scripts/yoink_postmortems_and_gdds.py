"""Tier 3 Yoink harvester for GameDeveloper.com / Gamasutra written postmortems and historical GDD bibles."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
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

ARCHIVE_SEARCH_URL = "https://archive.org/advancedsearch.php"
WAYBACK_CDX_URL = "https://web.archive.org/cdx/search/cdx"

GDD_ARCHIVE_QUERY = (
    '("game design document" OR "design bible" OR "doom bible" OR "game pitch") '
    "AND mediatype:texts AND NOT collection:inlibrary"
)
GAMASUTRA_ARCHIVE_QUERY = (
    '(gamasutra OR "gamedeveloper.com") AND (postmortem OR "post mortem") '
    "AND mediatype:texts AND NOT collection:inlibrary"
)

_TITLE_NOISE_RE = re.compile(
    r"^(?:gamasutra\s*-\s*features\s*-\s*|game developer\s*[-|:]\s*)",
    re.IGNORECASE,
)
_GAMEDOCS_SKIP_TOKENS = (
    "?",
    "/author/",
    "/category/",
    "/tag/",
    "/page/",
    "/wp-",
    "/.well-known/",
    "/feed",
    "/comments",
)
_BOILERPLATE_LINE_TOKENS = (
    "click to share on",
    "share this:",
    "related",
    "skip to main content",
    "wayback machine",
)


def _clean_title(raw: str, fallback: str) -> str:
    txt = re.sub(r"\s+", " ", (raw or "")).strip()
    txt = _TITLE_NOISE_RE.sub("", txt).strip()
    txt = re.sub(r"\s*\|\s*game documents\s*$", "", txt, flags=re.IGNORECASE).strip()
    txt = re.sub(r"\s*\|\s*game developer\s*$", "", txt, flags=re.IGNORECASE).strip()
    return txt or fallback


def _extract_html_title(html_text: str, fallback: str) -> str:
    soup = BeautifulSoup(html_text, "html.parser")
    for sel in ("h1", "article h2", "title"):
        el = soup.select_one(sel)
        if el:
            txt = el.get_text(" ", strip=True)
            if txt and "wayback machine" not in txt.lower():
                return _clean_title(txt, fallback)
    return _clean_title(fallback, "Untitled")


def _body_char_count(md_text: str) -> int:
    lines = md_text.splitlines()
    body_lines: List[str] = []
    for line in lines[2:]:
        low = line.strip().lower()
        if not low:
            continue
        if any(tok in low for tok in _BOILERPLATE_LINE_TOKENS):
            continue
        body_lines.append(line.strip())
    return len(" ".join(body_lines))


def _ensure_required_header(md_text: str, title: str, source_url: str) -> str:
    expected_prefix = f"# {title.strip() or 'Untitled'}\nSource: {source_url}\n\n"
    if md_text.startswith("# ") and "\nSource: " in md_text[:300]:
        return md_text
    return expected_prefix + md_text.lstrip()


def _search_archive_org(
    query: str,
    rows: int,
    session,
    limiter: RateLimiter,
) -> List[Dict[str, Any]]:
    limiter.wait()
    resp = session.get(
        ARCHIVE_SEARCH_URL,
        params={
            "q": query,
            "fl[]": ["identifier", "title", "year", "creator", "mediatype"],
            "rows": rows,
            "page": 1,
            "output": "json",
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json().get("response", {}).get("docs", [])


def _harvest_archive_item(
    doc: Dict[str, Any],
    out_dir: Path,
    item_prefix: str,
    manifest: ManifestStore,
    session,
    limiter: RateLimiter,
    max_mb: int = 100,
) -> Tuple[str, Optional[Path], str]:
    """Download one Archive.org text item (_djvu.txt, .txt, or .pdf -> .md).

    Returns (outcome, md_path, detail) where outcome in {'ok', 'cached', 'skipped', 'blocked', 'error'}.
    """
    ident = str(doc.get("identifier") or "").strip()
    if not ident:
        return "skipped", None, "missing identifier"

    title = str(doc.get("title") or ident).strip()
    source_url = f"https://archive.org/details/{ident}"
    item_id = f"{item_prefix}::{ident.lower()}"
    md_dest = out_dir / f"{slugify(ident)}.md"

    if manifest.is_fresh(item_id) and md_dest.exists() and md_dest.stat().st_size > 0:
        return "cached", md_dest, "fresh in manifest"

    st, resp, reason = fetch_with_backoff(f"https://archive.org/metadata/{ident}", session, limiter)
    if st != "ok" or resp is None:
        return ("blocked" if st == "blocked" else "error"), None, reason

    try:
        files = resp.json().get("files", [])
    except Exception as exc:
        return "error", None, f"metadata json error: {exc}"

    txt_candidates = [f for f in files if str(f.get("name", "")).lower().endswith("_djvu.txt")]
    if not txt_candidates:
        txt_candidates = [f for f in files if str(f.get("name", "")).lower().endswith(".txt")]
    pdf_candidates = [f for f in files if str(f.get("name", "")).lower().endswith(".pdf")]

    saved_md = False
    last_reason = "no extractable text or pdf"

    if txt_candidates:
        fname = str(txt_candidates[0]["name"])
        dl_url = f"https://archive.org/download/{ident}/{fname}"
        tmp_txt = out_dir / f"{slugify(ident)}.raw.txt"
        d_st, d_msg = atomic_download(dl_url, tmp_txt, session, limiter, max_mb=max_mb)
        if d_st == "ok":
            raw_txt = tmp_txt.read_text(encoding="utf-8", errors="replace").strip()
            tmp_txt.unlink(missing_ok=True)
            if len(raw_txt) >= 120:
                header = (
                    f"# {title}\n"
                    f"Source: {source_url}\n\n"
                    f"Archive Identifier: {ident}\n"
                    f"Year: {doc.get('year', 'unknown')}\n"
                    f"Creator: {doc.get('creator', 'unknown')}\n\n"
                )
                atomic_write_text(md_dest, header + raw_txt + "\n")
                saved_md = True
            else:
                last_reason = "txt too short"
        elif d_st == "blocked":
            return "blocked", None, d_msg
        else:
            last_reason = d_msg

    if not saved_md and pdf_candidates:
        pfname = str(pdf_candidates[0]["name"])
        p_url = f"https://archive.org/download/{ident}/{pfname}"
        tmp_pdf = out_dir / f"{slugify(ident)}.tmp.pdf"
        p_st, p_msg = atomic_download(p_url, tmp_pdf, session, limiter, max_mb=max_mb)
        if p_st == "ok":
            try:
                md_text = extract_pdf_to_md(tmp_pdf, title=title, source_url=source_url)
                if _body_char_count(md_text) >= 120:
                    atomic_write_text(md_dest, _ensure_required_header(md_text, title, source_url))
                    saved_md = True
                else:
                    last_reason = "pdf had no extractable text"
            except Exception as exc:
                last_reason = f"pdf extract error: {exc}"
            finally:
                tmp_pdf.unlink(missing_ok=True)
        elif p_st == "blocked":
            return "blocked", None, p_msg
        elif p_st == "skipped":
            return "skipped", None, p_msg
        else:
            last_reason = p_msg

    if saved_md:
        manifest.record(
            item_id,
            {"status": "ok", "identifier": ident, "source": source_url, "file": str(md_dest)},
        )
        return "ok", md_dest, "saved"

    if not txt_candidates and not pdf_candidates:
        return "skipped", None, "no txt or pdf files in archive item"
    return "skipped", None, last_reason


def _query_cdx(params: Dict[str, Any], session, limiter: RateLimiter) -> List[List[str]]:
    limiter.wait()
    resp = session.get(WAYBACK_CDX_URL, params=params, timeout=30)
    if not resp.ok or not resp.text.strip():
        return []
    rows = resp.json()
    if not isinstance(rows, list) or len(rows) <= 1:
        return []
    return rows[1:]


def _discover_gamedocs(
    session,
    limiter: RateLimiter,
    telemetry: TelemetryStore,
    blocked_hosts: Set[str],
) -> Tuple[bool, List[Tuple[str, str, str]]]:
    """Check gamedocs.org live, falling back to Wayback CDX if down, parked, or blocked.

    Returns (used_wayback, items) where each item is (kind, fetch_url, canonical_url).
    """
    root_url = "https://gamedocs.org/"
    st, resp, reason = fetch_with_backoff(root_url, session, limiter, timeout=20, max_retries=2)
    live_items: List[Tuple[str, str, str]] = []

    if st == "blocked":
        blocked_hosts.add("gamedocs.org")
        telemetry.log("WARN", "gdd_bibles", f"BLOCKED gamedocs.org ({reason}); falling back to Wayback CDX")
    elif st == "ok" and resp is not None:
        low_html = resp.text.lower()
        soup = BeautifulSoup(resp.text, "html.parser")
        seen: Set[str] = set()
        for a in soup.find_all("a", href=True):
            abs_u = urljoin(root_url, a["href"].strip()).split("#")[0]
            u_low = abs_u.lower()
            if "gamedocs.org/" not in u_low:
                continue
            if any(tok in u_low for tok in _GAMEDOCS_SKIP_TOKENS):
                continue
            if urlparse(abs_u).path.strip("/") == "":
                continue
            if u_low not in seen:
                seen.add(u_low)
                kind = "pdf" if u_low.endswith(".pdf") else "html"
                live_items.append((kind, abs_u, abs_u))
        if "directadmin" not in low_html and len(live_items) >= 3:
            telemetry.log("INFO", "gdd_bibles", f"gamedocs.org live yielded {len(live_items)} links")
            return False, live_items
        telemetry.log("WARN", "gdd_bibles", "gamedocs.org appears parked/down; falling back to Wayback CDX")
    else:
        telemetry.log("WARN", "gdd_bibles", f"gamedocs.org unreachable ({reason}); falling back to Wayback CDX")

    telemetry.flush()
    rows = _query_cdx(
        {
            "url": "gamedocs.org/*",
            "output": "json",
            "fl": "original,mimetype,statuscode,timestamp",
            "filter": ["statuscode:200", "mimetype:text/html|application/pdf"],
            "collapse": "urlkey",
            "limit": 200,
        },
        session,
        limiter,
    )

    wb_items: List[Tuple[str, str, str]] = []
    seen_paths: Set[str] = set()
    for row in rows:
        if len(row) < 4:
            continue
        orig, mime, code, ts = row[0], row[1].lower(), row[2], row[3]
        if code != "200":
            continue
        orig_low = orig.lower()
        parsed = urlparse(orig)
        path_norm = parsed.path.rstrip("/").lower()
        if not path_norm:
            continue
        if "?" in orig_low or any(tok in orig_low for tok in _GAMEDOCS_SKIP_TOKENS):
            continue
        if path_norm in seen_paths:
            continue
        seen_paths.add(path_norm)
        kind = "pdf" if ("pdf" in mime or orig_low.endswith(".pdf")) else "html"
        wb_url = f"https://web.archive.org/web/{ts}id_/{orig}"
        wb_items.append((kind, wb_url, orig))

    telemetry.log("INFO", "gdd_bibles", f"Wayback CDX gamedocs.org discovered {len(wb_items)} unique snapshots")
    telemetry.flush()
    return True, wb_items


def _extract_gamedocs_html_and_pdfs(
    html_text: str,
    fetch_url: str,
    canonical_url: str,
    out_dir: Path,
    base_slug: str,
    session,
    limiter: RateLimiter,
) -> Optional[str]:
    soup = BeautifulSoup(html_text, "html.parser")
    title = _extract_html_title(html_text, base_slug)

    # Strip WordPress sharing/related widgets before converting to Markdown
    for sel in (
        ".sharedaddy",
        ".jp-relatedposts",
        ".post-navigation",
        ".nav-links",
        ".entry-meta",
        ".comments-area",
    ):
        for el in soup.select(sel):
            el.decompose()

    clean_html = str(soup)
    md_text = html_to_clean_md(clean_html, title=title, source_url=canonical_url)

    # Also check for linked .pdf files inside the article body
    art = soup.select_one("article, .entry-content, main") or soup
    pdf_notes: List[str] = []
    seen_pdfs: Set[str] = set()
    for a in art.find_all("a", href=True):
        href = urljoin(canonical_url, a["href"].strip())
        h_low = href.lower()
        if not h_low.endswith(".pdf") or h_low in seen_pdfs:
            continue
        seen_pdfs.add(h_low)
        # Try Wayback snapshot first if we are on Wayback, else direct
        dl_candidates = [href]
        if "web.archive.org/web/" in fetch_url.lower():
            ts_m = re.search(r"/web/(\d+)", fetch_url)
            if ts_m:
                dl_candidates.insert(0, f"https://web.archive.org/web/{ts_m.group(1)}id_/{href}")
        tmp_pdf = out_dir / f"{base_slug}_linked.tmp.pdf"
        for cand in dl_candidates:
            p_st, _ = atomic_download(cand, tmp_pdf, session, limiter, max_mb=80)
            if p_st == "ok":
                try:
                    extracted = extract_pdf_to_md(tmp_pdf, title=title, source_url=cand)
                    if _body_char_count(extracted) >= 120:
                        pdf_notes.append(extracted)
                        break
                except Exception:
                    pass
                finally:
                    tmp_pdf.unlink(missing_ok=True)
            tmp_pdf.unlink(missing_ok=True)

    if pdf_notes:
        combined = md_text.rstrip() + "\n\n---\n\n" + "\n\n".join(pdf_notes)
        return _ensure_required_header(combined, title, canonical_url)

    if _body_char_count(md_text) >= 220:
        return _ensure_required_header(md_text, title, canonical_url)
    return None


def harvest_gdd_bibles(
    limit: int,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
) -> Dict[str, Any]:
    section = "gdd_bibles"
    out_root = BUCKETS["gdd_bibles"]
    ia_dir = out_root / "archive_org"
    gd_dir = out_root / "gamedocs_org"
    ia_dir.mkdir(parents=True, exist_ok=True)
    gd_dir.mkdir(parents=True, exist_ok=True)

    blocked_hosts: Set[str] = set()
    telemetry.update_section(section, status="running", current_item="Querying Archive.org & gamedocs.org")
    telemetry.flush()

    ia_docs: List[Dict[str, Any]] = []
    try:
        ia_docs = _search_archive_org(GDD_ARCHIVE_QUERY, rows=100, session=session, limiter=limiter)
        telemetry.log("INFO", section, f"Archive.org GDD query discovered {len(ia_docs)} items")
    except Exception as exc:
        telemetry.log("ERR", section, f"Archive.org GDD query failed: {exc}")

    _, gamedocs_items = _discover_gamedocs(session, limiter, telemetry, blocked_hosts)

    discovered = len(ia_docs) + len(gamedocs_items)
    downloaded = 0
    skipped = 0
    errors = 0

    telemetry.update_section(
        section,
        discovered_total=discovered,
        est_total_bytes=discovered * 250_000,
        status="running",
    )
    telemetry.flush()

    for doc in ia_docs:
        if limit > 0 and downloaded >= limit:
            break
        ident = str(doc.get("identifier") or "").strip()
        if not ident:
            continue
        telemetry.update_section(section, current_item=f"[archive.org] {ident}")
        telemetry.flush()

        outcome, md_path, detail = _harvest_archive_item(
            doc, ia_dir, "gdd_archive", manifest, session, limiter, max_mb=100
        )
        if outcome in ("ok", "cached"):
            downloaded += 1
            if outcome == "ok" and md_path is not None:
                telemetry.log("OK", section, f"Saved {md_path.name}")
        elif outcome == "blocked":
            errors += 1
            blocked_hosts.add("archive.org")
            telemetry.log("WARN", section, f"BLOCKED archive.org/{ident}: {detail}")
        elif outcome == "skipped":
            skipped += 1
            telemetry.log("SKIP", section, f"{ident}: {detail}")
        else:
            errors += 1
            telemetry.log("ERR", section, f"{ident}: {detail}")

        telemetry.update_section(
            section,
            downloaded_count=downloaded,
            skipped_count=skipped,
            error_count=errors,
        )
        telemetry.flush()

    for kind, fetch_url, canonical_url in gamedocs_items:
        if limit > 0 and downloaded >= limit:
            break
        path_slug = slugify(urlparse(canonical_url).path.strip("/").replace("/", "_") or "gamedocs_item")
        item_id = f"gamedocs::{canonical_url.lower()}"
        md_dest = gd_dir / f"{path_slug}.md"

        if manifest.is_fresh(item_id) and md_dest.exists() and md_dest.stat().st_size > 0:
            downloaded += 1
            telemetry.update_section(section, downloaded_count=downloaded)
            continue

        telemetry.update_section(section, current_item=f"[gamedocs] {path_slug}")
        telemetry.flush()

        if kind == "pdf":
            tmp_pdf = gd_dir / f"{path_slug}.tmp.pdf"
            p_st, p_msg = atomic_download(fetch_url, tmp_pdf, session, limiter, max_mb=80)
            if p_st == "ok":
                try:
                    title = _clean_title(path_slug.replace("_", " ").replace("-", " ").title(), path_slug)
                    md_text = extract_pdf_to_md(tmp_pdf, title=title, source_url=canonical_url)
                    if _body_char_count(md_text) >= 120:
                        atomic_write_text(md_dest, _ensure_required_header(md_text, title, canonical_url))
                        manifest.record(item_id, {"status": "ok", "source": canonical_url, "file": str(md_dest)})
                        downloaded += 1
                        telemetry.log("OK", section, f"Saved {md_dest.name}")
                    else:
                        skipped += 1
                        telemetry.log("SKIP", section, f"{path_slug}: empty pdf text")
                except Exception as exc:
                    errors += 1
                    telemetry.log("ERR", section, f"{path_slug}: pdf extract failed: {exc}")
                finally:
                    tmp_pdf.unlink(missing_ok=True)
            elif p_st == "blocked":
                errors += 1
                blocked_hosts.add(urlparse(fetch_url).netloc.lower())
                telemetry.log("WARN", section, f"BLOCKED {path_slug}: {p_msg}")
            elif p_st == "skipped":
                skipped += 1
            else:
                errors += 1
                telemetry.log("ERR", section, f"{path_slug}: {p_msg}")
        else:
            st, resp, reason = fetch_with_backoff(fetch_url, session, limiter, timeout=30)
            if st == "blocked":
                errors += 1
                blocked_hosts.add(urlparse(fetch_url).netloc.lower())
                telemetry.log("WARN", section, f"BLOCKED {path_slug}: {reason}")
            elif st != "ok" or resp is None:
                errors += 1
                telemetry.log("ERR", section, f"{path_slug}: {reason}")
            else:
                md_text = _extract_gamedocs_html_and_pdfs(
                    resp.text, fetch_url, canonical_url, gd_dir, path_slug, session, limiter
                )
                if md_text:
                    atomic_write_text(md_dest, md_text)
                    manifest.record(item_id, {"status": "ok", "source": canonical_url, "file": str(md_dest)})
                    downloaded += 1
                    telemetry.log("OK", section, f"Saved {md_dest.name}")
                else:
                    skipped += 1
                    telemetry.log("SKIP", section, f"{path_slug}: thin stub with no linked PDF")

        telemetry.update_section(
            section,
            downloaded_count=downloaded,
            skipped_count=skipped,
            error_count=errors,
        )
        telemetry.flush()

    telemetry.update_section(
        section,
        discovered_total=discovered,
        downloaded_count=downloaded,
        skipped_count=skipped,
        error_count=errors,
        status="done",
        current_item="",
    )
    telemetry.flush()
    return {
        "discovered": discovered,
        "downloaded": downloaded,
        "skipped": skipped,
        "errors": errors,
        "blocked_hosts": sorted(blocked_hosts),
    }


def _discover_live_gamedeveloper(
    session,
    limiter: RateLimiter,
    telemetry: TelemetryStore,
    blocked_hosts: Set[str],
) -> Tuple[bool, List[Tuple[str, str]]]:
    """Politely probe gamedeveloper.com/design and /postmortems; collect live postmortems if unblocked."""
    section = "gamedeveloper"
    test_urls = [
        "https://www.gamedeveloper.com/design",
        "https://www.gamedeveloper.com/postmortems",
    ]
    for probe_url in test_urls:
        st, resp, reason = fetch_with_backoff(probe_url, session, limiter, timeout=20, max_retries=2)
        if st == "blocked":
            blocked_hosts.add("www.gamedeveloper.com")
            telemetry.log("WARN", section, f"BLOCKED on {probe_url}: {reason}. Falling back to Wayback/Archive.org")
            telemetry.flush()
            return True, []
        telemetry.log("INFO", section, f"Probe {probe_url} -> {st} ({reason or '200 OK'})")

    discovered: List[Tuple[str, str]] = []
    seen: Set[str] = set()
    st, resp, reason = fetch_with_backoff(
        "https://www.gamedeveloper.com/keyword/postmortems", session, limiter, timeout=20, max_retries=2
    )
    if st == "blocked":
        blocked_hosts.add("www.gamedeveloper.com")
        telemetry.log("WARN", section, f"BLOCKED on /keyword/postmortems: {reason}")
        telemetry.flush()
        return True, []

    if st == "ok" and resp is not None:
        soup = BeautifulSoup(resp.text, "html.parser")
        for a in soup.find_all("a", href=True):
            abs_u = urljoin("https://www.gamedeveloper.com/keyword/postmortems", a["href"].strip()).split("#")[0].split("?")[0]
            u_low = abs_u.lower()
            if "gamedeveloper.com/" not in u_low or "/keyword/" in u_low:
                continue
            if "postmortem" in u_low or "post-mortem" in u_low:
                if u_low not in seen:
                    seen.add(u_low)
                    lbl = a.get_text(" ", strip=True) or Path(urlparse(abs_u).path).stem
                    discovered.append((abs_u, lbl))

    telemetry.log("INFO", section, f"Live gamedeveloper.com/keyword/postmortems discovered {len(discovered)} postmortems")
    telemetry.flush()
    return False, discovered


def _discover_wayback_postmortems(
    session,
    limiter: RateLimiter,
    telemetry: TelemetryStore,
) -> List[Tuple[str, str, str]]:
    """Query Wayback CDX for classic Gamasutra & GameDeveloper written postmortems.

    Returns list of (fetch_url, canonical_url, label_hint).
    """
    section = "gamedeveloper"
    dedup: Dict[str, Tuple[str, str, bool, bool]] = {}

    # 1. Exact prompt CDX query + full prefix query with regex filter (preferring ?print=1)
    cdx_queries = [
        {
            "url": "gamasutra.com/view/feature/*postmortem*",
            "output": "json",
            "fl": "original,statuscode,timestamp",
            "collapse": "urlkey",
            "limit": 120,
        },
        {
            "url": "gamasutra.com/view/feature/*",
            "output": "json",
            "fl": "original,statuscode,timestamp",
            "filter": ["statuscode:200", "original:(?i).*postmortem.*"],
            "collapse": "urlkey",
            "limit": 800,
        },
        {
            "url": "gamedeveloper.com/*",
            "output": "json",
            "fl": "original,statuscode,timestamp",
            "filter": ["statuscode:200", "original:(?i).*/(classic-)?postmortem.*"],
            "collapse": "urlkey",
            "limit": 200,
        },
    ]

    for params in cdx_queries:
        try:
            rows = _query_cdx(params, session, limiter)
        except Exception as exc:
            telemetry.log("WARN", section, f"Wayback CDX query failed: {exc}")
            continue
        for row in rows:
            if len(row) < 3:
                continue
            orig, code, ts = row[0], row[1], row[2]
            if code != "200":
                continue
            orig_low = orig.lower()
            if any(bad in orig_low for bad in ("/__manifest", "/keyword/", "/author/", ".css", ".js", ".png", ".jpg")):
                continue
            m = re.search(r"/view/feature/(\d+)/", orig_low)
            if m:
                key = f"gamasutra:{m.group(1)}"
            else:
                key = urlparse(orig_low).path.rstrip("/")
            is_print = "print=1" in orig_low
            is_paged = "page=" in orig_low
            if key not in dedup:
                dedup[key] = (orig, ts, is_print, is_paged)
            else:
                _, _, prev_print, prev_paged = dedup[key]
                if (is_print and not prev_print) or (prev_paged and not is_paged and not prev_print):
                    dedup[key] = (orig, ts, is_print, is_paged)

    items: List[Tuple[str, str, str]] = []
    for orig, ts, _, _ in dedup.values():
        wb_url = f"https://web.archive.org/web/{ts}id_/{orig}"
        stem = Path(urlparse(orig).path).stem
        label = stem.replace("_", " ").replace("-", " ").strip() or "Gamasutra Postmortem"
        items.append((wb_url, orig, label))

    telemetry.log("INFO", section, f"Wayback CDX discovered {len(items)} unique Gamasutra/GD postmortems")
    telemetry.flush()
    return items


def harvest_postmortems(
    limit: int,
    manifest: ManifestStore,
    telemetry: TelemetryStore,
    session,
    limiter: RateLimiter,
) -> Dict[str, Any]:
    section = "gamedeveloper"
    out_root = BUCKETS["gamedeveloper"]
    live_dir = out_root / "gamedeveloper_live"
    wb_dir = out_root / "wayback_gamasutra"
    ia_dir = out_root / "archive_org"
    for d in (live_dir, wb_dir, ia_dir):
        d.mkdir(parents=True, exist_ok=True)

    blocked_hosts: Set[str] = set()
    telemetry.update_section(section, status="running", current_item="Probing gamedeveloper.com & Wayback CDX")
    telemetry.flush()

    gd_blocked, live_items = _discover_live_gamedeveloper(session, limiter, telemetry, blocked_hosts)
    wb_items = _discover_wayback_postmortems(session, limiter, telemetry)

    ia_docs: List[Dict[str, Any]] = []
    try:
        ia_docs = _search_archive_org(GAMASUTRA_ARCHIVE_QUERY, rows=40, session=session, limiter=limiter)
        telemetry.log("INFO", section, f"Archive.org Gamasutra query discovered {len(ia_docs)} items")
    except Exception as exc:
        telemetry.log("WARN", section, f"Archive.org Gamasutra query failed: {exc}")

    discovered = len(live_items) + len(wb_items) + len(ia_docs)
    downloaded = 0
    skipped = 0
    errors = 0

    telemetry.update_section(
        section,
        discovered_total=discovered,
        est_total_bytes=min(limit, discovered) * 25_000,
        status="running",
    )
    telemetry.flush()

    seen_slugs: Set[str] = set()

    # 1. Live gamedeveloper.com postmortems (only if not blocked)
    if not gd_blocked:
        for url, lbl in live_items:
            if limit > 0 and downloaded >= limit:
                break
            slug = slugify(Path(urlparse(url).path).stem or lbl)
            seen_slugs.add(slug.lower())
            item_id = f"gd_live::{url.lower()}"
            md_dest = live_dir / f"{slug}.md"

            if manifest.is_fresh(item_id) and md_dest.exists() and md_dest.stat().st_size > 0:
                downloaded += 1
                telemetry.update_section(section, downloaded_count=downloaded)
                continue

            telemetry.update_section(section, current_item=f"[live] {slug}")
            telemetry.flush()

            st, resp, reason = fetch_with_backoff(url, session, limiter, timeout=25)
            if st == "blocked":
                blocked_hosts.add("www.gamedeveloper.com")
                errors += 1
                telemetry.log("WARN", section, f"BLOCKED {slug}: {reason}; stopping live GD fetches")
                break
            if st != "ok" or resp is None:
                errors += 1
                telemetry.log("ERR", section, f"{slug}: {reason}")
                continue

            title = _extract_html_title(resp.text, lbl)
            md_text = html_to_clean_md(resp.text, title=title, source_url=url)
            if _body_char_count(md_text) >= 400:
                atomic_write_text(md_dest, _ensure_required_header(md_text, title, url))
                manifest.record(item_id, {"status": "ok", "source": url, "file": str(md_dest)})
                downloaded += 1
                telemetry.log("OK", section, f"Saved {md_dest.name}")
            else:
                skipped += 1
                telemetry.log("SKIP", section, f"{slug}: insufficient article text")

            telemetry.update_section(
                section,
                downloaded_count=downloaded,
                skipped_count=skipped,
                error_count=errors,
            )
            telemetry.flush()

    # 2. Wayback classic Gamasutra / GameDeveloper postmortems
    for wb_url, canonical_url, lbl in wb_items:
        if limit > 0 and downloaded >= limit:
            break
        m_id = re.search(r"/view/feature/(\d+)/", canonical_url.lower())
        raw_slug = Path(urlparse(canonical_url).path).stem or lbl
        slug = slugify(f"{m_id.group(1)}_{raw_slug}" if m_id else raw_slug)
        if raw_slug.lower() in seen_slugs:
            continue
        seen_slugs.add(raw_slug.lower())

        item_id = f"wb_postmortem::{canonical_url.lower()}"
        md_dest = wb_dir / f"{slug}.md"

        if manifest.is_fresh(item_id) and md_dest.exists() and md_dest.stat().st_size > 0:
            downloaded += 1
            telemetry.update_section(section, downloaded_count=downloaded)
            continue

        telemetry.update_section(section, current_item=f"[wayback] {slug}")
        telemetry.flush()

        st, resp, reason = fetch_with_backoff(wb_url, session, limiter, timeout=30)
        if st == "blocked":
            blocked_hosts.add(urlparse(wb_url).netloc.lower())
            errors += 1
            telemetry.log("WARN", section, f"BLOCKED {slug}: {reason}")
        elif st != "ok" or resp is None:
            errors += 1
            telemetry.log("ERR", section, f"{slug}: {reason}")
        else:
            title = _extract_html_title(resp.text, lbl)
            md_text = html_to_clean_md(resp.text, title=title, source_url=canonical_url)
            if _body_char_count(md_text) >= 400:
                atomic_write_text(md_dest, _ensure_required_header(md_text, title, canonical_url))
                manifest.record(item_id, {"status": "ok", "source": canonical_url, "wayback": wb_url, "file": str(md_dest)})
                downloaded += 1
                telemetry.log("OK", section, f"Saved {md_dest.name}")
            else:
                skipped += 1
                telemetry.log("SKIP", section, f"{slug}: insufficient postmortem text")

        telemetry.update_section(
            section,
            downloaded_count=downloaded,
            skipped_count=skipped,
            error_count=errors,
        )
        telemetry.flush()

    # 3. Archive.org Gamasutra / postmortem texts
    for doc in ia_docs:
        if limit > 0 and downloaded >= limit:
            break
        ident = str(doc.get("identifier") or "").strip()
        if not ident:
            continue
        telemetry.update_section(section, current_item=f"[archive.org] {ident}")
        telemetry.flush()

        outcome, md_path, detail = _harvest_archive_item(
            doc, ia_dir, "gd_archive", manifest, session, limiter, max_mb=100
        )
        if outcome in ("ok", "cached"):
            downloaded += 1
            if outcome == "ok" and md_path is not None:
                telemetry.log("OK", section, f"Saved {md_path.name}")
        elif outcome == "blocked":
            errors += 1
            blocked_hosts.add("archive.org")
            telemetry.log("WARN", section, f"BLOCKED archive.org/{ident}: {detail}")
        elif outcome == "skipped":
            skipped += 1
            telemetry.log("SKIP", section, f"{ident}: {detail}")
        else:
            errors += 1
            telemetry.log("ERR", section, f"{ident}: {detail}")

        telemetry.update_section(
            section,
            downloaded_count=downloaded,
            skipped_count=skipped,
            error_count=errors,
        )
        telemetry.flush()

    telemetry.update_section(
        section,
        discovered_total=discovered,
        downloaded_count=downloaded,
        skipped_count=skipped,
        error_count=errors,
        status="done",
        current_item="",
    )
    telemetry.flush()
    return {
        "discovered": discovered,
        "downloaded": downloaded,
        "skipped": skipped,
        "errors": errors,
        "blocked_hosts": sorted(blocked_hosts),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Harvest GameDeveloper/Gamasutra written postmortems and historical studio GDD bibles."
    )
    parser.add_argument("--source", choices=["all", "gamedeveloper", "gdd_bibles"], default="all")
    parser.add_argument("--limit", type=int, default=100, help="Max items per section (default 100)")
    args = parser.parse_args()

    manifest = ManifestStore(namespace="postmortems_gdds")
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(0.8)

    results: Dict[str, Dict[str, Any]] = {}
    if args.source in ("all", "gdd_bibles"):
        results["gdd_bibles"] = harvest_gdd_bibles(args.limit, manifest, telemetry, session, limiter)
    if args.source in ("all", "gamedeveloper"):
        results["gamedeveloper"] = harvest_postmortems(args.limit, manifest, telemetry, session, limiter)

    print("\n=== Harvest Summary ===")
    for sec, stats in results.items():
        print(
            f"[{sec}] discovered={stats['discovered']} downloaded={stats['downloaded']} "
            f"skipped={stats['skipped']} errors={stats['errors']} blocked_hosts={stats['blocked_hosts']}"
        )


if __name__ == "__main__":
    main()
