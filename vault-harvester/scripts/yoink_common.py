"""Shared utilities, rate-limiting, atomic writes, manifest checkpointing, and text extractors for Romaro Yoink harvesters."""

from __future__ import annotations

import datetime as _dt
import html as _html
import json
import os
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterator, Optional, Tuple

import requests

DB_ROOT = Path(os.environ.get("ROMARO_VAULT_DIR") or Path(__file__).resolve().parent.parent).resolve()
INDEX_DIR = DB_ROOT / "index"
MANIFEST_PATH = INDEX_DIR / "yoink_manifest.json"
FTS_DB_PATH = INDEX_DIR / "romaro_fts.db"

BUCKETS = {
    "canon": DB_ROOT / "00_Romaro_Core_Canon",
    "youtube": DB_ROOT / "01_GDC_YouTube_Transcripts",
    "siggraph": DB_ROOT / "02_SIGGRAPH_RealTimeRendering_SelfShadow",
    "studios": DB_ROOT / "03_Studio_Publications_Valve_Bungie",
    "gdcvault": DB_ROOT / "04_GDC_Vault_Free_Slides",
    "archiveorg": DB_ROOT / "05_ArchiveOrg_GDMag_Proceedings_SIGGRAPH",
    "gameaipro": DB_ROOT / "06_Game_AI_Pro_PDFs",
    "youtube_extra": DB_ROOT / "07_Dev_YouTube_Channels",
    "dev_blogs": DB_ROOT / "08_Netcode_Balance_Studio_Blogs",
    "papers_swarms": DB_ROOT / "09_Swarm_Physics_Animation_Papers",
    "gamedeveloper": DB_ROOT / "10_GameDeveloper_Postmortems",
    "gdd_bibles": DB_ROOT / "11_Historical_GDD_Bibles",
}


