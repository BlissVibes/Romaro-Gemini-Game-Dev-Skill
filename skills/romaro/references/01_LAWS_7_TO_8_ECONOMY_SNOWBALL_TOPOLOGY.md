# Stage 3 (Part II): Economy Simulation Audit & Spatial Topology Laws (Laws 7 & 8)

> **Pipeline Stage:** Stage 3 (`Neon` — Systems Interpreter) · Companion to `03_neon_interpretation.md` (Laws 1–6)  
> **Theoretical & Empirical Basis:** Volume 3 (`02c_helium_game_design_theory_and_economies.md`) — Salen & Zimmerman (*Homeostasis vs. Morphogenesis*), Adams & Dormans (*Machinations*), Ian Schreiber (*Mechanics vs. Dynamics*), **Lanchester's Square Law**, *Natural Selection 2*, *Company of Heroes*, *Star Wars Battlefront II*, *Heroes of the Storm*, *League of Legends (Howling Abyss ARAM)*, and *PlanetSide 2*.  
> **Purpose:** Formal simulation audit of the designer's three proposed macro systems—(1) Adjacent Linked-Node Offense/Harvesting Devices on a Hexagon/Octagon Ring + Central Core, (2) Dual Community/Solo Pools with Rolling Contribution % Draw Caps, and (3) Staged ARAM-Bridge → Ring+Core Map Rollout—identifying hidden mathematical failure modes and locking in exact structural counter-valves.

---

## Executive Audit Verdict

| Proposed System | Core Design Merit | Hidden Simulation Trap (If Left Raw) | Mandatory Structural Valve |
| :--- | :--- | :--- | :--- |
| **1. Adjacent Ring Nodes → Offense/Harvesting Device** | Creates immediate territorial payoff, clear focal points, and strategic adjacency value on a Ring + Core graph. | **Double-Positive Loop (`Nodes → Harvester → Pool → Elites → More Nodes`)** compounded by **Lanchester's Square Law** produces unrecoverable early blowouts. | **1-Link Cut-Off** (flip either node OR kill physical Harvester to sever); **Orthogonal Victory/EMP Sink** split; **Runner supply-line overextension**; **sliding upkeep + active-unit caps**. |
| **2. Dual Pool (Community + Solo) + Rolling % Draw Cap** | Brilliantly solves **Tragedy of the Commons** (*NS2*/Foxhole griefers/AFKs draining shared team funds). | **3 Traps:** (a) Intra-team elite-unit feedback lock; (b) Zero-sum `%` math shrinking good teammates' caps when 1 player pops off; (c) Inter-team Harvester-to-Elite snowball. | **~10% (1/10th) Elite Draw-Credit Throttle** (*SWBF II* rule); **Personal Milestone Vouchers or 25%–30% Hard Share Cap** (non-zero-sum); **Upkeep + Shutdown Bounties + Underdog Surge**. |
| **3. Staged Map Rollout (ARAM 3-Level Bridge → Ring + Core)** | Scientifically sound isolation of micro combat mechanics from macro rotation variables. | Attempting to tune TTK, 3-slot Runner loadouts, Vulture lunges, and 1.5s flares *simultaneously* with Ring rotations masks root causes. | **Phase 1 ARAM 3-Level Crucible** locks micro balance under zero macro noise → **Phase 2 Ring + Radial Core** layers territory, Harvesters, and flank cut-offs on top of proven combat math. |

---

## Audit 1 & Law 7 — Damped Territorial Compounding (Adjacent Linked-Node Harvesters on a Ring + Central Core)

### 1.1 Diagnosing the Double-Positive Feedback Loop
In the proposed Hexagon/Octagon Ring + Central Core topology, capturing **two adjacent ring nodes** spawns an **Offense/Harvesting Device** that accelerates point inflow into a pool used to deploy stronger combat units. Modeled as an **Adams & Dormans Machinations graph**, this creates a textbook **Double-Positive (Morphogenetic) Feedback Loop**:

