"""Live atomic telemetry writer for monitor.html (harvest_status.json + harvest_status.js)."""

from __future__ import annotations

import datetime as _dt
import json
import os
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from yoink_common import file_lock

DB_ROOT = Path(os.environ.get("ROMARO_VAULT_DIR") or Path(__file__).resolve().parent.parent).resolve()
INDEX_DIR = DB_ROOT / "index"
STATUS_JSON = INDEX_DIR / "harvest_status.json"
STATUS_JS = INDEX_DIR / "harvest_status.js"

SECTION_DEFS = [
    ("canon", "Romaro Core Canon (13 Laws, 6 Vols, Catalog)", DB_ROOT / "00_Romaro_Core_Canon"),
    ("studios_valve_bungie", "Valve & Bungie (Halo + Destiny)", DB_ROOT / "03_Studio_Publications_Valve_Bungie"),
    ("siggraph_mp_only", "SIGGRAPH Advances (Multiplayer Balance Only)", DB_ROOT / "02_SIGGRAPH_RealTimeRendering_SelfShadow"),
    ("gdcvault_free", "GDC Vault (/free Sessions & Decks)", DB_ROOT / "04_GDC_Vault_Free_Slides"),
    ("archive_org", "Archive.org (GD Mag + GDC Proc + SIGGRAPH)", DB_ROOT / "05_ArchiveOrg_GDMag_Proceedings_SIGGRAPH"),
    ("gdc_youtube", "GDC YouTube (@GDCFestivalofGaming)", DB_ROOT / "01_GDC_YouTube_Transcripts"),
    ("game_ai_pro", "Game AI Pro (Vols 1-3 Free PDFs)", DB_ROOT / "06_Game_AI_Pro_PDFs"),
    ("youtube_extra", "Dev YouTube (Sakurai, AI&Games, GMTK, Steam)", DB_ROOT / "07_Dev_YouTube_Channels"),
    ("dev_blogs", "Netcode, Balance & Studio Tech Blogs", DB_ROOT / "08_Netcode_Balance_Studio_Blogs"),
    ("papers_swarms", "Swarm, Crowd & XPBD Physics Papers", DB_ROOT / "09_Swarm_Physics_Animation_Papers"),
    ("gamedeveloper", "GameDeveloper.com Written Postmortems", DB_ROOT / "10_GameDeveloper_Postmortems"),
    ("gdd_bibles", "Historical Studio GDD Bibles", DB_ROOT / "11_Historical_GDD_Bibles"),
]


def _atomic_write(path: Path, text: str) -> None:
    import time as _time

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
            _time.sleep(0.05 * (attempt + 1))


def dir_bytes(path: Path) -> int:
    if not path.exists():
        return 0
    total = 0
    for p in path.rglob("*"):
        if p.is_file():
            try:
                total += p.stat().st_size
            except OSError:
                pass
    return total


