#!/usr/bin/env python3
"""
Global Roblox Open Cloud Autopublish CLI for Romaro projects.
Builds Rojo projects to dist/<ProjectName>.rbxl (avoiding Studio .rbxlx.lock conflicts)
and publishes versions via Roblox Open Cloud Place Publishing API.
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Optional, Tuple

GLOBAL_SECRET_PATH = Path(r"C:\Users\Mark\.gemini\secrets\roblox_open_cloud.json")
ROKIT_ROJO_FALLBACK = Path(r"C:\Users\Mark\.rokit\bin\rojo.exe")
GITIGNORE_REQUIRED_ENTRIES = [
    ".env*",
    "*.rbxl.lock",
    "*.rbxlx.lock",
    "dist/",
    "*.local.json",
]


def default_config(project_dir: Path) -> dict[str, Any]:
    project_name = project_dir.name or "RobloxGame"
    return {
        "projectName": project_name,
        "universeId": None,
        "placeId": None,
        "projectFile": "default.project.json",
        "buildOutput": f"dist/{project_name}.rbxl",
        "buildWithRojo": True,
        "versionType": "Published",
        "watchPaths": ["src", "default.project.json"],
    }


def load_config(project_dir: Path) -> dict[str, Any]:
    cfg_path = project_dir / ".roblox-publish.json"
    cfg = default_config(project_dir)
    if cfg_path.is_file():
        try:
            loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                cfg.update(loaded)
        except Exception as exc:
            print(f"[autopublish] Warning: failed to parse {cfg_path}: {exc}", file=sys.stderr)
    return cfg


def save_config(project_dir: Path, cfg: dict[str, Any]) -> Path:
    cfg_path = project_dir / ".roblox-publish.json"
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    return cfg_path


def ensure_gitignore(project_dir: Path) -> Path:
    gi_path = project_dir / ".gitignore"
    existing_lines: list[str] = []
    if gi_path.is_file():
        existing_lines = gi_path.read_text(encoding="utf-8").splitlines()

    existing_lower = {line.strip().lower() for line in existing_lines if line.strip()}
    added = False
    for entry in GITIGNORE_REQUIRED_ENTRIES:
        if entry.lower() not in existing_lower:
            existing_lines.append(entry)
            existing_lower.add(entry.lower())
            added = True

    if added or not gi_path.is_file():
        content = "\n".join(existing_lines).rstrip() + "\n"
        gi_path.write_text(content, encoding="utf-8")
    return gi_path


def load_global_secrets() -> dict[str, Any]:
    if not GLOBAL_SECRET_PATH.is_file():
        return {"default_api_key": "", "keys": {}}
    try:
        data = json.loads(GLOBAL_SECRET_PATH.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return {"default_api_key": "", "keys": {}}
        if not isinstance(data.get("keys"), dict):
            data["keys"] = {}
        if not isinstance(data.get("default_api_key"), str):
            data["default_api_key"] = ""
        return data
    except Exception:
        return {"default_api_key": "", "keys": {}}


def save_global_secrets(data: dict[str, Any]) -> None:
    GLOBAL_SECRET_PATH.parent.mkdir(parents=True, exist_ok=True)
    GLOBAL_SECRET_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def read_local_env_key(project_dir: Path) -> Optional[str]:
    env_path = project_dir / ".env.roblox.local"
    if not env_path.is_file():
        return None
    try:
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip().lower() == "roblox_open_cloud_api_key":
                cleaned = v.strip().strip('"').strip("'").strip()
                if cleaned:
                    return cleaned
    except Exception:
        return None
    return None


def resolve_api_key(
    project_dir: Path,
    cfg: dict[str, Any],
    cli_api_key: Optional[str] = None,
) -> Tuple[Optional[str], str]:
    if cli_api_key and cli_api_key.strip():
        return cli_api_key.strip(), "CLI --api-key"

    for env_k, env_v in os.environ.items():
        if env_k.lower() == "roblox_open_cloud_api_key" and env_v.strip():
            return env_v.strip(), f"env:{env_k}"

    local_env_key = read_local_env_key(project_dir)
    if local_env_key:
        return local_env_key, ".env.roblox.local"

    secrets = load_global_secrets()
    keys_map: dict[str, Any] = secrets.get("keys", {})
    universe_id = cfg.get("universeId")
    if universe_id is not None:
        u_str = str(universe_id).strip().lower()
        for k, v in keys_map.items():
            if str(k).strip().lower() == u_str and isinstance(v, str) and v.strip():
                return v.strip(), f"global secrets (universeId:{universe_id})"

    project_name = str(cfg.get("projectName") or project_dir.name).strip().lower()
    if project_name:
        for k, v in keys_map.items():
            if str(k).strip().lower() == project_name and isinstance(v, str) and v.strip():
                return v.strip(), f"global secrets (project:{cfg.get('projectName')})"

    default_key = secrets.get("default_api_key", "")
    if isinstance(default_key, str) and default_key.strip():
        return default_key.strip(), "global secrets (default_api_key)"

    return None, "missing"


def parse_roblox_url(url: str) -> Tuple[Optional[int], Optional[int]]:
    cleaned = url.strip()
    m_creator = re.search(
        r"create\.roblox\.com/dashboard/creations/experiences/(\d+)/places/(\d+)",
        cleaned,
        re.IGNORECASE,
    )
    if m_creator:
        return int(m_creator.group(1)), int(m_creator.group(2))

    m_game = re.search(r"roblox\.com/games/(\d+)", cleaned, re.IGNORECASE)
    if m_game:
        return None, int(m_game.group(1))

    m_places = re.search(r"/experiences/(\d+)", cleaned, re.IGNORECASE)
    if m_places:
        return int(m_places.group(1)), None

    return None, None


def fetch_universe_id(place_id: int) -> Optional[int]:
    url = f"https://apis.roblox.com/universes/v1/places/{place_id}/universe"
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            for k, v in payload.items():
                if k.lower() == "universeid" and v is not None:
                    return int(v)
    except Exception as exc:
        print(f"[autopublish] Warning: could not auto-resolve universeId for placeId {place_id}: {exc}", file=sys.stderr)
    return None


def find_rojo() -> Optional[str]:
    found = shutil.which("rojo")
    if found:
        return found
    if ROKIT_ROJO_FALLBACK.is_file():
        return str(ROKIT_ROJO_FALLBACK)
    return None


def build_place(project_dir: Path, cfg: dict[str, Any], override_file: Optional[str]) -> Path:
    if override_file:
        target = Path(override_file)
        if not target.is_absolute():
            target = project_dir / target
        if not target.is_file():
            raise FileNotFoundError(f"Specified --file does not exist: {target}")
        return target

    if not cfg.get("buildWithRojo", True):
        place_file = cfg.get("placeFile") or cfg.get("buildOutput")
        target = Path(str(place_file))
        if not target.is_absolute():
            target = project_dir / target
        if not target.is_file():
            raise FileNotFoundError(f"Configured place file does not exist: {target}")
        return target

    rojo_bin = find_rojo()
    if not rojo_bin:
        raise RuntimeError(
            "Rojo executable not found in PATH or C:\\Users\\Mark\\.rokit\\bin\\rojo.exe"
        )

    project_file = project_dir / str(cfg.get("projectFile", "default.project.json"))
    if not project_file.is_file():
        raise FileNotFoundError(f"Rojo project file not found: {project_file}")

    out_rel = str(cfg.get("buildOutput") or f"dist/{cfg.get('projectName', project_dir.name)}.rbxl")
    out_path = Path(out_rel)
    if not out_path.is_absolute():
        out_path = project_dir / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = [rojo_bin, "build", str(project_file), "-o", str(out_path)]
    print(f"[autopublish] Building: {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=str(project_dir), capture_output=True, text=True)
    if proc.returncode != 0:
        if proc.stdout:
            print(proc.stdout, file=sys.stderr)
        if proc.stderr:
            print(proc.stderr, file=sys.stderr)
        raise RuntimeError(f"Rojo build failed with exit code {proc.returncode}")
    if not out_path.is_file() or out_path.stat().st_size == 0:
        raise RuntimeError(f"Rojo build produced missing or empty file: {out_path}")
    print(f"[autopublish] Built {out_path} ({out_path.stat().st_size:,} bytes)")
    return out_path


def publish_place_file(
    place_file: Path,
    universe_id: int,
    place_id: int,
    version_type: str,
    api_key: str,
) -> dict[str, Any]:
    ext = place_file.suffix.lower()
    content_type = "application/xml" if ext == ".rbxlx" else "application/octet-stream"
    endpoint = (
        f"https://apis.roblox.com/universes/v1/{universe_id}/places/{place_id}/versions"
        f"?versionType={version_type}"
    )
    data = place_file.read_bytes()
    req = urllib.request.Request(
        endpoint,
        data=data,
        method="POST",
        headers={
            "x-api-key": api_key,
            "Content-Type": content_type,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as err:
        err_body = ""
        try:
            err_body = err.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        print(f"[autopublish] HTTP {err.code} from Open Cloud: {err_body}", file=sys.stderr)
        if err.code in (401, 403):
            print(
                "[autopublish] Hint: Check your Open Cloud API key has 'universe-places:write' scope, "
                "targets this Experience, and includes your IP CIDR (e.g. 0.0.0.0/0 or <home_ip>/32).",
                file=sys.stderr,
            )
        elif err.code == 404:
            print(
                "[autopublish] Hint: Verify universeId and placeId in .roblox-publish.json match your Experience.",
                file=sys.stderr,
            )
        raise


def print_status(project_dir: Path, cfg: dict[str, Any], cli_api_key: Optional[str]) -> None:
    _, key_source = resolve_api_key(project_dir, cfg, cli_api_key)
    universe_id = cfg.get("universeId")
    place_id = cfg.get("placeId")
    print(f"Project:       {cfg.get('projectName')}")
    print(f"Directory:     {project_dir}")
    print(f"Universe ID:   {universe_id if universe_id is not None else 'NOT SET'}")
    print(f"Place ID:      {place_id if place_id is not None else 'NOT SET'}")
    print(
        f"Build Mode:    {'Rojo -> ' + str(cfg.get('buildOutput')) if cfg.get('buildWithRojo', True) else 'Direct file'}"
    )
    print(f"Version Type:  {cfg.get('versionType', 'Published')}")
    print(f"API Key:       {'CONFIGURED (' + key_source + ')' if key_source != 'missing' else 'MISSING'}")

    if universe_id is None or place_id is None:
        print(
            "\nNext step: Publish once in Roblox Studio (Alt+P), then run:\n"
            '  .\\scripts\\publish.ps1 -Init -Url "https://www.roblox.com/games/<PLACE_ID>"'
        )
    elif key_source == "missing":
        print(
            "\nNext step: Create an Open Cloud API key (universe-places:write) on Creator Hub, then run:\n"
            "  .\\scripts\\publish.ps1 -Init -SetGlobalKey"
        )


def snapshot_mtimes(project_dir: Path, watch_paths: list[str]) -> dict[str, float]:
    mtimes: dict[str, float] = {}
    for rel in watch_paths:
        target = Path(rel)
        if not target.is_absolute():
            target = project_dir / target
        if target.is_file():
            mtimes[str(target)] = target.stat().st_mtime
        elif target.is_dir():
            for p in target.rglob("*"):
                if p.is_file():
                    mtimes[str(p)] = p.stat().st_mtime
    return mtimes


def handle_init(args: argparse.Namespace, project_dir: Path, cfg: dict[str, Any]) -> int:
    u_id = args.universe_id
    p_id = args.place_id

    if args.url:
        parsed_u, parsed_p = parse_roblox_url(args.url)
        if u_id is None and parsed_u is not None:
            u_id = parsed_u
        if p_id is None and parsed_p is not None:
            p_id = parsed_p

    if p_id is not None and u_id is None:
        print(f"[autopublish] Resolving universeId for placeId {p_id}...")
        u_id = fetch_universe_id(p_id)

    if u_id is not None:
        cfg["universeId"] = int(u_id)
    if p_id is not None:
        cfg["placeId"] = int(p_id)

    cfg_path = save_config(project_dir, cfg)
    gi_path = ensure_gitignore(project_dir)
    print(f"[autopublish] Updated {cfg_path}")
    print(f"[autopublish] Verified {gi_path}")

    if args.set_global_key or args.set_project_key:
        secret_val = args.api_key.strip() if args.api_key else getpass.getpass("Enter Roblox Open Cloud API key (input hidden): ").strip()
        if not secret_val:
            print("[autopublish] Error: empty API key provided; nothing saved.", file=sys.stderr)
            return 1
        secrets = load_global_secrets()
        if args.set_global_key:
            secrets["default_api_key"] = secret_val
            print(f"[autopublish] Saved global default API key to {GLOBAL_SECRET_PATH}")
        if args.set_project_key:
            key_slot = str(cfg["universeId"]) if cfg.get("universeId") is not None else str(cfg.get("projectName") or project_dir.name)
            secrets["keys"][key_slot] = secret_val
            print(f"[autopublish] Saved project API key under slot '{key_slot}' in {GLOBAL_SECRET_PATH}")
        save_global_secrets(secrets)

    print_status(project_dir, cfg, args.api_key)
    return 0


def run_once(args: argparse.Namespace, project_dir: Path, cfg: dict[str, Any]) -> int:
    try:
        built_file = build_place(project_dir, cfg, args.file)
    except Exception as exc:
        print(f"[autopublish] Build error: {exc}", file=sys.stderr)
        return 1

    version_type = "Saved" if args.draft else str(cfg.get("versionType") or "Published")
    universe_id = cfg.get("universeId")
    place_id = cfg.get("placeId")
    api_key, key_source = resolve_api_key(project_dir, cfg, args.api_key)

    if args.dry_run:
        endpoint = (
            f"https://apis.roblox.com/universes/v1/{universe_id}/places/{place_id}/versions?versionType={version_type}"
            if universe_id is not None and place_id is not None
            else "<pending --init universeId/placeId>"
        )
        print(f"[autopublish] DRY RUN OK")
        print(f"  Built file:  {built_file} ({built_file.stat().st_size:,} bytes)")
        print(f"  Target URL:  {endpoint}")
        print(f"  Credentials: {key_source}")
        return 0

    if universe_id is None or place_id is None:
        print(
            "[autopublish] Missing universeId or placeId in .roblox-publish.json. "
            "Publish once in Studio (Alt+P) then run --init --url <roblox_url>.",
            file=sys.stderr,
        )
        return 1

    if not api_key:
        print(
            "[autopublish] Missing Open Cloud API key. Run --init --set-global-key (or set ROBLOX_OPEN_CLOUD_API_KEY).",
            file=sys.stderr,
        )
        return 1

    try:
        res = publish_place_file(built_file, int(universe_id), int(place_id), version_type, api_key)
    except Exception:
        return 1

    version_num = res.get("versionNumber", "unknown")
    print(f"[autopublish] SUCCESS ({version_type}) -> versionNumber={version_num}")
    print(f"[autopublish] Play URL: https://www.roblox.com/games/{place_id}")
    return 0


def run_watch(args: argparse.Namespace, project_dir: Path, cfg: dict[str, Any]) -> int:
    watch_paths = cfg.get("watchPaths") or ["src", "default.project.json"]
    print(f"[autopublish] Watching {watch_paths} in {project_dir} (Ctrl+C to stop)...")
    prev = snapshot_mtimes(project_dir, watch_paths)
    pending_since: Optional[float] = None
    try:
        while True:
            time.sleep(1.5)
            curr = snapshot_mtimes(project_dir, watch_paths)
            if curr != prev:
                prev = curr
                pending_since = time.monotonic()
            elif pending_since is not None and (time.monotonic() - pending_since) >= 1.0:
                pending_since = None
                print("[autopublish] Change detected; rebuilding & publishing...")
                run_once(args, project_dir, cfg)
    except KeyboardInterrupt:
        print("\n[autopublish] Watch stopped.")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Roblox Open Cloud Autopublish CLI")
    parser.add_argument("--project-dir", default=os.getcwd(), help="Roblox project root directory")
    parser.add_argument("--init", action="store_true", help="Initialize or update .roblox-publish.json and secrets")
    parser.add_argument("--url", help="Roblox game or Creator Hub URL to extract placeId/universeId")
    parser.add_argument("--place-id", type=int, help="Roblox Place ID")
    parser.add_argument("--universe-id", type=int, help="Roblox Universe ID")
    parser.add_argument("--set-global-key", action="store_true", help="Store default Open Cloud API key globally")
    parser.add_argument("--set-project-key", action="store_true", help="Store Open Cloud API key for this project")
    parser.add_argument("--api-key", help="Explicit Open Cloud API key override")
    parser.add_argument("--status", action="store_true", help="Show current autopublish configuration status")
    parser.add_argument("--file", help="Publish an existing .rbxl or .rbxlx file instead of running Rojo")
    parser.add_argument("--draft", action="store_true", help="Upload with versionType=Saved instead of Published")
    parser.add_argument("--dry-run", action="store_true", help="Build and validate config without uploading")
    parser.add_argument("--watch", action="store_true", help="Watch source files and auto-publish on change")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).resolve()
    cfg = load_config(project_dir)

    if args.init:
        return handle_init(args, project_dir, cfg)
    if args.status:
        print_status(project_dir, cfg, args.api_key)
        return 0
    if args.watch:
        return run_watch(args, project_dir, cfg)
    return run_once(args, project_dir, cfg)


if __name__ == "__main__":
    sys.exit(main())