```text
  +---> [Capture 2 Adjacent Ring Nodes] ---> [Spawn Harvester / Offense Device]
  |                                                        |
  |   (Loop B: Lanchester Combat Dominance)                v  (Loop A: Economic Compounding)
  |                                          [Accelerated Point Inflow -> Pool]
  |                                                        |
  +--- [Capture 3rd & 4th Nodes Easier] <--- [Deploy Stronger / More Units]
```

**Why This Blows Up in Tick-Based Simulations:**
1. **Immediate $2\times$ Income Spread:** If each base node yields $k$ points/sec and a paired Harvester adds a bonus $h$, flipping one contested node to complete a pair does not merely add $+k$; it swings the net economic differential between Team A and Team B by $\Delta I = 2k + h$.
2. **Lanchester's Square Law Amplification:** When Team A converts $\Delta I$ into superior combat units (e.g., heavier APUs/mechs or higher uptime), ranged focus-fire combat approaches **Lanchester's Square Law** (effective combat power $\propto N^2$). Team A does not just win the next skirmish—it wins while taking *disproportionately fewer losses*, allowing its elite units to survive and stack alongside the next Harvester payout.
3. **Salen & Zimmerman Meaningful-Play Collapse:** Once Team A holds 3 adjacent nodes (potentially spawning *two* linked Harvesters) plus surviving elites, Team B's recovery probability drops near zero long before the victory screen. Per **Ian Schreiber**, positive feedback is required to end a match, but when *snowball velocity exceeds the intended climax window*, 70% of match runtime becomes dead-man-walking attrition.

### 1.2 Four Structural Counter-Valves (Turning Snowball into Tug-of-War)
To keep adjacent linked Harvesters thrilling *without* letting the first linked pair decide the match, the Ring + Core topology must embed four hard negative-feedback (homeostatic) dampeners:

1. **Fragile 1-Link Cut-Off & Physical Destructibility (*Company of Heroes* / *PlanetSide 2* Rule):**
   * A Harvester requires **both** adjacent Ring nodes *and* its own physical chassis to remain intact.
   * Severing **either** outer node (via a surgical 2-player flank) OR destroying the physical Harvester immediately drops its output to zero—forcing the leading team to defend a *widening three-point triangle* (Node A + Node B + Harvester) instead of deathballing one lane.
   * **Topology as Negative Feedback:** The leading team's defensive perimeter stretches around the outer Ring, while the trailing team operates on **shorter internal radial lines** through the Central Core walkways to achieve local numerical superiority at one exposed link.
2. **Orthogonal Victory / EMP Charge Sink (Decoupling Win Condition from Combat Reinvestment):**
   * Never route 100% of Harvester output into the combat-unit purchasing pool.
   * Split Harvester yield: e.g., **50%–65% routes into an Orthogonal Victory/EMP Charge Sink** (advancing the match clock/core vulnerability), while only **35%–50% feeds the combat pool** (or require players to *actively spend* harvested points on EMP/Core charges *instead* of buying extra elites). This guarantees that leading teams progress toward **ending the match cleanly** rather than infinitely compounding military dominance.
3. **Supply-Line Overextension Tax (Ammo Runners & Logistics Geometry):**
   * Expanding from 2 nodes to 3–4 outer Ring nodes increases physical travel distance from Home Base / Core staging areas for **Ammo Runners, Engineers, and resupply logistics**.
   * Forward Harvesters and stretched APUs consume ammo and repairs faster than long supply lines can safely deliver—creating exposed **Law 5 extraction/interception corridors** where trailing flankers can starve forward elites without winning a head-on fight.
4. **Sliding Upkeep Drain & Active-Unit Caps (*Company of Heroes* Rule):**
   * Tie a **sliding Upkeep Drain** (points/sec deducted from pool inflow) to the team's active elite/heavy-unit footprint and active Harvester count, paired with hard **active-unit caps** per tier.
   * *Homeostatic Effect:* When a leading team has maxed elites on the field, net pool accumulation slows dramatically; when a trailing team loses units, its upkeep immediately drops to zero, giving it a sharp **income rebound** to fund a counter-push.

