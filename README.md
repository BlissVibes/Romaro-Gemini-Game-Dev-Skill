# Romaro — Gemini / Antigravity Game Design & Multiplayer Balance Skill

**Romaro** (honoring John Romero) is a reusable game-design architecture skill and reference library for **Google Antigravity / Gemini** agents. It distills **13 Universal Laws**, **6 Synthesis Volumes**, **14 Game/Domain Dossiers**, and a **SIGGRAPH & GDC Master Catalog** (~194 indexed talks/papers) into an actionable `Flash -> Helium -> Neon -> Carbon` research-and-design pipeline, paired with optional offline **SQLite FTS5** vault harvesters and a live **Tailscale-ready** monitoring dashboard.

---

## Repository Structure

```text
Romaro-Gemini-Game-Dev-Skill/
├── SKILL.md                  # Core Antigravity skill definition & workflow
├── README.md
├── .gitignore
├── references/
│   ├── 00_LAWS_1_TO_6_ASYMMETRIC_BALANCE.md
│   ├── 01_LAWS_7_TO_8_ECONOMY_SNOWBALL_TOPOLOGY.md
│   ├── 02_LAW_9_TF2_ANTI_ITEM_CREEP.md
│   ├── 03_LAWS_10_TO_13_SIGGRAPH_ROMERO_GDC.md
│   ├── SIGGRAPH_GDC_ARCHIVE_MASTER_CATALOG.md
│   ├── dossiers/             # 14 deep-dive dossiers (LoL, Overwatch, Valorant, Deadlock, TF2, Titanfall 2, L4D, Mech Rodeo, etc.)
│   └── volumes/              # 6 assembled reference volumes
├── scripts/
│   └── query_romaro.py       # Offline SQLite FTS5 + per-game entity query CLI
└── vault-harvester/          # Optional Yoink-compliant offline corpus harvesters & monitor
    ├── monitor.html          # Fixed-layout live harvest & game catalog dashboard
    └── scripts/
        ├── build_romaro_index.py
        ├── game_entities.py
        ├── harvest_telemetry.py
        ├── query_romaro.py
        ├── romaro_monitor_server.py
        ├── run_full_harvest.py
        ├── yoink_archive_org.py
        ├── yoink_common.py
        ├── yoink_dev_blogs.py
        ├── yoink_game_ai_pro.py
        ├── yoink_gdc_vault_free.py
        ├── yoink_gdc_youtube.py
        ├── yoink_papers_swarms.py
        ├── yoink_postmortems_and_gdds.py
        ├── yoink_studios_and_siggraph.py
        └── yoink_youtube_channels.py
```

---

## Installing the Skill in Antigravity

Copy the root skill files (`SKILL.md`, `references/`, `scripts/`) into your local Antigravity skills directory:

```powershell
$dest = "$HOME\.gemini\config\skills\romaro"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Path .\SKILL.md, .\references, .\scripts -Destination $dest -Recurse -Force
```

Once installed, Antigravity automatically activates **Romaro** whenever you design, audit, balance, or troubleshoot game mechanics, classes, weapons, swarm AI, economies, maps, netcode, or multiplayer systems.

---

## Optional: Offline FTS5 Vault & Live Monitor

The `vault-harvester/` scripts let you build a local, citation-ready **SQLite FTS5** knowledge base (`romaro_fts.db`) from open-access sources (Valve & Bungie publications, *Game AI Pro* Vols 1–3, GDC Vault `/free` slides, GDC & dev YouTube transcripts with `[HH:MM:SS]` deep-links, *Game Developer* Magazine on Archive.org, netcode/studio blogs, and swarm/XPBD physics papers):

```powershell
cd .\vault-harvester\scripts
pip install requests beautifulsoup4 pypdf yt-dlp
python run_full_harvest.py --mode full
python build_romaro_index.py
```

Start the local monitor (also works over Tailscale with `tailscale serve --bg --yes --tcp=8770 tcp://127.0.0.1:8770`):

```powershell
python romaro_monitor_server.py --host 127.0.0.1 --port 8770
```

Query the offline vault by topic or game:

```powershell
python query_romaro.py "snapshot interpolation" --bucket dev_blogs --limit 5
python query_romaro.py --game "Team Fortress 2"
```
