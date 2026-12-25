# Game Design Reference Dossier: Star Wars Battlefront & Battlefield

> **Scope:** Objective chains, asymmetric/sector tug-of-war mechanics, reinforcement economies, and non-kill logistics scoring across *Star Wars Battlefront* (2015) / *Star Wars Battlefront II* (2017) and the *Battlefield* franchise (*Conquest*, *Breakthrough*, *Rush*).

---

## 1. Star Wars Battlefront: Asymmetric Objective Chains & Reinforcement Economy

### 1.1 Asymmetric Attack/Defend & Multi-Stage Objective Chains

Battlefront structures large-scale (40-player) modes around **phase shifts** that alternate between macro map control, timed vulnerability windows, and tight indoor choke-point assaults:

| Mode | Core Structure | Stage Progression & Objective Chain | Key Design Takeaway |
| :--- | :--- | :--- | :--- |
| **Walker Assault** *(SWBF 2015)* | Asymmetric timed escort / shield-break | 1. Defenders hold/activate **communication uplinks**.<br>2. Active uplinks queue **Y-Wing bomber** runs.<br>3. Bombers temporarily strip heavy armor shields from advancing Imperial AT-AT walkers, opening timed DPS windows before walkers reach the Rebel transport. | Separates *objective control* (holding uplinks) from *damage execution* (focusing fire on exposed walkers), preventing matches from turning into pure TDM. |
| **Galactic Assault** *(SWBF II 2017)* | Linear multi-stage chronological escalation | Shifts objective verbs per stage: picking up & firing **Ion Disruptors** at armored transports -> **hacking terminals** / **overriding security codes** -> **defending or destroying final interior core/map components**. | Escalates engagement scale from open vehicular lanes to infantry-dense interior chokepoints as stages advance. |
| **Capital Supremacy / Supremacy** *(SWBF II 2017)* | Hybrid sandbox + capital ship boarding loop | **Phase 1 (Ground):** Control Command Posts for ground supremacy.<br>**Phase 2 (Ship Boarding):** Attackers board enemy capital ship, hack **computer consoles** (unlocking access/blast doors), and plant/defend explosives or destroy the main **generator core**.<br>*Loopback:* Failure to destroy the core within the boarding window returns play to the ground phase. | Combines non-linear map control with high-stakes linear demolition; the bounce-back loop prevents a single lost phase from ending a competitive match prematurely. |

### 1.2 Battle Points (BP) Reinforcement Economy

*Star Wars Battlefront II* (2017) decouples **match-scoped spendable power** (Battle Points) from **persistent account progression** (XP/Score). BP resets completely every match.

- **Income Sources & Support Parity:**
  - **Objective Chunks:** High flat BP payouts for interacting with primary objectives (capturing Command Posts, activating terminals, picking up/firing Ion Disruptors) plus periodic passive BP ticks for defending objectives.
  - **Kill / Assist Equivalence:** Elimination assists award the **same base BP as a full kill** (100 BP in Galactic Assault), rewarding players who tag multiple targets and cooperate in firefights rather than punishing "kill steals."
  - **Support Class Auras:** Officers earn passive BP via *Battle Command* buffs and the *Officer's Presence* Star Card whenever nearby/buffed teammates deal damage or remain in aura range.
  - **Economic Star Cards:** Cards such as *Bounty Hunter* apply a percentage multiplier across all BP gains to accelerate early-match reinforcement access.
- **The 2x Survival Multiplier:**
  - Earning **1,000 cumulative Score in a single life** as a standard trooper activates a **2x Battle Points multiplier** for the remainder of that life (e.g., a 500 BP objective action yields 1,000 BP).
  - *Design Effect:* Incentivizes staying alive and stacking objective play rather than reckless trading, without distorting the underlying match scoreboard (since the 2x multiplier boosts BP currency, not leaderboard score).
- **Tiered Spend Ladder & Anti-Snowball Throttling:**
  - **Entry Vehicles / Speeders (~200+ BP):** Low-cost force multipliers usable to farm additional score early.
  - **Special Reinforcements (1,000–2,000 BP):** Aerials, Enforcers (e.g., Clone Commandos, B2 Super Battle Droids), and Infiltrators bridge the gap between troopers and heroes.
  - **Heroes & Villains (4,000 BP standard):** High-impact power assets.
  - **Hero BP Penalty Economy:** While playing as a Hero, BP generation rate is heavily throttled (often reduced to ~1/10th of standard trooper generation) while regular scoreboard tracking remains normal. This prevents a top player from chaining back-to-back Heroes indefinitely and ensures support/objective troopers rotate into power roles.

---

## 2. Battlefield: Sector Tug-of-War & Logistics Scoring