> **Law 7 (Damped Territorial Compounding):** *Every territory-to-economy multiplier (such as an adjacent-node Harvester) must be structurally fragile to a single-link flank cut-off, route a majority of its marginal yield into an orthogonal victory sink rather than pure combat reinvestment, and incur scaling upkeep/supply-line drag as the controlled perimeter expands.*

---

## Audit 2 & Law 8 (Part A) — Dual Pool Economies & Rolling Contribution % Draw Caps

### 2.1 What the Designer's Proposed Rule Brilliantly Solves
The designer proposes splitting resources into a **Community Pool** (shared team power) and **Solo Pools**, governed by a rule: *"you cannot draw more than a certain amount from the Community Pool based on your percentage of overall kills, heals, repairs, reloads, etc. in the last few minutes, rewarding top performers."*

* **Solved Problem — The Tragedy of the Commons:** In *Natural Selection 2* (Marine Team Resources) and *Foxhole*, unpriced shared pools suffer chronic collapse when impulsive, low-impact, or griefing players spam personal drops/vehicles and bankrupt the team's macro budget.
* **Solved Problem — Support/Logistics Inclusion:** By explicitly weighting **heals, repairs, and reloads** alongside kills in the rolling multi-minute window, the designer avoids the classic FPS trap of locking logistics players out of elite slots (aligning directly with **Law 2**).

### 2.2 Three Subtle Simulation Traps (If Left Raw) & Exact Mathematical Fixes

If implemented purely as `PlayerDrawCap = CommunityPool × (PlayerRecentContribution / TeamRecentContribution)`, tick-based simulation immediately exposes **three severe failure modes**:

#### Trap A: Intra-Team Rich-Get-Richer Starvation (The Elite Feedback Lock)
* **The Math:** Suppose Player A earns 30% of team contribution as a baseline Runner over minutes 2–5 and draws an elite APU/Omega unit from the Community Pool. Because an elite unit has 3× the firepower/durability of a Runner, Player A now generates **45%–55% of team kills/damage** during minutes 5–8. When the elite unit eventually dies, Player A's rolling contribution % is *even higher* than before—letting Player A immediately re-buy the next elite slot while starving mid-pack teammates permanently.
* **Empirical Proof:** This is the exact failure *Star Wars Battlefront II* encountered before DICE throttled active Heroes.
* **Mandatory Fix (The *SWBF II* Elite Throttle + Slot Cooldown):**
  1. **Zero or 10% Draw-Credit Throttle While Piloting Elites:** While actively piloting a Community-Pool-funded elite unit, the player's **Community Draw Contribution accrual is throttled to 0%–10%** (their *scoreboard XP* remains 100% normal so performance still feels great, but they cannot farm future Community Pool draw rights using a Community-funded weapon).
  2. **Post-Death Elite Cooldown:** Impose a 45–90 second personal cooldown on re-drawing the same elite tier after death, guaranteeing slot rotation to other high-contributing teammates.

