"""Tier 1 Yoink harvester for Archive.org Game Developer Magazine, CGW, GDC Proceedings, and SIGGRAPH Notes."""

from __future__ import annotations

import argparse
from typing import Any, Dict, List, Set, Tuple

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

COLLECTIONS: Dict[str, Dict[str, Any]] = {
    "cgw_design": {
        "query": "(collection:computergamingworld OR collection:computer-gaming-world) AND mediatype:texts",
        "subdir": "computer_gaming_world",
        "cap": 80,
    },
    "gdmag_collection": {
        "query": "(collection:game_developer_magazine OR collection:gamedevelopermagazine) AND mediatype:texts",
        "subdir": "gd_magazine",
    },
    "cgdc_cdroms": {
        "query": '("Computer Game Developers Conference" OR "GDC") AND ("proceedings" OR "papers") AND mediatype:texts AND NOT collection:inlibrary',
        "subdir": "gdc_proceedings",
    },
    "gdmag": {
        "query": 'title:("Game Developer") AND mediatype:texts AND NOT collection:inlibrary',
        "subdir": "gd_magazine",
    },
    "gdc_proceedings": {
        "query": '("Game Developers Conference" OR "Computer Game Developers Conference") AND mediatype:texts AND NOT collection:inlibrary',
        "subdir": "gdc_proceedings",
    },
    "siggraph_notes": {
        "query": 'title:("SIGGRAPH") AND ("course notes" OR "proceedings") AND mediatype:texts AND NOT collection:inlibrary',
        "subdir": "siggraph_course_notes",
    },
}

_GDMAG_SPAM_WORDS = ("bangalore", "hire", "company", "services", "resume", "salary", "course in")
_CGDC_REQUIRED_HINTS = ("game", "cgdc", "game developers conference", "macklin", "computer game")
_CGDC_REJECT_HINTS = ("andhra", "eric_ed", "grid and distributed", "gas hydrate", "psychometrics", "higher education")


def _is_valid_gdmag(doc: Dict) -> bool:
    title = str(doc.get("title") or "").lower()
    ident = str(doc.get("identifier") or "").lower()
    if "game developer" not in title and not ident.startswith("gdm_"):
        return False
    if any(w in title for w in _GDMAG_SPAM_WORDS):
        return False
    return True


def _is_valid_cgdc(doc: Dict) -> bool:
    title = str(doc.get("title") or "").lower()
    ident = str(doc.get("identifier") or "").lower()
    combined = f"{ident} {title}"
    if any(bad in combined for bad in _CGDC_REJECT_HINTS):
        return False
    return any(good in combined for good in _CGDC_REQUIRED_HINTS)


