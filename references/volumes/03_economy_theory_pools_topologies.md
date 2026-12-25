# Volume 3: Game Design Economy Theory, Community/Solo Pools & Map Topologies Reference

> **Companion Documents:** Volume 1 (`02_helium_assembled_design_doc.md` — Overwatch, Deadlock, League of Legends, Valorant) · Volume 2 (`02b_helium_assembled_action_asymmetric_objectives.md` — Titanfall 2, Pacific Rim, Gears of War 2/3, Left 4 Dead 1/2, Star Wars Battlefront, Battlefield)  
> **Scope & Provenance:** Synthesizes foundational game design literature (**Salen & Zimmerman**, **Adams & Dormans / Machinations**, **Ian Schreiber**), systems-dynamics math (**Lanchester's Square Law** & income compounding), verified multiplayer case studies (**Natural Selection 2**, **Company of Heroes**, **Star Wars Battlefront II**, **Heroes of the Storm**, **League of Legends**, **PlanetSide 2**), and spatial graph topologies (**Howling Abyss ARAM** vs. **Lattice / Ring + Central Core**). Generalized architectural patterns (e.g., voucher/priority draw gating, Ring + Core paired links) are explicitly flagged as design synthesis.

---

## 1. Executive Reference Matrix: Theory, Case Studies & Structural Controls

| Framework / Title | Core Problem Addressed | Primary Mechanism | Key Design Rule / Takeaway |
| :--- | :--- | :--- | :--- |
| **Salen & Zimmerman** (*Rules of Play*) | Match tension vs. premature loss of agency | **Homeostasis** (negative feedback) vs. **Morphogenesis** (positive feedback) | **Meaningful play** collapses if unchecked positive feedback mathematically decides the match in the opening minutes. |
| **Adams & Dormans** (*Game Mechanics* / Machinations) | Hidden compounding inside internal economies | Directed graphs: **Pools**, **Sources**, **Drains (Upkeep)**, **Converters** | **Upkeep** converts permanent static power into ongoing economic liability, stabilizing late-game blowup curves. |
| **Ian Schreiber** (*Game Balance Concepts*) | Distinguishing intended climax vs. unrecoverable blowout | **Mechanics** (static rules) vs. **Dynamics** (emergent time curves) | Positive feedback is *required* to end matches, but fails when **snowball velocity exceeds the intended climax window**. |
| **Natural Selection 2** | Shared pool collapse (**Tragedy of the Commons**) | Split **Team Resources (TR)** (Commander) + **Personal Resources (PR)** | Unpriced personal drop requests starve TR, stalling global tech (Phase Gates, Armories) if nozzles aren't defended. |
| **Company of Heroes** | Double-positive territory/army compounding | **Contiguous HQ supply chains** + **sliding Manpower upkeep** | Flipping one bottleneck cut-off sector zeroes upstream yield; wiping squads restores net income via lower upkeep. |
| **Star Wars Battlefront II** | **Rich-Get-Richer** elite slot monopoly | Individual **Battle Points (BP)** + **1/10th (10%) Hero BP throttle** | Earning 10 BP instead of 100 BP while piloting a Hero breaks infinite re-buy loops and forces slot turnover. |
| **Heroes of the Storm vs. League of Legends** | Team equality vs. individual carry snowballing | *HotS:* Shared team XP · *LoL:* Individual gold/XP + **Shut Down bounties** | *HotS* kills intra-team last-hit competition (one lagging soak drags all); *LoL* turns fed leads into target payouts. |
| **LoL Howling Abyss (ARAM)** | Macro noise & deathless snowballing | Single-lane bridge, no jungle/flanks, **no base recall healing** | Leading teams carry unspent gold at low HP against fresh, itemized respawners — self-correcting attrition tempo. |
| **PlanetSide 2** | Ghost-capping & dispersed non-committal skirmishes | Strict **Lattice supply graph** back to faction **Warpgate** | Replacing free-form Hex adjacency with Lattice links concentrates fights & makes **1-link cut-offs** strategically devastating. |

---

## 2. Formal Economy Theory: Feedback Loops & Snowball Simulation

### 2.1 Foundational Literature Frameworks
1. **Katie Salen & Eric Zimmerman — *Rules of Play: Game Design Fundamentals*:**
   * Games operate as **cybernetic systems** feeding state outputs back into future inputs.
   * **Homeostasis (Negative Feedback):** Pulls diverging states back toward equilibrium to keep competition tense and uncertain.
   * **Morphogenesis (Positive Feedback):** Accelerates divergence to drive matches toward a decisive climax and termination.
   * **Meaningful Play Criterion:** Decisions must be *discernible* and *integrated* into the final outcome; early mathematical lockouts strip agency long before the victory screen.
2. **Ernest Adams & Joris Dormans — *Game Mechanics: Advanced Game Design* (2012) & Machinations:**
   * Formalizes internal economies as tick-simulated directed graphs of **Pools** (stored resources), **Sources** (generators), **Drains** (sinks/upkeep), and **Converters** (resource transformation).
   * *Positive Loop (Amplifying/Destabilizing):* Pool contents feed a converter/source multiplier accelerating inflow into that same pool → exponential blowup or collapse if undamped.
   * *Negative Loop (Balancing/Stabilizing):* Drains or inflow throttles scale with pool size or lead magnitude → steady-state ceiling/equilibrium.
   * **Upkeep Drain:** Continuous recurring cost tied to asset/unit counts turns accumulated power into active economic drag.
3. **Ian Schreiber — *Game Balance Concepts*:**
   * Separates static authored **mechanics** from emergent time-series **dynamics**.
   * Tests minimal rule audits (capping reinvestment, altering payout curves, adding maintenance) so random/skill perturbations early on do not permanently lock out recovery or turn 80% of runtime into a blowout.

### 2.2 The Classic Double-Positive Loop & Lanchester Compounding
Territorial PvP/RTS/MOBA hybrids often chain **two positive feedback loops** together:

```text
  +---> [More Territory] ---> [Higher Resource Income Rate] ---+
  |                                                            |
  |     (Loop A: Economic Compounding)                         v
  |                                                  [Stronger / More Units]
  |                                                            |
  +--- [Easier Objective Captures & Map Control] <-------------+
        (Loop B: Lanchester Combat Dominance)
```

**Why Naive Simulations Blow Up Mathematically:**
1. **Compound Income Divergence:** With territory income rate $I = k \cdot T$, winning an early skirmish that flips $\Delta T$ territory gives team $A$ a gain of $+\Delta T$ and team $B$ a loss of $-\Delta T$, creating an immediate spread of:
   $$\Delta I = I_A - I_B = 2k\,\Delta T$$
2. **Lanchester Attrition Amplification:** Converting surplus income into combat power $P_A > P_B$ produces asymmetric combat losses. In ranged/focus-fire combat approaching **Lanchester's Square Law**, effective combat power scales closer to $N^2$ than $N$ — the stronger force takes *disproportionately fewer* losses per engagement.
3. **Positive-on-Positive Coupling:** Team $A$'s army survives and *accumulates* alongside rising income ($dP_A/dt \propto I_A - \text{losses}$), while team $B$ simultaneously loses income *and* pays higher replacement costs. Any small initial perturbation $\Delta T_0$ grows super-linearly until $B$ hits a death spiral ($I_B \approx 0$).

### 2.3 Five Proven Structural Dampeners
| Dampener | Mechanism | Reference Example | Misconfiguration Failure Mode |
| :--- | :--- | :--- | :--- |
| **1. Sliding Upkeep / Maintenance Drains** | Recurring income penalty scales with active army/asset footprint; losing units immediately rebounds net income. | *Company of Heroes* Manpower Upkeep (higher pop-cap = escalating drain/min). | Starts too low / ignores elites → bypassed; too high → punishes building an army. |
| **2. Supply-Line Overextension & Cut-Offs** | Territory yields income/spawns only via unbroken chain to HQ/Warpgate; expansion stretches defenses & exposes bottlenecks. | *Company of Heroes* sectors; *PlanetSide 2* Lattice links. | Flat symmetric maps without flanks/chokes → cut-offs unreachable behind frontline. |
| **3. Dynamic Comeback Bounties** | Leader's accumulated power raises payout awarded to trailing team on high-value eliminations. | *League of Legends* Shut Down gold bounties on kill streaks / farm leads. | Over-tuned → punishes efficient play ("int-to-reset" / excessive rubber-banding). |
| **4. Diminishing Marginal Yield & Earning Throttles** | Additional nodes, units, or hero uptime earn less net currency per action than baseline units. | *SWBF II* **1/10th (10%) BP** rate while piloting a Hero. | Unclear UI feedback → players feel arbitrarily throttled or confused. |
| **5. Orthogonal Victory Sinks** | Winning requires *spending* resources on non-combat victory progress instead of 100% permanent combat reinvestment. | Classic Eurogame / 4X victory-point sinks. | If military units must guard the sink, players still over-invest in combat first. |

---

## 3. Community Pool + Solo Pool Economies & Contribution Gating

Splitting economies into a **Community (Team) Pool** (shared infrastructure, commander drops, tech tiers, elite slots) and **Solo (Personal) Pools** (individual loadouts, upgrades, spawn vouchers) creates **two opposing failure modes**:

### 3.1 The Twin Failure Modes
1. **Tragedy of the Commons (Unpriced Shared Draw):** Costs are socialized while benefits are local. Impulsive or uncoordinated players burn shared funds on low-ROI personal requests/wasted spawns, starving strategic team tech/logistics.
2. **Rich-Get-Richer Starvation (Contribution Monopoly & Elite Hoarding):** Gating draws strictly via solo performance (rolling contribution % or pure kill points) lets the top 1–2 fraggers exceed thresholds first, buy elites, farm vastly higher kills, and permanently lock teammates out of the upper tier.

### 3.2 Comparative Multiplayer Case Studies
* ***Natural Selection 2* (TR vs. PR):** Marines split **Team Resources (TR)** (map Resource Nozzles → Commander spends on global tech, Phase Gates, Armories, equipment drops) from **Personal Resources (PR)** (individual gear). Constant personal weapon/ammo drop requests without defending Nozzles collapses TR and stalls macro tech (*Tragedy of the Commons*).
* ***Star Wars Battlefront II* (BP + 10% Hero Throttle):** Solo **Battle Points (BP)** purchase limited team-wide Heroes/Reinforcements. Unthrottled Heroes would easily farm enough BP to re-buy immediately on death (*Rich-Get-Richer slot hoarding*). DICE throttled active Hero BP gain to **10% (1/10th)** of trooper rates (e.g., **10 BP vs. 100 BP**), forcing Hero turnover.
* ***Company of Heroes* (Manpower / Munitions / Fuel + Sliding Upkeep):** Rather than splitting solo/team pools in 1v1, *CoH* taxes oversized armies via population-cap Manpower upkeep, stopping infinite passive scaling and giving wiped defenders instant income rebound.
* ***Heroes of the Storm* vs. *League of Legends*:**
  * *HotS* pools **team XP** — kills hyper-snowballing carries and intra-team last-hit competition, at the cost of visible team-wide drag when one teammate misses soak.
  * *LoL* keeps **individual gold/XP** (solo carry agency) and curbs runaway leads with **Shut Down bounties** converting a fed carry into a trailing-team objective payout.

### 3.3 Five Design Synthesis Fixes for Community + Solo Pools
1. **Draw Vouchers / Priority Queues + Active-Unit Caps:** Convert solo contribution into capped **Draw Vouchers / Queue Priority** (1–2 active charges), paired with **global active-unit caps** and **post-death cooldowns** on elite slots.
2. **Throttled Earning While Piloting Elites (*SWBF II* Rule):** Apply a steep contribution/BP throttle (**10%–25% rate**) during active use of pool-funded elites/vehicles to stop self-sustaining loops.
3. **Elite Upkeep / Decay Sinks:** Charge ongoing pool upkeep (or decaying fuel/ammo/timer) per active elite rather than one flat purchase—making elites temporary surges, not permanent snowballs.
4. **Support & Logistics Parity Weights:** Pure DPS/kill gating starves defenders, healers, engineers, and logistics runners. Weight **node capture, link defense, repair/resupply, and assists** on par with eliminations.
5. **Underdog Surge / Deficit Multipliers:** Apply mild negative-feedback boosts to trailing teams' community pool rate (or shorter elite cooldowns) so losing teams retain counter-elite budget.

---

## 4. Map Topologies: ARAM Crucible vs. Linked-Node / Ring + Central Core

| Dimension | **Howling Abyss ARAM** (*LoL*) | **PlanetSide 2 Lattice** | **Company of Heroes Sectors** | **Ring + Central Core** *(Design Synthesis)* |
| :--- | :--- | :--- | :--- | :--- |
| **Topology** | Single straight bridge; zero jungle, flanks, or side lanes | Strict graph of **Lattice links** back to faction **Warpgate** | Contiguous territory sectors chained back to **HQ** | Outer **Ring of peripheral nodes** linked to **Central Core** + paired edges |
| **Primary Intent** | Pure **combat-pacing & class-interaction crucible** | Eliminate **ghost-capping** & scattered Hex skirmishes | Tie economic income directly to **supply-line integrity** | Fuse ARAM-like focused frontlines with **surgical flank counter-play** |
| **Self-Correcting Mechanism** | **No base recall healing** → wounded leaders hold unspent gold vs. fresh itemized respawners; HP/mana/relics govern tempo | Severing **1 upstream link** cuts off downstream bases (loses standard spawn/redeploy, regional resources, alert credit) | Flipping **1 bottleneck cut-off sector** drops all upstream Manpower/Munitions/Fuel generation to zero/penalized | **Link severance** disables Central Core shields/offense devices/spawns without requiring a suicidal head-on push |
| **Leader vs. Trailer Risk** | Every cooldown spent has immediate territorial cost; no dodging bad fights via macro | Defenders must divert forces off fortified chokes to restore broken links | Outgunned player can economically strangle a stronger army without winning a head-on clash | Leader's perimeter stretches across outer Ring edges; trailing team uses **shorter internal lines** for local superiority |

```text
           [Ring Node N] -------- (Paired Link) -------- [Ring Node NE]
                 |                                             |
          (Supply Chain)                                (Paired Offense Link)
                 |                                             |
   [Ring Node W] +------> [[ CENTRAL CORE ]] <-----------------+
```

*Why Ring + Central Core Solves Both Failure Modes:*
1. **No Ghost-Capping Chaos:** Explicit Ring-to-Core links channel major fights along predictable contested lanes (unlike free-form open Hex maps).
2. **Surgical Anti-Entrenchment:** If the leader locks down the Central Core + a paired offense device, the trailing team can flank one lightly guarded outer **Ring link** to power it down—turning **map topology itself into a negative feedback loop**.

---

## 5. Actionable Economy & Topology Balance Checklist

1. **Audit Compounding Loops:** Trace every `Territory -> Resource -> Combat Power` path in a tick-based simulation (Machinations-style). Ensure zero paths yield unbounded exponential growth without a scaling drain.
2. **Separate Combat Engine from Win Condition:** Force teams to spend accumulated resources on victory progress or vulnerable objectives rather than purely compounding permanent combat stats.
3. **Couple Upkeep & Throttles to Power Footprint:** Apply sliding upkeep to large active forces (*CoH* model) and steep earning throttles to active elite/hero units (*SWBF II* **10%** model).
4. **Gate Community Draws with Vouchers + Caps, Not Raw Score:** Prevent both unpriced commons collapse (*NS2* TR drain) and top-2 fragger hoarding by awarding capped draw priority weighted across combat, support, and logistics.
5. **Embed Cut-Off Vulnerability into Map Graphs:** Connect high-value central objectives or offense devices to peripheral Ring/Lattice nodes so trailing teams always retain a surgical flank target to disable the leader's power multiplier.
