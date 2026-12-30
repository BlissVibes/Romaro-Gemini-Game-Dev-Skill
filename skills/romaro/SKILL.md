---
name: romaro
description: "Romaro: Mandatory game mechanics, asymmetric balance, economy, swarm AI, level topology, netcode/feel, and multiplayer systems router backed by offline GDC/SIGGRAPH RAG vault. Activate whenever designing, auditing, or balancing game systems."
---

# Romaro — Game Mechanics, Balance & Systems Architecture Router

**Romaro** is a cross-project game systems engineering and balance advisor built on **13 Universal Laws**, **6 curated multi-game design volumes**, a **~194-talk SIGGRAPH & GDC Master Catalog**, and a **living, expandable dossier library** backed by the offline vault at `X:\Romaro Database - Game Design Docs`.

Never design or balance game systems from gut instinct alone. Follow the **Multi-Model Pipeline** and **5-Step Consultation & Living-Library Protocol** on every invocation.

---

## Execution Modes (Match Depth to Task — Zero Accuracy Loss)

- **Full 4-Tier Pipeline (`Flash -> Helium -> Neon -> Carbon`):** Use for major game-system design, full balance audits, new economies/classes, or multi-game synthesis:
  1. **`Flash`** (`Model: "flash"`): Fast parallel research — query `romaro-rag` / `romaro_fts.db`, external sister games, GDC/SIGGRAPH archives, and live patches/exploits.
  2. **`Helium`** (`Model: "Gemini Helium (Medium)"`): Assemble raw cross-game mechanics, stats, equations, and failure-mode case studies into structured tables without losing concrete numbers.
  3. **`Neon`** (`Model: "Gemini Neon (Medium)"`): Interpret universal systems laws, run *Machinations* / *Lanchester* feedback-loop & snowball audits, and apply 13-Law + TF2 Anti-Creep gates.
  4. **`Carbon`** (`Model: "Gemini Carbon (Medium)"` or `"Gemini Carbon (High)"`): Deeply interpret Romaro's laws, volumes, and Neon's audit into concrete, tailored game mechanics, balance math, counter-valves, and GDD architecture.
- **Focused Direct Mode (Single-Agent + `romaro-rag`):** Use for focused single-mechanic questions, parameter tuning, quick GDD checks, or single-game vault lookups — call `romaro-rag` MCP (`romaro_hybrid_search` / `romaro_game_catalog`) directly and read only the targeted `./references/` section. Still enforce Primary-Source URL & Timestamp Citations, external sister-game checks when vault coverage is thin, and the 13-Law audit gates.

---

## Offline Vault Integration (`X:\Romaro Database - Game Design Docs`)

