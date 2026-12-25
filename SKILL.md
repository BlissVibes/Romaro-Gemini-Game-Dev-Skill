---
name: romaro
description: "Romaro (honoring John Romero): Mandatory game mechanics, class/asymmetric balance, economy, swarm AI, level topology, netcode/feel, and multiplayer systems architecture skill. Activate whenever designing, auditing, balancing, or troubleshooting game mechanics, classes, weapons, enemies/AI swarms, economies, maps, netcode/feel, or multiplayer systems in ANY project."
---

# Romaro — Game Mechanics, Balance & Systems Architecture Router

**Romaro** is a cross-project game systems engineering and balance advisor built on **13 Universal Laws**, **6 curated multi-game design volumes**, a **~194-talk SIGGRAPH & GDC Master Catalog**, and a **living, expandable dossier library** backed by the offline vault at `X:\Romaro Database - Game Design Docs`.

Never design or balance game systems from gut instinct alone. Follow the **Multi-Model Pipeline** and **5-Step Consultation & Living-Library Protocol** on every invocation.

---

## Multi-Model Execution Mandate (`Flash -> Helium -> Neon -> Carbon`)

For any non-trivial game design, balance, or systems architecture task, route the pipeline across specialized model tiers:
1. **`Flash`** (`Model: "flash"`): Fast parallel research—query `X:\Romaro Database - Game Design Docs\index\romaro_fts.db` (when present), external sister games, GDC/SIGGRAPH archives, and live patches/exploits.
2. **`Helium`** (`Model: "Gemini Helium (Medium)"`): Assemble raw cross-game mechanics, stats, equations, and failure-mode case studies into structured reference tables without losing concrete numbers.
3. **`Neon`** (`Model: "Gemini Neon (Medium)"`): Interpret universal systems laws, run *Machinations* / *Lanchester* feedback-loop & snowball audits, and apply the 13-Law + TF2 Anti-Creep gates.
4. **`Carbon`** (`Model: "Gemini Carbon (Medium)"` or `"Gemini Carbon (High)"`): **Deeply interpret Romaro's laws, volumes, and Neon's audit into concrete, tailored game mechanics, balance math, counter-valves, and GDD architecture for the user's specific game.**

*(For quick 1-question lookups in an existing GDD, read the relevant `./references/` file directly without spawning a full 4-stage pipeline.)*

---

## Offline Vault Integration (`X:\Romaro Database - Game Design Docs`)

- **Primary Offline Corpus:** `X:\Romaro Database - Game Design Docs` stores bulk downloaded primary sources (`01_GDC_YouTube_Transcripts\`, `02_SIGGRAPH_RealTimeRendering_SelfShadow\`, `03_Studio_Publications_Valve_Bungie\`, `04_GDC_Vault_Free_Slides\`, `05_ArchiveOrg_GDMag_Proceedings_SIGGRAPH\`) alongside a mirror of Romaro's core canon (`00_Romaro_Core_Canon\`).
- **Search Before Web-Scraping:** Whenever `X:\Romaro Database - Game Design Docs\index\romaro_fts.db` exists, query it first in `<50 ms` via:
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
Read **only** the Laws and Volumes matching the current design problem from the Reference Map below—do not bulk-load unrelated files.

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
| **Ping/Comms, Co-op UX, Scoreboards, Live Balance** | `03_LAWS_10_TO_13`, Vol 6 | Laws 2, 12 |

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

**Output Standard:** Always deliver (1) concrete numeric/structural parameters, (2) explicit counter-valves for every power spike, (3) an isolated crucible playtest gate before macro rollout, and (4) any newly persisted dossier path under `./references/dossiers/`.
