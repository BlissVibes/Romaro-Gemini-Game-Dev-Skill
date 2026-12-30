"""Reusable single-file Tailscale Asset & Turnaround Review Server (Law 18).

Features:
- Dynamic asset manifest (GET /api/assets -> gallery_manifest.json)
- Triple-redundant atomic persistence (POST /api/reviews -> review_notes.json + backup + REVIEW_FEEDBACK_LOG.md)
- Live hardware & render-queue telemetry (GET /api/telemetry, 1.8s cache, fresh render_queue.json)
- Headless-only Blender/Python active process check (ignores idle Blender GUI windows & MCP helpers)
- Optional /balance_map.html passthrough to tools/*balance_map*.html or docs/*balance_map*.html
- Tailscale-first binding with loopback + Tailnet IP allowlist (--host, --port, --allow-lan)
"""

from __future__ import annotations

import argparse
import datetime as dt
import http.server
import ipaddress
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

try:
    import psutil  # type: ignore
except ImportError:
    psutil = None

STATIC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = STATIC_DIR.parent
MANIFEST_JSON = STATIC_DIR / "gallery_manifest.json"
RENDER_QUEUE_JSON = STATIC_DIR / "render_queue.json"
PRIMARY_JSON = PROJECT_ROOT / "review_notes.json"
BACKUP_DIR = PROJECT_ROOT / "docs" / "review_backups"
BACKUP_JSON = BACKUP_DIR / "review_notes_backup.json"
MARKDOWN_LOG = PROJECT_ROOT / "REVIEW_FEEDBACK_LOG.md"
ASSETS_DIR = STATIC_DIR / "gallery_assets"

TAILSCALE_V4_NET = ipaddress.ip_network("100.64.0.0/10")
TAILSCALE_V6_NET = ipaddress.ip_network("fd7a:115c:a1e0::/48")

REVIEW_LOCK = threading.Lock()
TELEMETRY_LOCK = threading.Lock()
_TELEMETRY_CACHE: dict[str, Any] = {"ts": 0.0, "data": None}
_CPU_TEMP_CACHE: dict[str, Any] = {"ts": 0.0, "val": None}
ALLOW_LAN = False
PROJECT_NAME = PROJECT_ROOT.name


def _utc_local_iso() -> str:
    return dt.datetime.now().replace(microsecond=0).isoformat()


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    for attempt in range(1, 6):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.04 * attempt)
    os.replace(tmp, path)


def _atomic_write_json(path: Path, data: Any) -> None:
    _atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False))


def _load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except Exception:
        return default


def _load_reviews() -> dict[str, Any]:
    data = _load_json(PRIMARY_JSON, None)
    if isinstance(data, dict):
        return data
    backup = _load_json(BACKUP_JSON, None)
    if isinstance(backup, dict):
        return backup
    return {}


def _find_balance_map() -> Path | None:
    for folder in (PROJECT_ROOT / "tools", PROJECT_ROOT / "docs"):
        if not folder.exists():
            continue
        for p in sorted(folder.iterdir()):
            if p.is_file() and p.suffix.lower() == ".html" and "balance_map" in p.name.lower():
                return p
    return None


def _write_markdown_log(reviews: dict[str, Any], manifest: list[dict[str, Any]]) -> None:
    meta_by_id = {str(a.get("id", "")).lower(): a for a in manifest if isinstance(a, dict)}
    lines = [
        f"# {PROJECT_NAME} — Asset & Turnaround Review Feedback Log",
        "",
        f"> Auto-generated on `{_utc_local_iso()}` from `review_notes.json`.",
        "",
    ]
    if not reviews:
        lines.append("_No reviews recorded yet._")
    else:
        for asset_id, entry in sorted(reviews.items(), key=lambda kv: str(kv[1].get("updatedAt", "")), reverse=True):
            status = str(entry.get("status", "pending")).upper()
            title = str((meta_by_id.get(asset_id.lower()) or {}).get("title") or asset_id)
            note = str(entry.get("userNote") or "").strip()
            pins = entry.get("pins") or []
            updated = str(entry.get("updatedAt") or "")
            lines.append(f"## [{status}] {title} (`{asset_id}`)")
            if updated:
                lines.append(f"- **Updated:** `{updated}`")
            if note:
                lines.append(f"- **Note:** {note}")
            for i, pin in enumerate(pins, start=1):
                if not isinstance(pin, dict):
                    continue
                if "pos3d" in pin and pin["pos3d"]:
                    lines.append(f"- **Pin #{i} (3D `{pin['pos3d']}`):** {pin.get('text', '')}")
                else:
                    lines.append(f"- **Pin #{i} @ ({pin.get('x', 0)}%, {pin.get('y', 0)}%):** {pin.get('text', '')}")
            lines.append("")
    _atomic_write_text(MARKDOWN_LOG, "\n".join(lines) + "\n")