class TelemetryStore:
    def __init__(self) -> None:
        self._dirty_sections: Dict[str, Dict[str, Any]] = {}
        self._pending_logs: List[Dict[str, str]] = []
        self._dirty_overall: Optional[str] = None
        self._dirty_index_stats: Optional[Tuple[int, int, int, List[Dict[str, Any]]]] = None
        self.data: Dict[str, Any] = self._load_or_init()

    @staticmethod
    def _default_section(key: str, label: str, folder: Path) -> Dict[str, Any]:
        return {
            "key": key,
            "label": label,
            "folder": str(folder),
            "discovered_total": 0,
            "downloaded_count": 0,
            "skipped_count": 0,
            "error_count": 0,
            "actual_bytes": dir_bytes(folder),
            "est_total_bytes": 0,
            "current_item": "",
            "status": "idle",
        }

    def _ensure_sections(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        sections = payload.setdefault("sections", {})
        for key, label, folder in SECTION_DEFS:
            if key not in sections or not isinstance(sections[key], dict):
                sections[key] = self._default_section(key, label, folder)
            else:
                sections[key].setdefault("key", key)
                sections[key].setdefault("label", label)
                sections[key].setdefault("folder", str(folder))
        return payload

    def _load_or_init(self) -> Dict[str, Any]:
        if STATUS_JSON.exists():
            try:
                loaded = json.loads(STATUS_JSON.read_text(encoding="utf-8", errors="replace"))
                if isinstance(loaded, dict) and isinstance(loaded.get("sections"), dict):
                    return self._ensure_sections(loaded)
            except Exception:
                pass
        sections = {
            key: self._default_section(key, label, folder)
            for key, label, folder in SECTION_DEFS
        }
        return {
            "overall_state": "idle",
            "updated_at": "",
            "x_drive_free_gb": self._free_gb(),
            "fts_docs": 0,
            "fts_chunks": 0,
            "fts_db_bytes": 0,
            "sections": sections,
            "games_covered": [],
            "recent_logs": [],
        }

    @staticmethod
    def _free_gb() -> float:
        try:
            usage = shutil.disk_usage(str(DB_ROOT))
            return round(usage.free / (1024 ** 3), 2)
        except Exception:
            return 0.0

    def log(self, level: str, section: str, message: str) -> None:
        ts = _dt.datetime.now().strftime("%H:%M:%S")
        entry = {"ts": ts, "level": level.upper(), "section": section, "msg": message}
        self._pending_logs.append(entry)
        logs: List[Dict[str, str]] = self.data.setdefault("recent_logs", [])
        logs.append(entry)
        if len(logs) > 200:
            self.data["recent_logs"] = logs[-200:]

    def update_section(self, key: str, **fields: Any) -> None:
        sec = self.data["sections"].setdefault(key, {"key": key})
        sec.update(fields)
        dirty = self._dirty_sections.setdefault(key, {})
        dirty.update(fields)
        folder = Path(sec.get("folder", ""))
        if folder.exists():
            sec["actual_bytes"] = dir_bytes(folder)

    def set_overall(self, state: str) -> None:
        self.data["overall_state"] = state
        self._dirty_overall = state

    def set_index_stats(self, fts_docs: int, fts_chunks: int, fts_db_bytes: int, games_covered: List[Dict[str, Any]]) -> None:
        self.data["fts_docs"] = fts_docs
        self.data["fts_chunks"] = fts_chunks
        self.data["fts_db_bytes"] = fts_db_bytes
        self.data["games_covered"] = games_covered
        self._dirty_index_stats = (fts_docs, fts_chunks, fts_db_bytes, games_covered)

    def flush(self) -> None:
        with file_lock(INDEX_DIR / "harvest_status.lock", timeout=15.0):
            latest = self._load_or_init()
            for key, fields in self._dirty_sections.items():
                sec = latest["sections"].setdefault(key, {"key": key})
                sec.update(fields)
            if self._pending_logs:
                logs = latest.setdefault("recent_logs", [])
                logs.extend(self._pending_logs)
                if len(logs) > 200:
                    latest["recent_logs"] = logs[-200:]
            if self._dirty_overall is not None:
                latest["overall_state"] = self._dirty_overall
            if self._dirty_index_stats is not None:
                fts_docs, fts_chunks, fts_db_bytes, games_covered = self._dirty_index_stats
                latest["fts_docs"] = fts_docs
                latest["fts_chunks"] = fts_chunks
                latest["fts_db_bytes"] = fts_db_bytes
                latest["games_covered"] = games_covered

            latest["updated_at"] = _dt.datetime.now(_dt.timezone.utc).isoformat()
            latest["x_drive_free_gb"] = self._free_gb()
            for key, _, folder in SECTION_DEFS:
                if key in latest["sections"]:
                    latest["sections"][key]["actual_bytes"] = dir_bytes(folder)

            raw = json.dumps(latest, indent=2, ensure_ascii=False)
            _atomic_write(STATUS_JSON, raw)
            _atomic_write(STATUS_JS, f"window.__ROMARO_STATUS__ = {raw};\n")

            self.data = latest
            self._dirty_sections.clear()
            self._pending_logs.clear()
            self._dirty_overall = None
            self._dirty_index_stats = None