@contextmanager
def file_lock(lock_path: Path, timeout: float = 15.0, stale_sec: float = 30.0) -> Iterator[None]:
    """Cross-process exclusive file lock using O_CREAT | O_EXCL with stale lock cleanup."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + timeout
    fd: Optional[int] = None
    while True:
        try:
            fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_RDWR)
            os.write(fd, str(os.getpid()).encode("ascii", errors="ignore"))
            break
        except FileExistsError:
            try:
                if time.time() - lock_path.stat().st_mtime > stale_sec:
                    lock_path.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            if time.monotonic() >= deadline:
                raise TimeoutError(f"Timed out waiting for lock: {lock_path}")
            time.sleep(0.05)
    try:
        yield
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
        try:
            lock_path.unlink(missing_ok=True)
        except OSError:
            pass

USER_AGENT = "RomaroResearchArchiver/1.0 (Educational Game Design Local Index)"

_BOT_MARKERS = (
    "cf-turnstile",
    "g-recaptcha",
    "hcaptcha",
    "just a moment...",
    "verify you are human",
    "enable javascript and cookies to continue",
)


def utc_now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).isoformat()


def slugify(text: str, max_len: int = 80) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9._-]+", "_", text.strip())
    cleaned = cleaned.strip("._-") or "item"
    return cleaned[:max_len]


def make_session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "en-US,en;q=0.9"})
    return s


class RateLimiter:
    """Polite per-process request pacer."""

    def __init__(self, min_interval_sec: float = 1.0) -> None:
        self.min_interval = max(0.25, float(min_interval_sec))
        self._last_ts = 0.0

    def wait(self) -> None:
        now = time.monotonic()
        elapsed = now - self._last_ts
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        self._last_ts = time.monotonic()


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8", errors="replace")
    for attempt in range(10):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(0.05 * (attempt + 1))


def atomic_write_json(path: Path, data: Any) -> None:
    atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False))


def looks_like_antibot(text_sample: str) -> bool:
    low = text_sample.lower()
    return any(m in low for m in _BOT_MARKERS)


def fetch_with_backoff(
    url: str,
    session: requests.Session,
    limiter: RateLimiter,
    timeout: int = 30,
    max_retries: int = 3,
    stream: bool = False,
) -> Tuple[str, Optional[requests.Response], str]:
    """Fetch URL with 429/5xx backoff and anti-bot compliance detection.

    Returns (status, response, reason) where status in {'ok', 'blocked', 'error'}.
    """
    for attempt in range(max_retries):
        limiter.wait()
        try:
            resp = session.get(url, timeout=timeout, stream=stream, allow_redirects=True)
        except requests.RequestException as exc:
            if attempt == max_retries - 1:
                return "error", None, f"request error: {exc}"
            time.sleep(2 ** attempt)
            continue

        if resp.status_code in (429, 500, 502, 503, 504):
            if attempt == max_retries - 1:
                return "blocked" if resp.status_code == 429 else "error", None, f"HTTP {resp.status_code}"
            retry_after = resp.headers.get("Retry-After")
            delay = float(retry_after) if (retry_after and retry_after.isdigit()) else (2 ** (attempt + 1))
            time.sleep(min(delay, 20.0))
            continue

        if resp.status_code in (401, 403):
            return "blocked", None, f"HTTP {resp.status_code} access denied"

        if resp.status_code >= 400:
            return "error", None, f"HTTP {resp.status_code}"

        if not stream:
            ctype = resp.headers.get("Content-Type", "").lower()
            if "text/html" in ctype and looks_like_antibot(resp.text[:4096]):
                return "blocked", None, "anti-bot / verification gate detected"

        return "ok", resp, ""

    return "error", None, "max retries exceeded"


def atomic_download(
    url: str,
    dest_path: Path,
    session: requests.Session,
    limiter: RateLimiter,
    max_mb: int = 150,
    timeout: int = 60,
) -> Tuple[str, str]:
    """Stream-download file atomically via .tmp -> os.replace, enforcing max_mb and zero-byte guard."""
    status, resp, reason = fetch_with_backoff(url, session, limiter, timeout=timeout, stream=True)
    if status != "ok" or resp is None:
        return status, reason

    clen = resp.headers.get("Content-Length")
    if clen and clen.isdigit():
        size_mb = int(clen) / (1024 * 1024)
        if size_mb > max_mb:
            resp.close()
            return "skipped", f"exceeds max_mb ({size_mb:.1f} MB > {max_mb} MB)"

    dest_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest_path.with_name(dest_path.name + ".tmp")
    total_bytes = 0
    max_bytes = max_mb * 1024 * 1024
    try:
        with open(tmp, "wb") as fh:
            for chunk in resp.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                total_bytes += len(chunk)
                if total_bytes > max_bytes:
                    fh.close()
                    tmp.unlink(missing_ok=True)
                    return "skipped", f"stream exceeded {max_mb} MB"
                fh.write(chunk)
    except Exception as exc:
        tmp.unlink(missing_ok=True)
        return "error", f"download failed: {exc}"
    finally:
        resp.close()

    if total_bytes == 0:
        tmp.unlink(missing_ok=True)
        return "error", "zero-byte response"

    os.replace(tmp, dest_path)
    return "ok", f"{total_bytes} bytes"


class ManifestStore:
    """Resumable JSON checkpoint store with 30-day TTL freshness checks."""

    def __init__(self, path: Optional[Path] = None, namespace: str = "") -> None:
        if namespace.strip():
            self.path = INDEX_DIR / f"yoink_manifest_{slugify(namespace.strip().lower(), 40)}.json"
        else:
            self.path = path or MANIFEST_PATH
        self._use_default_lock = (self.path == MANIFEST_PATH)
        self.data: Dict[str, Any] = {"items": {}}
        if self.path.exists():
            try:
                loaded = json.loads(self.path.read_text(encoding="utf-8", errors="replace"))
                if isinstance(loaded, dict) and isinstance(loaded.get("items"), dict):
                    self.data = loaded
            except Exception:
                pass

    def is_fresh(self, item_id: str, ttl_days: int = 30) -> bool:
        entry = self.data["items"].get(item_id)
        if not entry or entry.get("status") != "ok":
            return False
        ts_str = entry.get("fetched_at")
        if not ts_str:
            return False
        try:
            ts = _dt.datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
        except ValueError:
            return False
        age = _dt.datetime.now(_dt.timezone.utc) - ts
        return age.total_seconds() < ttl_days * 86400

    def record(self, item_id: str, meta: Dict[str, Any]) -> None:
        entry = dict(meta)
        entry["fetched_at"] = utc_now_iso()
        if self._use_default_lock:
            with file_lock(INDEX_DIR / "yoink_manifest.lock"):
                if self.path.exists():
                    try:
                        latest = json.loads(self.path.read_text(encoding="utf-8", errors="replace"))
                        if isinstance(latest, dict) and isinstance(latest.get("items"), dict):
                            self.data["items"] = {**latest["items"], **self.data["items"]}
                    except Exception:
                        pass
                self.data["items"][item_id] = entry
                atomic_write_json(self.path, self.data)
        else:
            self.data["items"][item_id] = entry
            atomic_write_json(self.path, self.data)


def html_to_clean_md(html_text: str, title: str, source_url: str) -> str:
    """Extract clean Markdown from an HTML article, stripping navigation/boilerplate."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_text, "html.parser")
    for tag in soup.select("script, style, nav, footer, header, aside, noscript, iframe"):
        tag.decompose()

    container = None
    for sel in ("article", "main", '[role="main"]', ".post-content", ".entry-content", "body"):
        container = soup.select_one(sel)
        if container is not None:
            break
    if container is None:
        container = soup

    lines = [f"# {title.strip() or 'Untitled'}", f"Source: {source_url}", ""]
    seen_lines: set[str] = set()
    for el in container.find_all(["h1", "h2", "h3", "h4", "p", "li", "pre", "blockquote"]):
        tag_name = el.name.lower()
        txt = el.get_text("\n" if tag_name == "pre" else " ", strip=True)
        if not txt:
            continue
        if tag_name in ("h1", "h2", "h3", "h4"):
            lvl = int(tag_name[1])
            out = f"{'#' * min(4, max(2, lvl))} {txt}"
        elif tag_name == "li":
            out = f"- {txt}"
        elif tag_name == "pre":
            out = f"```\n{txt}\n```"
        elif tag_name == "blockquote":
            out = f"> {txt}"
        else:
            out = txt
        key = out.lower()
        if key not in seen_lines:
            seen_lines.add(key)
            lines.append(out)
            lines.append("")
    return "\n".join(lines)


