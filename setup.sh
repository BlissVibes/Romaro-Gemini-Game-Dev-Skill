#!/usr/bin/env bash
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")" && pwd)"

SKILL_DEST="$HOME/.gemini/config/skills/romaro"
mkdir -p "$SKILL_DEST"
cp -f "$REPO_ROOT/SKILL.md" "$SKILL_DEST/"
cp -rf "$REPO_ROOT/references" "$SKILL_DEST/"
cp -rf "$REPO_ROOT/scripts" "$SKILL_DEST/"
echo "[OK] Installed Romaro skill to $SKILL_DEST"

VENV_DIR="$REPO_ROOT/.venv"
if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi
"$VENV_DIR/bin/pip" install --upgrade pip
"$VENV_DIR/bin/pip" install -r "$REPO_ROOT/requirements.txt"

echo ""
echo "=== Romaro Setup Complete ==="
echo "1. Harvest docs:    cd vault-harvester/scripts && $VENV_DIR/bin/python run_full_harvest.py --mode full"
echo "2. Build FTS5:      $VENV_DIR/bin/python build_romaro_index.py"
echo "3. Build Vectors:   $VENV_DIR/bin/python romaro_rag.py --build-vectors"
echo "4. Start Web UI:    $VENV_DIR/bin/python romaro_monitor_server.py --host 127.0.0.1 --port 8770"
