$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

# 1. Install Romaro Skill into Antigravity / Gemini discovery root
$SkillDest = Join-Path $HOME ".gemini\config\skills\romaro"
New-Item -ItemType Directory -Force -Path $SkillDest | Out-Null
Copy-Item -Path (Join-Path $RepoRoot "SKILL.md") -Destination $SkillDest -Force
Copy-Item -Path (Join-Path $RepoRoot "references") -Destination $SkillDest -Recurse -Force
Copy-Item -Path (Join-Path $RepoRoot "scripts") -Destination $SkillDest -Recurse -Force
Write-Host "[OK] Installed Romaro skill to $SkillDest"

# 2. Create virtual environment & install dependencies
$VenvDir = Join-Path $RepoRoot ".venv"
if (-not (Test-Path $VenvDir)) {
    python -m venv $VenvDir
}
$Pip = Join-Path $VenvDir "Scripts\pip.exe"
$Py = Join-Path $VenvDir "Scripts\python.exe"
& $Pip install --upgrade pip
& $Pip install -r (Join-Path $RepoRoot "requirements.txt")

Write-Host ""
Write-Host "=== Romaro Setup Complete ===" -ForegroundColor Green
Write-Host "1. Harvest docs:    cd vault-harvester\scripts; $Py run_full_harvest.py --mode full"
Write-Host "2. Build FTS5:      $Py build_romaro_index.py"
Write-Host "3. Build Vectors:   $Py romaro_rag.py --build-vectors"
Write-Host "4. Start Web UI:    $Py romaro_monitor_server.py --host 127.0.0.1 --port 8770"
Write-Host "   (Then open http://127.0.0.1:8770/ and http://127.0.0.1:8770/chat)"