def extract_pdf_to_md(pdf_path: Path, title: Optional[str] = None, source_url: str = "") -> str:
    """Extract text page-by-page from a PDF using pypdf."""
    from pypdf import PdfReader

    lines = [f"# {title or pdf_path.stem}"]
    if source_url:
        lines.append(f"Source: {source_url}")
    lines.append("")

    reader = PdfReader(str(pdf_path), strict=False)
    if getattr(reader, "is_encrypted", False):
        try:
            reader.decrypt("")
        except Exception:
            lines.append("[Encrypted PDF: text extraction skipped]")
            return "\n".join(lines)

    for idx, page in enumerate(reader.pages, start=1):
        try:
            txt = (page.extract_text() or "").strip()
        except Exception:
            txt = ""
        if txt:
            lines.append(f"--- [Page {idx}] ---")
            lines.append(txt)
            lines.append("")
    return "\n".join(lines)


def _xml_text_nodes(xml_bytes: bytes) -> str:
    root = ET.fromstring(xml_bytes)
    parts = []
    for elem in root.iter():
        tag_low = elem.tag.lower()
        if tag_low.endswith("}t") or tag_low == "t":
            if elem.text and elem.text.strip():
                parts.append(elem.text.strip())
    return " ".join(parts)


def _natural_slide_key(name: str) -> Tuple[int, str]:
    m = re.search(r"(\d+)", name)
    return (int(m.group(1)) if m else 0, name.lower())


def extract_pptx_to_md(pptx_path: Path, title: Optional[str] = None, source_url: str = "") -> str:
    """Zero-dependency PPTX extractor reading slides AND speaker notes via stdlib zipfile + XML."""
    lines = [f"# {title or pptx_path.stem}"]
    if source_url:
        lines.append(f"Source: {source_url}")
    lines.append("")

    with zipfile.ZipFile(pptx_path, "r") as zf:
        names = zf.namelist()
        slides = sorted(
            [n for n in names if re.match(r"^ppt/slides/slide\d+\.xml$", n, re.IGNORECASE)],
            key=_natural_slide_key,
        )
        notes = {
            _natural_slide_key(n)[0]: n
            for n in names
            if re.match(r"^ppt/notesSlides/notesSlide\d+\.xml$", n, re.IGNORECASE)
        }
        for s_name in slides:
            s_num = _natural_slide_key(s_name)[0]
            slide_txt = _xml_text_nodes(zf.read(s_name))
            note_txt = ""
            if s_num in notes:
                note_txt = _xml_text_nodes(zf.read(notes[s_num]))
            if slide_txt or note_txt:
                lines.append(f"--- [Slide {s_num}] ---")
                if slide_txt:
                    lines.append(slide_txt)
                if note_txt:
                    lines.append(f"[Speaker Notes]: {note_txt}")
                lines.append("")
    return "\n".join(lines)