- **Primary Offline Corpus:** `X:\Romaro Database - Game Design Docs` stores bulk downloaded primary sources (`01_GDC_YouTube_Transcripts\`, `02_SIGGRAPH_RealTimeRendering_SelfShadow\`, `03_Studio_Publications_Valve_Bungie\`, `04_GDC_Vault_Free_Slides\`, `05_ArchiveOrg_GDMag_Proceedings_SIGGRAPH\`) alongside a mirror of Romaro's core canon (`00_Romaro_Core_Canon\`).
- **Vault-First Progressive-Read Rule:** Prefer `romaro-rag` MCP (`romaro_hybrid_search` / `romaro_game_catalog`) or targeted grep over reading large 30–50 KB `./references/` files whole unless a full-document audit is explicitly needed. Pass `full_neighbors=True` only when a hit needs wider surrounding transcript/PDF lines.
- **Search Before Web-Scraping:** Whenever `X:\Romaro Database - Game Design Docs\index\romaro_fts.db` exists, query it first in `<50 ms` via `romaro-rag` MCP or:
  ```powershell
  python "C:\Users\Mark\.gemini\config\skills\romaro\scripts\query_romaro.py" "<fts5 query>" --limit 8
  ```
- **Per-Game Educational Material Lookup (MANDATORY First Check):** Whenever the user asks about a specific game or series (e.g., *Batman: Arkham*, *Halo*, *Overwatch*, *Deadlock*), immediately pull every GDC talk, *Game Developer* Magazine article/postmortem, SIGGRAPH paper, and studio publication in the vault for that game:
  ```powershell
  python "C:\Users\Mark\.gemini\config\skills\romaro\scripts\query_romaro.py" --game "<game or series name>" --limit 20
  ```
  Run `--list-games` anytime to see all indexed games and doc counts.
- **Primary-Source URL & Timestamp Citation Rule:** Whenever Romaro cites a GDC YouTube talk, PDF paper, or slide deck from the vault, **always** include the talk title, source URL (`Source:`), and the exact `[HH:MM:SS]` timestamp deep-link (`https://www.youtube.com/watch?v=<id>&t=<sec>s`, printed as `Cite:` by `query_romaro.py`) or `[Page N]` / `[Slide N]` locator so the user can jump straight to the exact moment in the video or document.
- **Storage Split:** Bulk raw PDFs, slide decks, and full video transcripts live on `X:\Romaro Database - Game Design Docs\`; concise, curated game/topic Markdown dossiers live in `C:\Users\Mark\.gemini\config\skills\romaro\references\dossiers\`.

---

## Mandatory 5-Step Consultation & Living-Library Protocol

### Step 1 — Load Relevant Internal Laws & Volumes First (Progressive Disclosure)
Query `romaro-rag` MCP or grep/read **only** the Laws and Volumes matching the current design problem from the Reference Map below — do not bulk-load unrelated or 30–50 KB files whole unless a full-document audit is needed.

### Step 2 — Check the ~194-Talk SIGGRAPH & GDC Master Catalog & Offline Vault
Consult `./references/SIGGRAPH_GDC_ARCHIVE_MASTER_CATALOG.md` to identify verified SIGGRAPH papers, GDC Vault talks, and studio engineering publications covering the exact mechanic. Check `X:\Romaro Database - Game Design Docs` first if indexed; otherwise pull primary material from the indexed open archives (`archive.org`, `advances.realtimerendering.com`, `kesen.realtimerendering.com`, `blog.selfshadow.com/publications/`, `valvesoftware.com/en/publications`, Bungie/Activision/Guerrilla/Riot tech hubs, and GDC Free Vault / YouTube).

### Step 3 — MANDATORY External Sister-Game Investigation
**Never stop at what is already cached in `./references/`.** For every substantive design, balance, or troubleshooting task, actively investigate **2–4 additional real-world games (multiplayer or single-player) or GDC/SIGGRAPH postmortems** via `search_web` (or parallel `flash` subagents) that share the user's exact mechanic. Specifically examine:
- How the mechanic played out in **real player simulations, live metas, and edge-case exploits**;
- What **patches, structural reworks, or competitive banlists** were required to fix it;
- What **concrete numbers, cooldowns, caps, or geometric constraints** stabilized it.

### Step 4 — Expand Romaro's Living Library
Whenever Step 2 or Step 3 uncovers substantive new game analyses, postmortems, or verified SIGGRAPH/GDC talk details not yet captured in `./references/`, persist a clean, structured Markdown dossier to:
`C:\Users\Mark\.gemini\config\skills\romaro\references\dossiers\<topic_slug>.md`
so Romaro's permanent institutional knowledge grows across every project.

### Step 5 — Deeply Interpret via Carbon & Run the 13-Law + Anti-Creep Audit
Use **Carbon** to translate the gathered laws, sister-game evidence, and simulation constraints into concrete, game-specific mechanics and balance parameters—audited against the **7 Non-Negotiable Red-Flag Gates** below.

---

## Reference Map (Progressive Disclosure Directory)

### Core Universal Laws (Start Here)
- **Laws 1–6 — Asymmetric Class Balance, Power Budgets, Dual-Scale Geometry, Anti-Bunker, Telegraphs & Objectives:**  
  [00_LAWS_1_TO_6_ASYMMETRIC_BALANCE.md](./references/00_LAWS_1_TO_6_ASYMMETRIC_BALANCE.md)
- **Laws 7–8 — Damped Territorial Compounding, Dual-Pool Economies, Lanchester Snowball Audit & Staged Crucible Rollout:**  
  [01_LAWS_7_TO_8_ECONOMY_SNOWBALL_TOPOLOGY.md](./references/01_LAWS_7_TO_8_ECONOMY_SNOWBALL_TOPOLOGY.md)
- **Law 9 — Loadout Slot Integrity, TF2 Item-Creep Postmortem & 5-Question Banlist Litmus Test:**  
  [02_LAW_9_TF2_ANTI_ITEM_CREEP.md](./references/02_LAW_9_TF2_ANTI_ITEM_CREEP.md)
- **Laws 10–13 — Orthogonal Unit Differentiation, Swarm AI, SIGGRAPH Readability, Threat Audio, Zero-Voice Ping, 4-Bracket Balance, Netcode & Lenticular Design:**  
  [03_LAWS_10_TO_13_SIGGRAPH_ROMERO_GDC.md](./references/03_LAWS_10_TO_13_SIGGRAPH_ROMERO_GDC.md)
- **In-Game Live Debug & Balance Lab Standard (6-Tab Sectioned Tuners, Per-Attack Floating Damage Numbers, 5s DPS):**  
  [04_IN_GAME_DEBUG_BALANCE_LAB_STANDARD.md](./references/04_IN_GAME_DEBUG_BALANCE_LAB_STANDARD.md)
- **Roblox Platform Defaults (Open Cloud Autopublish Pipeline, PS5 Remote Play Mobile Touch Controls & Standard R15 Avatar Presets):**  
  [05_ROBLOX_PLATFORM_DEFAULTS_STANDARD.md](./references/05_ROBLOX_PLATFORM_DEFAULTS_STANDARD.md)
- **Live Tailscale Asset & Turnaround Review Board Standard (2D Concepts + 3D GLB Models + Playblasts + Hardware Telemetry):**  
  [06_LIVE_ASSET_REVIEW_SITE_STANDARD.md](./references/06_LIVE_ASSET_REVIEW_SITE_STANDARD.md)

### Master SIGGRAPH & GDC Archive Directory
- **~194 Verified SIGGRAPH & GDC Talks + Open Archive Retrieval Guide** (`archive.org` *Game Developer Magazine* 1994–2013, CGDC/GDC Proceedings, SIGGRAPH Course Notes, `advances.realtimerendering.com`, `selfshadow`, `kesen.realtimerendering.com`, studio archives, GDC Free Vault/YouTube):  
  [SIGGRAPH_GDC_ARCHIVE_MASTER_CATALOG.md](./references/SIGGRAPH_GDC_ARCHIVE_MASTER_CATALOG.md)

### Curated Reference Volumes
- **Vol 1 — Hero Shooters, MOBAs & Tac-Shooters** (*Overwatch, Deadlock, League of Legends, Valorant*):  
  [01_hero_moba_tac_shooters.md](./references/volumes/01_hero_moba_tac_shooters.md)
- **Vol 2 — Mechs, Cover Weapons, Asymmetric Versus & Objective Economies** (*Titanfall 2, Pacific Rim, Gears 2/3, L4D 1/2, Battlefront, Battlefield*):  
  [02_mechs_weapons_versus_objectives.md](./references/volumes/02_mechs_weapons_versus_objectives.md)
- **Vol 3 — Economy Theory, Community/Solo Pools & Map Topologies** (*Machinations, Rules of Play, Schreiber, Lanchester, NS2, CoH, SWBF II, HotS, ARAM, PlanetSide 2*):  
  [03_economy_theory_pools_topologies.md](./references/volumes/03_economy_theory_pools_topologies.md)
- **Vol 4 — Team Fortress 2 2007 Architecture & Unlockable Item-Creep Banlists:**  
  [04_team_fortress_2_item_creep.md](./references/volumes/04_team_fortress_2_item_creep.md)
- **Vol 5 — SIGGRAPH Rendering/Swarms, Romero & Single-Player Combat, Netcode, Threat Audio & Systemic Meta-Design** (*TF2 SIGGRAPH, Boids/Crowds/ORCA, Booth L4D Director, DOOM/Quake, DOOM Eternal, Halo, Sekiro/AC6, DMC, HL2/Kishōtenketsu, OW Netcode/Threat Audio, Swink, Garfield, Rosewater*):  
  [05_siggraph_romero_singleplayer_netcode_audio.md](./references/volumes/05_siggraph_romero_singleplayer_netcode_audio.md)
- **Vol 6 — Multiplayer Coordination, Co-op Interdependence, Surface/Destruction Economies & Multi-Bracket Live Balance** (*Apex Ping, DRG, Helldivers 2, Sea of Thieves, Splatoon, R6 Siege, CS/CoD/Halo Spawns, Riot 4-Bracket Balance, HotS/OW Scoreboards*):  
  [06_gdc_multiplayer_social_and_live_balance.md](./references/volumes/06_gdc_multiplayer_social_and_live_balance.md)
- **Living Dossier Directory (Expandable):** `./references/dossiers/`

---

## Quick-Routing by Problem Domain

| If the Task Involves... | Load First | Key Laws |
| :--- | :--- | :--- |
| **Classes, Roles, Power Budgets, Counterplay** | `00_LAWS_1_TO_6`, `02_LAW_9`, Vol 1 & Vol 4 | Laws 1, 9, 13 |
| **Loadout Slots, Weapons, Gadgets, Item Unlocks** | `02_LAW_9`, `00_LAWS_1_TO_6`, Vol 2 & Vol 4 | Laws 1, 4, 5, 9 |
| **Economies, Shared Pools, Territory Snowballs** | `01_LAWS_7_TO_8`, Vol 2 & Vol 3 | Laws 2, 6, 7, 8 |
| **Maps, Dual-Scale Geometry, Spawns, ARAM vs. Ring** | `00_LAWS_1_TO_6`, `01_LAWS_7_TO_8`, Vol 2, 3, 5, 6 | Laws 3, 6, 7, 8, 10, 12 |
| **Enemies, Bosses, AI Swarms (50–200), Pacing** | `03_LAWS_10_TO_13`, Vol 2 & Vol 5 | Laws 4, 5, 10 |
| **Rendering Readability, Telegraphs, Feel, Audio, Netcode** | `03_LAWS_10_TO_13`, Master Catalog, Vol 5 | Laws 5, 11, 13 |
| **Ping/Comms, Co-op UX, Scoreboards, Live Balance** | `03_LAWS_10_TO_13`, `04_IN_GAME_DEBUG_BALANCE_LAB_STANDARD`, Vol 6 | Laws 2, 12 |
| **Roblox Builds, Standard Avatars, Autopublish & Touch Controls** | `05_ROBLOX_PLATFORM_DEFAULTS_STANDARD` | Laws 15, 16, 17 |
| **Concept Art, Turnarounds, 3D GLB/Playblast Review & Feedback Boards** | `06_LIVE_ASSET_REVIEW_SITE_STANDARD` | Law 18 |
| **3D Mesh Retopology, Poly Budgets, AI-Gen Optimization & Rigging Prep** | **`donatello` (`donny3d`) skill** + **`instant-meshes` MCP** | Laws 11, 17 |

---

## Mandatory Audit Checklist (Run Before Every Output)

Verify every proposed mechanic, class, item, map, or economy against these **7 Non-Negotiable Red-Flag Gates**:
1. **Masked Weaknesses & Color-Pie Violation (Laws 1, 9, 13):** Does any specialist or single loadout slot passively erase its own intended weakness or hard counter (*Razorback / DDS / Short Circuit / Chamber* failure)?
2. **Bunker Death-Spiral & Clear-Time Bloat (Laws 4, 9, 12):** Can deployables, shields, or heals stack to 100% uptime, remote-repair risk-free (*Wrangler + Rescue Ranger*), or push team utility clear-time into a *Siege* 20-second stall?
3. **Double-Positive Lanchester Snowball & Pool Traps (Laws 2, 7, 8):** Does territory compound directly into combat power without a 1-link cut-off, orthogonal victory sink, upkeep drain, or ~10% elite draw throttle? Does `%` math shrink teammates' draw caps?
4. **Off-Camera / Tokenless Swarm Deaths (Law 10):** Can 50–200 swarm agents conga-line, overlap, or initiate attacks outside the player's camera frustum / finite Attack Token pool?
5. **Visual & Audio Masking (Law 11):** Does lighting/cosmetic noise break `< 0.5s` silhouette reads, or does loud friendly gunfire bury lethal enemy flank/charge audio without Threat-Level dynamic ducking?
6. **Netcode & Agency Friction (Laws 9, 11, 13):** Are clutch escapes eaten by Favor-the-Shooter without Defensive Escape Overrides or a 150–200 ms rewind clamp? Do ranged hard stuns/hitscan snares strip movement agency?
7. **Solo-Queue Comms & Fun-vs-Optimal Misalignment (Laws 12, 13):** Does teamwork require voice chat instead of a 1-button contextual ping + shared rewards? Is passive camping higher-EV than kinetic play (*Rosewater Lesson #13*)?

8. **Live Sectioned Rapid-Tuning Debug Lab & Preset Logging (Law 14):** Does every playable prototype or crucible ship a collapsible, **6-tab sectioned-off** in-game **Debug Lab** exposing every granular parameter the designer/player might need — **(1) Arena & Lighting**, **(2) Movement & Recharge Timers**, **(3) Attacks & Exact Damage Numbers** (+ per-attack floating damage numbers), **(4) Camera & Device Feel**, **(5) Rules, Sandbox & AI**, and **(6) Presets & Console Logger** (`Save Full Preset & Log`, `Reset Tab`, `Reset All`)?
9. **Roblox Autopublish Pipeline (Law 15):** Does every Roblox project ship `.roblox-publish.json`, `scripts/publish.ps1`, and `.gitignore` wired to `C:\Users\Mark\.gemini\config\skills\romaro\scripts\roblox_autopublish.py`, and auto-publish after verified edits once `universeId`/`placeId` and API key are configured (unless user opts out)?
10. **PS5 Remote Play Mobile Touch Default (Law 16):** Does any real-time 3D movement + action Roblox game include the PS5 Remote Play floating-stick + DualSense IAS `UIButton` overlay (with `PreferredInput == Touch` pass-through in `isPointerOverPanels()`), or did we ask the user early if the genre is hybrid/ambiguous or they stated they are targeting mobile?
11. **Roblox Standard Avatar Presets, Cosmetics Carryover & Custom Rigged Mech PBR (Law 17):** Do humanoid players, teammates, heroes, and NPCs use standard Roblox **R15 `Humanoid`** character rigs (`CreateHumanoidModelFromDescriptionAsync` / `GetHumanoidDescriptionFromUserIdAsync`) with classic square blocky default proportions, preserving player cosmetics? For custom rigged mechs/vehicles, are cockpits left empty at 1:1 R15 harness scale and exported as deform-only FBX + rigid bone-grouped meshes + 2K UV-baked `SurfaceAppearance` PBR maps (zero texture sliding)?
12. **Live 2D + 3D + Playblast Asset Review Board (Law 18):** When generating 2D concepts/turnarounds, Blender renders, `.glb` 3D assets, or `.mp4` EEVEE animation playblasts, is `templates/review_site/` (or `templates/review_board/`) deployed on a free Tailscale-accessible port at default `max-w-7xl` 3-column scale with `gallery_manifest.json` (`"type": "model"` / `"type": "video"`), `render_queue.json` updates, and triple-redundant `review_notes.json` persistence?

---

- **3D Mesh Retopology & Performance Budget Default (`instant-meshes` -> `donatello`):** When optimizing AI-generated (`TRELLIS.2` / `Hunyuan3D-2mv`), sculpted, or scanned meshes for **game-ready silhouettes, deformation/rigging, or platform triangle budgets** (e.g., Roblox/mobile/swarm units), route through the **`donatello` (`donny3d`)** skill and **`instant-meshes` MCP** for curvature-aligned quad-dominant retopology, then bake high-poly detail into Normal/PBR maps (`SurfaceAppearance` / glTF). Use Blender `Decimate` only for static background props / far LODs; never run `instant-meshes` on clean procedural/CAD hard-surface kits or use `Voxel Remesh` as final game topology.
- **Playable Prototype & Platform Specs:** Full 6-tab Debug Lab spec lives in [04_IN_GAME_DEBUG_BALANCE_LAB_STANDARD.md](./references/04_IN_GAME_DEBUG_BALANCE_LAB_STANDARD.md); full Roblox autopublish, PS5 Remote Play touch, and R15 avatar defaults live in [05_ROBLOX_PLATFORM_DEFAULTS_STANDARD.md](./references/05_ROBLOX_PLATFORM_DEFAULTS_STANDARD.md).

**Output Standard:** Always deliver (1) concrete numeric/structural parameters, (2) explicit counter-valves for every power spike, (3) an isolated crucible playtest gate before macro rollout, (4) any newly persisted dossier path under `./references/dossiers/`, (5) a live **Rapid-Tuning Debug Lab** in any playable prototype, (6) for Roblox projects, autopublish wiring + PS5 touch default + standard blocky R15 avatar presets & cosmetics carryover, and (7) for visual/3D asset workflows, the Law 18 live Tailscale review board.