def search_archive_org(
    query: str,
    rows: int,
    session,
    limiter: RateLimiter,
    max_pages: int = 3,
) -> Tuple[int, List[Dict], bool]:
    """Paginate Archive.org advancedsearch.php across page=1..max_pages.

    Returns (num_found, docs, was_blocked).
    """
    url = "https://archive.org/advancedsearch.php"
    per_page = max(1, min(rows, 100))
    all_docs: List[Dict] = []
    num_found = 0
    seen_idents: Set[str] = set()

    for page in range(1, max_pages + 1):
        params = {
            "q": query,
            "fl[]": ["identifier", "title", "year", "creator", "mediatype"],
            "rows": per_page,
            "page": page,
            "output": "json",
        }
        limiter.wait()
        resp = session.get(url, params=params, timeout=30)
        if resp.status_code in (401, 403, 429):
            return num_found, all_docs, True
        resp.raise_for_status()
        payload = resp.json().get("response", {})
        num_found = int(payload.get("numFound", num_found))
        page_docs = payload.get("docs", [])
        if not page_docs:
            break
        for d in page_docs:
            ident = str(d.get("identifier") or "").strip().lower()
            if ident and ident not in seen_idents:
                seen_idents.add(ident)
                all_docs.append(d)
        if len(all_docs) >= num_found or len(all_docs) >= per_page * max_pages:
            break

    return num_found, all_docs, False


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Harvest Archive.org Game Developer Magazine, CGW, GDC Proceedings, and SIGGRAPH Notes."
    )
    parser.add_argument(
        "--collection",
        choices=["all", *COLLECTIONS.keys()],
        default="all",
    )
    parser.add_argument("--limit", type=int, default=0, help="Max total new items to harvest (0 = unlimited up to 300/col)")
    parser.add_argument("--include-pdfs", action="store_true")
    parser.add_argument("--prescan", action="store_true")
    args = parser.parse_args()

    manifest = ManifestStore(namespace="archiveorg_deep")
    telemetry = TelemetryStore()
    session = make_session()
    limiter = RateLimiter(0.9)

    selected = {k: v for k, v in COLLECTIONS.items() if args.collection in ("all", k)}
    all_batches: List[Tuple[str, Dict[str, Any], List[Dict]]] = []
    seen_global_idents: Set[str] = set()
    discovered_total = 0
    blocked_hosts: List[str] = []

    for name, cfg in selected.items():
        cap = int(cfg.get("cap", 0) or 0)
        rows_per_page = 100 if cap == 0 else min(100, cap)
        max_pages = 1 if (cap > 0 and cap <= 100) else 3
        try:
            _, docs, was_blocked = search_archive_org(
                cfg["query"], rows=rows_per_page, session=session, limiter=limiter, max_pages=max_pages
            )
            if was_blocked:
                if "archive.org" not in blocked_hosts:
                    blocked_hosts.append("archive.org")
                telemetry.log("WARN", "archive_org", f"BLOCKED searching {name}")
                break
            if name == "gdmag":
                docs = [d for d in docs if _is_valid_gdmag(d)]
            elif name == "gdmag_collection":
                docs = [
                    d
                    for d in docs
                    if not any(w in str(d.get("title") or "").lower() for w in _GDMAG_SPAM_WORDS)
                ]
            elif name == "cgdc_cdroms":
                docs = [d for d in docs if _is_valid_cgdc(d)]

            deduped: List[Dict] = []
            for d in docs:
                ident_low = str(d.get("identifier") or "").strip().lower()
                if not ident_low or ident_low in seen_global_idents:
                    continue
                seen_global_idents.add(ident_low)
                deduped.append(d)
                if cap > 0 and len(deduped) >= cap:
                    break

            discovered_total += len(deduped)
            all_batches.append((name, cfg, deduped))
            telemetry.log("INFO", "archive_org", f"[{name}] discovered {len(deduped)} unique items")
        except Exception as exc:
            telemetry.log("ERR", "archive_org", f"Search {name} failed: {exc}")

    telemetry.update_section(
        "archive_org",
        discovered_total=discovered_total,
        est_total_bytes=discovered_total * 500_000,
        status="prescanned" if args.prescan else "running",
    )
    telemetry.log("INFO", "archive_org", f"Discovered {discovered_total} total Archive.org items across {len(all_batches)} queries")
    telemetry.flush()
    if args.prescan:
        print(f"PRESCAN discovered={discovered_total} blocked_hosts={','.join(blocked_hosts) or 'none'}")
        return

    downloaded = 0
    skips = 0
    errs = 0
    stop_all = False

    for name, cfg, docs in all_batches:
        if stop_all or (args.limit > 0 and downloaded >= args.limit):
            break
        out_dir = BUCKETS["archiveorg"] / cfg["subdir"]
        out_dir.mkdir(parents=True, exist_ok=True)
        col_cap = int(cfg.get("cap", 0) or 0)
        per_col = 0

        for doc in docs:
            if args.limit > 0 and downloaded >= args.limit:
                break
            if col_cap > 0 and per_col >= col_cap:
                break
            ident = str(doc.get("identifier") or "").strip()
            if not ident:
                continue
            title = str(doc.get("title") or ident).strip()
            item_id = f"archiveorg::{ident.lower()}"
            md_dest = out_dir / f"{slugify(ident)}.md"

            if md_dest.exists() and md_dest.stat().st_size >= 300:
                if not manifest.is_fresh(item_id):
                    manifest.record(item_id, {"status": "ok", "collection": name, "identifier": ident, "file": str(md_dest)})
                skips += 1
                per_col += 1
                continue

            telemetry.update_section("archive_org", current_item=f"[{name}] {ident}")
            telemetry.flush()

            st, resp, reason = fetch_with_backoff(f"https://archive.org/metadata/{ident}", session, limiter)
            if st == "blocked":
                if "archive.org" not in blocked_hosts:
                    blocked_hosts.append("archive.org")
                telemetry.log("WARN", "archive_org", f"BLOCKED on metadata/{ident}: {reason}")
                stop_all = True
                break
            if st != "ok" or resp is None:
                errs += 1
                continue

            files = resp.json().get("files", [])
            txt_candidates = [f for f in files if str(f.get("name", "")).lower().endswith("_djvu.txt")]
            if not txt_candidates:
                txt_candidates = [f for f in files if str(f.get("name", "")).lower().endswith(".txt")]
            pdf_candidates = [f for f in files if str(f.get("name", "")).lower().endswith(".pdf")]

            saved_text = False
            source_url = f"https://archive.org/details/{ident}"
            if txt_candidates:
                fname = txt_candidates[0]["name"]
                dl_url = f"https://archive.org/download/{ident}/{fname}"
                tmp_txt = out_dir / f"{slugify(ident)}.raw.txt"
                d_st, d_msg = atomic_download(dl_url, tmp_txt, session, limiter, max_mb=100)
                if d_st == "ok":
                    raw_txt = tmp_txt.read_text(encoding="utf-8", errors="replace")
                    tmp_txt.unlink(missing_ok=True)
                    header = (
                        f"# {title}\nSource: {source_url}\n\n"
                        f"Archive Identifier: {ident}\nCollection: {name}\n"
                        f"Year: {doc.get('year', 'unknown')}\n"
                        f"Creator: {doc.get('creator', 'unknown')}\n\n"
                    )
                    atomic_write_text(md_dest, header + raw_txt)
                    saved_text = True
                elif d_st == "blocked":
                    skips += 1
                    telemetry.log("WARN", "archive_org", f"BLOCKED {ident} ({fname}): {d_msg}")
                else:
                    errs += 1

            if (args.include_pdfs or not saved_text) and pdf_candidates:
                pfname = pdf_candidates[0]["name"]
                p_url = f"https://archive.org/download/{ident}/{pfname}"
                pdf_dest = out_dir / f"{slugify(ident)}.pdf"
                p_st, p_msg = atomic_download(p_url, pdf_dest, session, limiter, max_mb=150)
                if p_st == "ok" and not saved_text:
                    try:
                        atomic_write_text(md_dest, extract_pdf_to_md(pdf_dest, title=title, source_url=source_url))
                        saved_text = True
                    except Exception:
                        errs += 1
                elif p_st == "blocked" and not saved_text:
                    skips += 1
                    telemetry.log("WARN", "archive_org", f"BLOCKED PDF {ident}: {p_msg}")

            if saved_text:
                manifest.record(item_id, {"status": "ok", "collection": name, "identifier": ident, "file": str(md_dest)})
                downloaded += 1
                per_col += 1
                telemetry.log("OK", "archive_org", f"Saved {md_dest.name}")
                telemetry.update_section(
                    "archive_org",
                    downloaded_count=downloaded,
                    skipped_count=skips,
                    error_count=errs,
                )
                telemetry.flush()
            elif not txt_candidates and not pdf_candidates:
                skips += 1

    telemetry.update_section(
        "archive_org",
        discovered_total=discovered_total,
        downloaded_count=downloaded,
        skipped_count=skips,
        error_count=errs,
        status="done",
        current_item="",
    )
    telemetry.flush()
    print(
        f"SUMMARY discovered={discovered_total} downloaded={downloaded} "
        f"skipped={skips} errors={errs} blocked_hosts={','.join(blocked_hosts) or 'none'}"
    )


if __name__ == "__main__":
    main()