def clean_vtt_to_md(vtt_text: str, title: str, url: str = "", extra_meta: Optional[Dict[str, Any]] = None) -> str:
    """Convert raw YouTube .vtt captions into clean, deduplicated Markdown with [HH:MM:SS] timestamps."""
    header = [f"# {title}"]
    if url:
        header.append(f"Source: {url}")
    if extra_meta:
        for k, v in extra_meta.items():
            if v:
                header.append(f"{k}: {v}")
    header.append("")

    ts_re = re.compile(r"^(?:(\d{1,2}):)?(\d{2}):(\d{2})\.\d+\s*-->")
    seen_recent: list[str] = []
    entries: list[Tuple[str, int, str]] = []
    current_ts = "00:00:00"
    current_sec = 0

    for raw in vtt_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        low = line.lower()
        if low.startswith("webvtt") or low.startswith("kind:") or low.startswith("language:"):
            continue
        m_ts = ts_re.match(line)
        if m_ts:
            hh = int(m_ts.group(1) or 0)
            mm = int(m_ts.group(2))
            ss = int(m_ts.group(3))
            current_sec = hh * 3600 + mm * 60 + ss
            current_ts = f"{hh:02d}:{mm:02d}:{ss:02d}"
            continue
        if "-->" in line or re.match(r"^\d+$", line):
            continue
        line = re.sub(r"<[^>]+>", "", line)
        line = _html.unescape(line).strip()
        if not line:
            continue
        line_low = line.lower()
        if line_low in seen_recent:
            continue
        seen_recent.append(line_low)
        if len(seen_recent) > 6:
            seen_recent.pop(0)
        entries.append((current_ts, current_sec, line))

    body: list[str] = []
    block_ts = ""
    block_start_sec = 0
    block_lines: list[str] = []

    for ts_str, sec, txt in entries:
        if not block_lines:
            block_ts = ts_str
            block_start_sec = sec
        block_lines.append(txt)
        if len(block_lines) >= 6 or (sec - block_start_sec) >= 25:
            body.append(f"[{block_ts}] " + " ".join(block_lines))
            block_lines = []

    if block_lines:
        body.append(f"[{block_ts}] " + " ".join(block_lines))

    return "\n".join(header) + "\n\n".join(body) + "\n"


_WHISPER_MODEL_CACHE: Dict[str, Any] = {}
_WHISPER_CAPABILITY_ORDER = (
    "large-v3",
    "large-v3-turbo",
    "large-v2",
    "medium.en",
    "medium",
    "small.en",
    "small",
    "base.en",
    "base",
    "tiny.en",
    "tiny",
)


def detect_best_local_whisper_model(fallback: str = "large-v3-turbo") -> str:
    """Scan local HuggingFace/Whisper caches case-insensitively and return the highest-capability model."""
    home = Path.home()
    hf_hub = home / ".cache" / "huggingface" / "hub"
    wh_dir = home / ".cache" / "whisper"

    cached_names: list[tuple[str, str]] = []
    if hf_hub.exists():
        for p in hf_hub.iterdir():
            if p.is_dir() and p.name.lower().startswith("models--"):
                repo_id = p.name[len("models--") :].replace("--", "/")
                cached_names.append((p.name.lower(), repo_id))
    if wh_dir.exists():
        for p in wh_dir.iterdir():
            if p.is_file():
                cached_names.append((p.stem.lower(), p.stem))

    for tier in _WHISPER_CAPABILITY_ORDER:
        for low_name, raw_id in cached_names:
            if "whisper" not in low_name:
                continue
            if tier == "large-v3" and "large-v3-turbo" in low_name:
                continue
            if tier in low_name:
                if "mobiuslabsgmbh/faster-whisper-large-v3-turbo" in raw_id.lower():
                    return "mobiuslabsgmbh/faster-whisper-large-v3-turbo"
                if "systran/faster-whisper-" in raw_id.lower():
                    return raw_id.split("faster-whisper-", 1)[-1]
                return raw_id
    return fallback


def _register_torch_cuda_dlls() -> None:
    """Expose PyTorch's bundled CUDA DLLs (e.g. cublas64_12.dll) to CTranslate2 on Windows."""
    try:
        import torch

        torch_lib = Path(torch.__file__).resolve().parent / "lib"
        if torch_lib.exists():
            if hasattr(os, "add_dll_directory"):
                os.add_dll_directory(str(torch_lib))
            cur_path = os.environ.get("PATH", "")
            if str(torch_lib).lower() not in cur_path.lower():
                os.environ["PATH"] = str(torch_lib) + os.pathsep + cur_path
    except Exception:
        pass