#### Trap B: The Zero-Sum Percentage Math Trap
* **The Math:** Team percentages always sum to **100%** ($\sum p_i = 1$). Suppose a 6-player team normally averages ~16.6% contribution each, and drawing a Tier-2 unit requires a 15% draw cap. If Player A has a legendary 2-minute streak (say, 40% of team stats), the remaining 5 teammates must divide only 60% (averaging **12% each**). Even though Players B, C, and D played *above* their normal baseline (hitting every heal, reload, and repair), Player A's outlier pop-off **mathematically shrinks everyone else's draw cap**, creating hidden resentment against teammates who perform *too* well.
* **Mandatory Fix (Non-Zero-Sum Milestone Vouchers OR Soft-Capped Share Ceilings):**
  * **Option 1 (Recommended — Rolling Personal Milestone Vouchers):** Replace relative `% of team` with **absolute rolling personal contribution thresholds** (e.g., *earning $X$ combined kill/assist/heal/repair/reload points in the last 3 minutes unlocks 1 Tier-2 Draw Voucher; $2X$ unlocks 1 Tier-3 Voucher*, capped at 1–2 held vouchers). Teammates can never shrink each other's eligibility; everyone who plays well earns draw access while AFKs/griefers stay at 0 vouchers.
  * **Option 2 (If Keeping `%` Math — Hard Individual Share Ceiling):** Cap any single player's rolling draw share at **25%–30% maximum** of the Community Pool, with any surplus above 30% automatically redistributed evenly across active non-AFK teammates (plus a minimum floor of ~10% for anyone above an anti-AFK activity threshold).

#### Trap C: Inter-Team Compounding Snowball
* **The Math:** Even if *intra-team* distribution is perfectly fair, if Team A's Harvesters fill Team A's Community Pool 2× faster than Team B's, Team A's entire roster deploys elites twice as often—triggering the **Lanchester Square Law** blowout diagnosed in Audit 1.
* **Mandatory Fix (3-Layer Inter-Team Homeostasis):**
  1. **Sliding Upkeep Drain (*CoH*):** Active elites continuously drain Team A's Community Pool inflow.
  2. **Shutdown Bounties (*LoL* / *Deadlock*):** Destroying a Community-funded elite unit or Harvester awards a flat **bounty injection** directly into Team B's Community Pool + Solo killer/assister pools—turning Team A's elites into high-value comeback piñatas.
  3. **Underdog Deficit Surge:** When Team B trails in total node-control or Victory/EMP progress beyond a threshold (e.g., >25% behind), apply a mild **1.15×–1.25× baseline Community Pool drip** (and slightly faster elite respawn timers) so Team B never loses the economic capacity to field counter-elites.

---

## Audit 3 & Law 8 (Part B) — Staged Map Strategy (ARAM 3-Level Bridge Crucible → Ring + Core)

### 3.1 Validating the Two-Stage Map Rollout via Systems Dynamics
The designer's decision to build and tune an **ARAM-style 3-Level Single-Bridge Crucible** *first*—before introducing the **Hexagon/Octagon Ring + Radial Core Walkways**—is not just pragmatic scoping; it is **rigorous experimental control** grounded in Ian Schreiber's *Mechanics vs. Dynamics* separation and Riot's *Howling Abyss* design lessons.

**Why Tuning Micro Combat Inside a Ring Map Fails:**
In a multi-node Ring + Core map, every combat outcome is confounded by **6 macro noise variables**:
1. Asymmetric player counts at each skirmish (3v2, 4v1 flanks).
2. Harvester income differentials skewing loadout/elite availability.
3. Rotation travel times masking true ability cooldown cadence.
4. Uneven ammo/health states from prior off-screen fights.
5. Spawn-distance asymmetry across outer vs. inner nodes.
6. Split-pushing bypassing bad class matchups entirely.

If a Vulture lunge feels oppressive or a 3-slot Runner loadout feels weak on a Ring map, designers cannot tell whether the root cause is **TTK math (Law 1/5)**, **vertical geometry (Law 3)**, or **macro Harvester snowballing (Law 7)**.