def _sample_gpu() -> dict[str, Any]:
    try:
        kwargs: dict[str, Any] = {"capture_output": True, "text": True, "timeout": 2}
        if sys.platform == "win32":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        res = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw",
                "--format=csv,noheader,nounits",
            ],
            **kwargs,
        )
        if res.returncode == 0 and res.stdout.strip():
            parts = [p.strip() for p in res.stdout.strip().splitlines()[0].split(",")]
            if len(parts) >= 6:
                return {
                    "name": parts[0].replace("NVIDIA GeForce ", ""),
                    "util": int(float(parts[1])),
                    "vramUsedMB": int(float(parts[2])),
                    "vramTotalMB": int(float(parts[3])),
                    "tempC": int(float(parts[4])),
                    "powerW": round(float(parts[5]), 1),
                }
    except Exception:
        pass
    return {"name": "N/A", "util": 0, "vramUsedMB": 0, "vramTotalMB": 0, "tempC": None, "powerW": None}


def _cpu_temp_worker() -> None:
    """Refresh CPU temp asynchronously so /api/telemetry never blocks on PowerShell CIM."""
    if sys.platform != "win32":
        return
    ps_script = (
        "$t=$null;"
        "foreach($ns in @('root/LibreHardwareMonitor','root/OpenHardwareMonitor')){"
        "  try{$s=Get-CimInstance -Namespace $ns -ClassName Sensor -ErrorAction Stop | "
        "    Where-Object{$_.SensorType -eq 'Temperature' -and $_.Name -match 'CPU Package|Core Average|Tctl'} | Select-Object -First 1;"
        "    if($s -and $s.Value){$t=[double]$s.Value;break}"
        "  }catch{}"
        "}"
        "if($null -eq $t){"
        "  try{$z=Get-CimInstance -Namespace root/WMI -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction Stop | Select-Object -First 1;"
        "    if($z -and $z.CurrentTemperature){$t=([double]$z.CurrentTemperature/10.0)-273.15}"
        "  }catch{}"
        "}"
        "if($null -ne $t){[math]::Round($t,1)}"
    )
    val = None
    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_script],
            capture_output=True,
            text=True,
            timeout=4.0,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000),
        )
        raw = res.stdout.strip()
        if raw:
            parsed = float(raw)
            if 5.0 < parsed < 120.0:
                val = parsed
    except Exception:
        pass
    _CPU_TEMP_CACHE["val"] = val
    _CPU_TEMP_CACHE["busy"] = False


def _sample_cpu_temp() -> float | None:
    if sys.platform != "win32":
        return None
    now = time.monotonic()
    if (now - float(_CPU_TEMP_CACHE["ts"])) >= 10.0 and not _CPU_TEMP_CACHE.get("busy"):
        _CPU_TEMP_CACHE["ts"] = now
        _CPU_TEMP_CACHE["busy"] = True
        threading.Thread(target=_cpu_temp_worker, daemon=True).start()
    return _CPU_TEMP_CACHE["val"]


def _sample_active_procs() -> list[str]:
    """Only flag headless render/generation jobs (never idle Blender GUI windows or MCP helpers)."""
    if psutil is None:
        return []
    found: set[str] = set()
    try:
        for proc in psutil.process_iter(["name"]):
            name = str(proc.info.get("name") or "").lower()
            if "blender" not in name and "python" not in name:
                continue
            try:
                cmd = " ".join(str(x) for x in (proc.cmdline() or [])).lower()
            except Exception:
                continue
            if "blender" in name and ("--background" in cmd or " -b " in f" {cmd} " or "--python" in cmd):
                found.add("Blender Headless Render/Build")
            elif "python" in name and any(k in cmd for k in ("topxi", "generate_mesh", "render_", "bake_", "run_hunyuan")):
                found.add("Python 3D/Image Job")
    except Exception:
        pass
    return sorted(found)


def get_telemetry() -> dict[str, Any]:
    now = time.monotonic()
    with TELEMETRY_LOCK:
        cached = _TELEMETRY_CACHE["data"]
        if cached is None or (now - float(_TELEMETRY_CACHE["ts"])) >= 1.8:
            cpu_util = round(float(psutil.cpu_percent(interval=None)), 1) if psutil else 0.0
            if psutil:
                vm = psutil.virtual_memory()
                ram_used = round(vm.used / (1024**3), 1)
                ram_total = round(vm.total / (1024**3), 1)
            else:
                ram_used, ram_total = 0.0, 0.0
            cached = {
                "cpu": {
                    "util": cpu_util,
                    "tempC": _sample_cpu_temp(),
                    "ramUsedGB": ram_used,
                    "ramTotalGB": ram_total,
                },
                "gpu": _sample_gpu(),
                "activeProcs": _sample_active_procs(),
            }
            _TELEMETRY_CACHE["data"] = cached
            _TELEMETRY_CACHE["ts"] = now

    queue = _load_json(RENDER_QUEUE_JSON, {"active": None, "queued": [], "completed": [], "updatedAt": ""})
    out = dict(cached)
    out["queue"] = queue
    out["ts"] = dt.datetime.now().strftime("%H:%M:%S")
    return out