### 2.1 King-of-the-Hill & Sector Tug-of-War Mechanics

*Battlefield* separates **non-linear sandbox territory control** (*Conquest*) from **linear sector-based fronts** (*Breakthrough* and *Rush*):

| Feature | Conquest | Breakthrough | Rush |
| :--- | :--- | :--- | :--- |
| **Topology** | Open sandbox with fixed lettered flags (A, B, C, D...) | Sequential linear sectors with 1 or more linked capture zones | Sequential linear sectors with 2 destroyable **M-COM stations** |
| **Capture / Objective Rule** | Stand inside zone boundary; capture speed scales with player count (up to a cap). Opposing presence **contests** & freezes progress. | Attackers must capture **all** zones in the active sector to force defender retreat. | Attackers arm M-COM explosives and defend a countdown timer; defenders can defuse. |
| **Win / Attrition Mechanic** | Majority flag control triggers **ticket bleed** on enemy reinforcements. | Attackers share a limited ticket pool; capturing a sector replenishes/advances play, locking old zones out-of-bounds. | Attackers spend limited respawn tickets (unrevived deaths drain pool); defenders have infinite respawns but fall back each sector. |
| **Spawn Control & Anti-Spawn-Camp** | Broad spawn graph (HQ, any owned flag, squadmates). Non-linear front allows **back-capping** rear flags to pull enemy forces off chokepoints. | Dynamic frontline spawns (attacker mobile spawns/transports/squads vs. defender backline spawns). Falling sectors permanently shift map boundaries forward, resetting trapped frontlines. | Attacker spawns push forward per destroyed sector; defenders retreat deeper, forcing rapid micro-flips from breach (smoke/push) to defense (guard armed M-COM). |

**Key Structural Patterns:**
- **Contested Freeze State:** Requiring clear spatial superiority (or wiping defenders inside the boundary) forces close-quarters clearing rather than allowing stealth progress while outnumbered.
- **Anti-Stalemate Valve (Back-Capping vs. Sector Resets):** *Conquest* solves center-map meatgrinders through multi-directional flank captures that split defender attention; *Breakthrough* and *Rush* solve prolonged base-camping by collapsing conquered sectors and shifting out-of-bounds lines forward.

### 2.2 Support, Recon & Engineer Logistics Scoring

*Battlefield* enables dedicated non-fragger roles to compete directly at the top of the **scoreboard** through continuous micro-payouts and milestone **Ribbons**:

1. **Support (Resupply & Suppression):**
   - **Ammo Distribution:** Deploying ammo crates or throwing ammo pouches grants score points every time a teammate reloads or resupplies from your gear.
   - **Suppression Assists:** Sustained LMG fire near enemies degrades enemy combat effectiveness and awards **Suppression Assists** (score bonuses) when teammates eliminate suppressed targets.
2. **Engineer (Vehicle Sustain):**
   - **Repair Tool Ticks:** Repairing friendly tanks, transports, and aircraft—especially **under active fire**—generates continuous score ticks while directly extending team armor superiority on objectives.
3. **Recon (Intel Network):**
   - **Spot Assists:** Manual spotting and recon gadgets (e.g., Motion Sensors, T-UGS) highlight enemy positions and award **Spot Assists** whenever teammates score eliminations on spotted targets.
4. **Ribbons & Scoreboard Parity:**
   - Hitting thresholds of support actions during a match triggers mid-match **Ribbons** (e.g., *Wingman/Loyalty* for squad revives/resupplies, *Mechanic* for repairs, *Intel* for spotting), awarding bonus XP and assignment progress.
   - Combined with objective capture/defense ticks, these assist loops allow Support, Engineer, and Recon specialists to match or exceed high-K/D players on the match scoreboard.

---

## 3. Synthesis: Reusable Design Principles

1. **Decouple Objective Activation from Damage Execution:** Modes like *Walker Assault* and *Capital Supremacy* force teams to win territory/consoles to expose a boss target or core, ensuring kills only matter when leveraged into objective states.
2. **Pay Equal or Greater Currency for Assists & Logistics:** Awarding full kill-equivalent BP for elimination assists (SWBF II) and continuous tick scoring for repairs/resupply/spotting (*Battlefield*) turns non-combatants into economic engines for their team.
3. **Reward Survival Streaks in Economy, Throttle Snowballs at the Top Tier:** SWBF II's *1,000-score 2x BP multiplier* rewards smart trooper survival, while the *Hero BP generation penalty* prevents runaway monopoly over apex units.
4. **Break Stalemates with Topological Valves:** Either give players back-capping routes + multi-node spawns (*Conquest*) or enforce hard boundary/sector resets upon capture (*Breakthrough* / *Rush* / *Supremacy*).