def _get_whisper_model(model_size: Optional[str] = None) -> Any:
    """Lazy-load faster-whisper (+ BatchedInferencePipeline) on CUDA float16, falling back to CPU int8."""
    resolved = (model_size or "").strip() or detect_best_local_whisper_model()
    if resolved in _WHISPER_MODEL_CACHE:
        return _WHISPER_MODEL_CACHE[resolved]
    _register_torch_cuda_dlls()
    from faster_whisper import BatchedInferencePipeline, WhisperModel

    local_only = "/" in resolved
    try:
        model = WhisperModel(resolved, device="cuda", compute_type="float16", local_files_only=local_only)
        batched = BatchedInferencePipeline(model=model)
        _WHISPER_MODEL_CACHE[resolved] = (model, batched, "cuda")
        return _WHISPER_MODEL_CACHE[resolved]
    except Exception:
        model = WhisperModel(resolved, device="cpu", compute_type="int8", local_files_only=local_only)
        batched = BatchedInferencePipeline(model=model)
        _WHISPER_MODEL_CACHE[resolved] = (model, batched, "cpu")
        return _WHISPER_MODEL_CACHE[resolved]


def transcribe_youtube_audio_whisper(
    video_url: str,
    title: str,
    tmpdir: Path,
    extra_meta: Optional[Dict[str, Any]] = None,
    model_size: Optional[str] = None,
) -> str:
    """Download YouTube speech audio into tmpdir, batch-transcribe on GPU with faster-whisper, and format [HH:MM:SS] blocks."""
    import yt_dlp

    resolved_model = (model_size or "").strip() or detect_best_local_whisper_model()
    audio_opts: Dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "format": "bestaudio[abr<=70]/worstaudio[abr>=32]/worstaudio/bestaudio/best",
        "outtmpl": str(Path(tmpdir) / "%(id)s_audio.%(ext)s"),
        "noplaylist": True,
    }
    with yt_dlp.YoutubeDL(audio_opts) as ydl:
        ydl.download([video_url])

    audio_files = [
        p
        for p in Path(tmpdir).iterdir()
        if p.is_file()
        and not p.name.lower().endswith((".vtt", ".part", ".ytdl", ".md"))
        and "_audio." in p.name.lower()
    ]
    if not audio_files:
        return ""

    audio_path = sorted(audio_files, key=lambda p: p.stat().st_size, reverse=True)[0]

    import subprocess
    import numpy as np

    ff_cmd = [
        "ffmpeg",
        "-nostdin",
        "-threads",
        "0",
        "-i",
        str(audio_path),
        "-f",
        "f32le",
        "-ac",
        "1",
        "-acodec",
        "pcm_f32le",
        "-ar",
        "16000",
        "-",
    ]
    ff_res = subprocess.run(ff_cmd, capture_output=True, check=True)
    audio_np = np.frombuffer(ff_res.stdout, dtype=np.float32)
    if audio_np.size == 0:
        return ""

    model, batched, dev = _get_whisper_model(resolved_model)
    bsize = 16 if dev == "cuda" else 4
    try:
        segments, _ = batched.transcribe(
            audio_np,
            language="en",
            beam_size=1,
            batch_size=bsize,
            vad_filter=True,
            without_timestamps=False,
        )
        seg_list = list(segments)
    except Exception:
        try:
            segments, _ = model.transcribe(audio_np, language="en", beam_size=1, vad_filter=True)
            seg_list = list(segments)
        except Exception:
            if dev == "cuda":
                from faster_whisper import BatchedInferencePipeline, WhisperModel

                model = WhisperModel(resolved_model, device="cpu", compute_type="int8", local_files_only="/" in resolved_model)
                batched = BatchedInferencePipeline(model=model)
                _WHISPER_MODEL_CACHE[resolved_model] = (model, batched, "cpu")
                segments, _ = model.transcribe(audio_np, language="en", beam_size=1, vad_filter=True)
                seg_list = list(segments)
            else:
                raise

    body: list[str] = []
    block_ts = ""
    block_start_sec = 0
    block_lines: list[str] = []
    for seg in seg_list:
        txt = " ".join((seg.text or "").split())
        if not txt:
            continue
        sec = max(0, int(seg.start or 0))
        hh, rem = divmod(sec, 3600)
        mm, ss = divmod(rem, 60)
        ts_str = f"{hh:02d}:{mm:02d}:{ss:02d}"
        if not block_lines:
            block_ts = ts_str
            block_start_sec = sec
        block_lines.append(txt)
        if len(block_lines) >= 6 or (sec - block_start_sec) >= 25:
            body.append(f"[{block_ts}] " + " ".join(block_lines))
            block_lines = []
    if block_lines:
        body.append(f"[{block_ts}] " + " ".join(block_lines))

    if not body:
        return ""

    header = [f"# {title}", f"Source: {video_url}", f"TranscriptSource: faster-whisper ({resolved_model})"]
    if extra_meta:
        for k, v in extra_meta.items():
            if v:
                header.append(f"{k}: {v}")
    header.append("")
    return "\n".join(header) + "\n\n".join(body) + "\n"
