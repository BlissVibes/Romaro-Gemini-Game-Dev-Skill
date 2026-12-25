"""Orchestrate filtered Romaro harvest (Valve, Bungie, RealTimeRendering MP-Only, Archive.org, GDC Vault /free, GDC YouTube) + live FTS5 rebuilds."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from harvest_telemetry import TelemetryStore

SCRIPTS_DIR = Path(__file__).resolve().parent


def run_step(label: str, cmd: list[str]) -> None:
    print(f"\n=== [{label}] ===")
    t = TelemetryStore()
    t.log("INFO", "orchestrator", f"Starting: {label}")
    t.flush()
    res = subprocess.run(cmd, cwd=str(SCRIPTS_DIR))
    if res.returncode != 0:
        t2 = TelemetryStore()
        t2.log("WARN", "orchestrator", f"{label} exited with code {res.returncode}")
        t2.flush()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run prescan or full filtered Romaro harvest.")
    parser.add_argument("--mode", choices=["prescan", "full"], default="full")
    parser.add_argument("--prescan-only", action="store_true", help="Alias for --mode prescan")
    parser.add_argument("--include-pdfs", action="store_true")
    args = parser.parse_args()

    mode = "prescan" if args.prescan_only else args.mode
    py = sys.executable
    telemetry = TelemetryStore()
    telemetry.set_overall("prescanning" if mode == "prescan" else "running")
    telemetry.flush()

    # Phase 0: Fast prescan across all sources so monitor.html displays exact totals & storage estimates immediately
    run_step("Prescan: Valve, Bungie & RealTimeRendering (MP Only)", [py, "yoink_studios_and_siggraph.py", "--source", "all", "--prescan"])
    run_step("Prescan: Archive.org", [py, "yoink_archive_org.py", "--collection", "all", "--prescan"])
    run_step("Prescan: GDC Vault /free", [py, "yoink_gdc_vault_free.py", "--prescan"])
    run_step("Prescan: GDC YouTube (@GDCFestivalofGaming)", [py, "yoink_gdc_youtube.py", "--scan-limit", "0", "--prescan"])
    run_step("Build Initial FTS5 & Game Catalog", [py, "build_romaro_index.py"])

    if mode == "prescan":
        telemetry = TelemetryStore()
        telemetry.set_overall("prescanned")
        telemetry.flush()
        return

    # Full filtered harvest
    run_step("Harvest: Valve & Bungie", [py, "yoink_studios_and_siggraph.py", "--source", "all"])
    run_step("Rebuild FTS5 Index", [py, "build_romaro_index.py"])

    arch_cmd = [py, "yoink_archive_org.py", "--collection", "all"]
    if args.include_pdfs:
        arch_cmd.append("--include-pdfs")
    run_step("Harvest: Archive.org (GD Mag + Proceedings + SIGGRAPH)", arch_cmd)
    run_step("Rebuild FTS5 Index", [py, "build_romaro_index.py"])

    run_step("Harvest: GDC Vault /free", [py, "yoink_gdc_vault_free.py"])
    run_step("Rebuild FTS5 Index", [py, "build_romaro_index.py"])

    run_step("Harvest: GDC YouTube (@GDCFestivalofGaming)", [py, "yoink_gdc_youtube.py", "--scan-limit", "0"])
    run_step("Final FTS5 & Game Catalog Rebuild", [py, "build_romaro_index.py"])

    telemetry = TelemetryStore()
    telemetry.set_overall("idle")
    telemetry.log("OK", "orchestrator", "Full filtered harvest & FTS5 index complete.")
    telemetry.flush()


if __name__ == "__main__":
    main()