def is_client_allowed(client_ip: str) -> bool:
    if ALLOW_LAN:
        return True
    try:
        ip_obj = ipaddress.ip_address(client_ip)
        if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped is not None:
            ip_obj = ip_obj.ipv4_mapped
        return bool(
            ip_obj.is_loopback
            or (ip_obj.version == 4 and ip_obj in TAILSCALE_V4_NET)
            or (ip_obj.version == 6 and ip_obj in TAILSCALE_V6_NET)
        )
    except ValueError:
        return False


class ReviewHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def log_message(self, format: str, *args) -> None:
        return

    def _check_access(self) -> bool:
        if not is_client_allowed(self.client_address[0]):
            self.send_error(403, "Forbidden: loopback or Tailscale only")
            return False
        return True

    def _send_json(self, payload: Any, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html_file(self, path: Path) -> None:
        body = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if not self._check_access():
            return
        path = self.path.split("?", 1)[0].rstrip("/").lower()
        if path == "" or path == "/":
            self.path = "/turnaround_review.html"
            return super().do_GET()
        if path == "/api/assets":
            return self._send_json(_load_json(MANIFEST_JSON, []))
        if path == "/api/reviews":
            return self._send_json(_load_reviews())
        if path == "/api/telemetry":
            return self._send_json(get_telemetry())
        if path == "/balance_map.html":
            bm = _find_balance_map()
            if bm and bm.exists():
                return self._send_html_file(bm)
            return self._send_json({"error": "No balance map HTML found"}, 404)
        return super().do_GET()

    def do_POST(self) -> None:
        if not self._check_access():
            return
        path = self.path.split("?", 1)[0].rstrip("/").lower()
        if path != "/api/reviews":
            return self._send_json({"error": "Not found"}, 404)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            patch = json.loads(raw.decode("utf-8"))
            if not isinstance(patch, dict):
                return self._send_json({"error": "Expected JSON object"}, 400)
        except Exception as exc:
            return self._send_json({"error": f"Invalid JSON: {exc}"}, 400)

        with REVIEW_LOCK:
            current = _load_reviews()
            for asset_id, fields in patch.items():
                if not isinstance(fields, dict):
                    continue
                rec = dict(current.get(asset_id) or {"status": "pending", "userNote": "", "pins": []})
                for key in ("status", "userNote", "pins"):
                    if key in fields:
                        rec[key] = fields[key]
                rec["updatedAt"] = _utc_local_iso()
                current[str(asset_id)] = rec

            _atomic_write_json(PRIMARY_JSON, current)
            BACKUP_DIR.mkdir(parents=True, exist_ok=True)
            shutil.copy2(PRIMARY_JSON, BACKUP_JSON)
            manifest = _load_json(MANIFEST_JSON, [])
            _write_markdown_log(current, manifest if isinstance(manifest, list) else [])

        return self._send_json({"ok": True, "count": len(current)})


class ReusableThreadingServer(http.server.ThreadingHTTPServer):
    allow_reuse_address = sys.platform != "win32"


def main() -> None:
    global ALLOW_LAN, PROJECT_NAME
    parser = argparse.ArgumentParser(description="Live Asset & Turnaround Review Server (2D Images + 3D GLB Models)")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (e.g. 127.0.0.1, Tailscale IP, or 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8765, help="HTTP port")
    parser.add_argument("--allow-lan", action="store_true", help="Allow non-Tailscale LAN clients")
    parser.add_argument("--project", default=PROJECT_ROOT.name, help="Project display name")
    args = parser.parse_args()

    ALLOW_LAN = bool(args.allow_lan)
    PROJECT_NAME = args.project
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    if not MANIFEST_JSON.exists():
        _atomic_write_json(MANIFEST_JSON, [])
    if not RENDER_QUEUE_JSON.exists():
        _atomic_write_json(RENDER_QUEUE_JSON, {"active": None, "queued": [], "completed": [], "updatedAt": ""})

    server = ReusableThreadingServer((args.host, args.port), ReviewHandler)
    print(f"[review] {PROJECT_NAME} Asset Review running at http://{args.host}:{args.port}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[review] Shutting down.")
        server.server_close()


if __name__ == "__main__":
    main()