### 3.2 What the ARAM 3-Level Bridge Crucible Isolates and Proves
By collapsing macro rotation into a **single 3-level vertical bridge** (Street/Mech deck + Porous Interior/Catwalk deck + Rooftop/Overhang deck), Phase 1 creates a high-frequency laboratory that stress-tests Laws 1–5 cleanly:
1. **Pure TTK & 3-Slot Runner Loadout Parity:** Constant forced 4v4 / 5v5 / 6v6 contact generates 5×–10× more combat interactions per minute than a large Ring map, exposing broken weapon envelopes, ammo bottlenecks, and unmasked specialist weaknesses (*Law 1*) immediately.
2. **Vertical 3-Tier "Swiss Cheese" Validation:** Testing the 3-level bridge proves whether fragile Runners can safely navigate interior/vertical bypass strata without dying to heavy-unit splash (*Law 3*) before replicating those architectural dimensions across 6–8 Ring modules.
3. **Micro-Commitment Telegraph Calibration:** **Vulture lunges** and **1.5-second lethal flares** (*Law 5*) are tested under maximum visual/audio density. If a 1.5s flare or lunge cue is readable and counterable in the chaos of a 3-level ARAM bridge, it is guaranteed to be readable on a wider Ring map.
4. **Self-Correcting Attrition Tempo (*Howling Abyss* Property):** Because players cannot trivially recall to base for free full heals, winning skirmishers carry unspent points at low HP against fresh, freshly-resupplied respawners—giving designers a clean, self-correcting loop to test **Dual Pool draw cadence** and **anti-bunker Siege Breakers** (*Law 4*) before turning on Harvester macro-snowballing.

**Transition Gate (Phase 1 → Phase 2):** Only when TTK, 3-slot Runner viability, Vulture lunge counterplay, 1.5s flare readability, and 3-level bridge sightlines reach statistical equilibrium in the ARAM Crucible should the team unlock **Phase 2 (Hexagon/Octagon Ring + Radial Core Walkways)**—where *only* Law 6/7/8 macro variables (adjacent-node Harvesters, 1-link cut-offs, supply-line lengths, and sliding upkeep) are newly introduced and tuned.

> **Law 8 (Anti-Commons, Anti-Monopoly Dual Economics & Staged Crucible Validation):** *Gate shared team pools using non-zero-sum rolling personal contribution vouchers (or hard-capped shares ≤30%) paired with a ≤10% elite draw-credit throttle and inter-team shutdown/upkeep dampeners. Always validate micro combat, telegraphs, and 3-tier verticality inside a zero-macro-noise ARAM crucible before activating multi-node territorial economies.*

---

## Stage 4 (Carbon) Ready-to-Implement Parameter Specification

| System Lever | Recommended Starting Parameter | Simulation Purpose |
| :--- | :--- | :--- |
| **Harvester Output Split** | **60% Victory/EMP Charge Sink** / **40% Combat Pool** | Prevents 100% reinvestment into Lanchester combat snowball (Law 7) |
| **Harvester Cut-Off Rule** | Flip **either** adjacent node **OR** destroy Harvester chassis = **0% output** | Gives trailing team surgical 1-link flank counterplay on shorter internal lines |
| **Community Pool Draw Gate** | **Rolling 3-min Personal Milestone Vouchers** (max 2 held) *or* **25%–30% hard cap/player** | Kills Tragedy of the Commons *without* zero-sum `%` shrinkage against good teammates |
| **Active Elite Draw Throttle** | **0%–10% Community Draw credit** while piloting elite (+ **60s post-death tier CD**) | Breaks intra-team Rich-Get-Richer elite hoarding (*SWBF II* rule) |
| **Contribution Parity Weights** | **Elimination = Assist = 1.0×**; Heal/Repair/Reload/Node ticks tuned to equal top-fragger rate | Guarantees Logistics/Support Runners earn equal elite/voucher velocity (Law 2) |
| **Inter-Team Homeostasis** | **Sliding Upkeep** per active elite/Harvester + **Shutdown Bounty** on elite kill + **1.2× Underdog Drip** at >25% deficit | Caps Lanchester blowout velocity while preserving decisive climax window |
| **Map Rollout Gate** | **Phase 1:** ARAM 3-Level Bridge (lock TTK, 3-slot loadouts, Vulture lunge, 1.5s flares) → **Phase 2:** Ring + Radial Core | Separates micro combat math from macro Harvester/rotation dynamics |
