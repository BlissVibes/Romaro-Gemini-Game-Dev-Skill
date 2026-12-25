# Game Design Theory, Economy Simulation, Shared-vs-Solo Pools, and Map Topologies

> **Scope & Provenance Note:** This dossier synthesizes foundational game design literature (*Rules of Play*, *Game Mechanics: Advanced Game Design* / Machinations, *Game Balance Concepts*), systems-dynamics math for internal economies, and verified multiplayer case studies (*Natural Selection 2*, *Company of Heroes*, *Star Wars Battlefront II*, *Heroes of the Storm*, *League of Legends*, and *PlanetSide 2*). Where generalized architectural patterns (e.g., voucher/priority draw gating or Ring + Central Core topologies) extend beyond specific cited titles, they are explicitly framed as design synthesis.

---

## 1. Positive vs. Negative Feedback Loops & Snowball Simulation Theory

### 1.1 Core Literature Frameworks

#### Katie Salen & Eric Zimmerman — *Rules of Play: Game Design Fundamentals*
* **Cybernetic Systems & Feedback:** Games operate as cybernetic systems that process state information and route outputs back into future inputs.
* **Homeostasis vs. Morphogenesis:**
  * **Homeostasis (Negative Feedback):** Mechanisms that counteract state divergence, pulling the game back toward equilibrium to keep competition tense and uncertain.
  * **Morphogenesis (Positive Feedback):** Mechanisms that drive structural escalation and rapid divergence, propelling a match toward a climax and definitive end state.
* **Meaningful Play:** Salen & Zimmerman's central criterion is that player choices must remain *meaningful* (discernible and integrated into the larger outcome). If an unchecked positive feedback loop decides the match mathematically in the opening minutes, subsequent decisions lose agency—destroying meaningful play even before the win screen triggers.

#### Ernest Adams & Joris Dormans — *Game Mechanics: Advanced Game Design* (2012) & Machinations
* **Internal Economy Grammar:** Machinations formalizes game economies as directed graphs of **Pools** (stored resources), **Sources** (generators), **Drains** (sinks/upkeep), and **Converters** (transforming one resource into another), simulated over discrete execution ticks.
* **Feedback Identification in Simulation:**
  * **Positive Feedback Loop (Amplifying / Destabilizing):** A pool's contents feed a converter or source multiplier that accelerates inflow into the same pool. Left undamped, simulation curves exhibit exponential blowup or total collapse.
  * **Negative Feedback Loop (Balancing / Stabilizing):** Outflow drains or inflow throttles scale proportionally with pool size or lead magnitude, pulling the system toward a steady-state ceiling or equilibrium.
* **Upkeep as a Structural Drain:** Dormans highlights **upkeep** (continuous recurring costs tied to asset/unit counts) as a primary negative-feedback drain in Machinations models—converting static permanent power into ongoing economic liability.

#### Ian Schreiber — *Game Balance Concepts*
* **Mechanics vs. Dynamics:** Designers author *mechanics* (static rules, costs, formulas), while players experience *dynamics* (emergent trajectories over time). Feedback loops are dynamic behaviors emerging from rule interactions.
* **Intentional vs. Unintended Snowballing:** Not all positive feedback is an error—games like *Monopoly* or RTS matches need positive feedback to terminate rather than stalemate forever. The design failure occurs when **snowball velocity exceeds the match's intended climax window**, turning 80% of match runtime into an unrecoverable blowout.
* **Rule-Level Audits:** Schreiber's methodology tests minimal rule variations (e.g., capping reinvestment, altering payout curves, or adding maintenance) to verify that early random or skill perturbations do not permanently lock out recovery.

---

### 1.2 The Classic Double-Positive Loop: `Territory -> Resource Accelerator -> Stronger Units -> More Territory`

In territorial PvP/RTS/MOBA hybrids, naive economies couple spatial control directly to combat scaling through **two chained positive feedback loops**:

```text
  +---> [More Territory] ---> [Higher Resource Income Rate] ---+
  |                                                            |
  |     (Loop A: Economic Compounding)                         v
  |                                                  [Stronger / More Units]
  |                                                            |
  +--- [Easier Objective Captures & Map Control] <-------------+
        (Loop B: Lanchester Combat Dominance)
```

#### Why Naive Simulations Snowball Mathematically
1. **Compound Income Divergence:** Suppose team $A$ holds territory $T_A$ and team $B$ holds $T_B$, with income rate $I = k \cdot T$. An early skirmish victory shifts territory by $+\Delta T$ to $A$ and $-\Delta T$ to $B$, creating an immediate income spread of $2k \Delta T$.
2. **Lanchester Attrition Amplification:** When $A$ converts that surplus into combat power $P_A > P_B$, combat engagements resolve asymmetrically: the stronger force suffers *fewer* proportional losses (approaching Lanchester's Square Law in ranged/focus-fire combat, where effective combat power scales closer to $N^2$ than $N$).
3. **Positive-on-Positive Coupling:** Because $A$ loses fewer units while taking more territory, $A$'s army survives and *accumulates* alongside rising income ($dP_A/dt \propto I_A - \text{losses}$), while $B$ suffers shrinking income *and* higher replacement costs. Any small initial perturbation $\Delta T_0$ therefore grows super-linearly until $B$ hits a death spiral ($I_B \approx 0$).

---

### 1.3 Proven Structural Dampeners

To preserve rewarding territorial progression without triggering inevitable early blowouts, game economies deploy five primary structural dampeners:

| Dampener | Mechanism | Reference Example | Trade-off / Failure Mode if Misconfigured |
| :--- | :--- | :--- | :--- |
| **1. Sliding Upkeep / Maintenance Drains** | Recurring income penalty scales with active army/asset footprint. Losing units reduces upkeep and immediately rebounds net income. | *Company of Heroes* Manpower Upkeep (higher pop-cap imposes escalating per-minute Manpower drain; wiping squads restores net income). | If upkeep starts too low or ignores high-tier units, elites bypass the drain; if too high, players feel punished for building an army. |
| **2. Supply-Line Overextension & Cut-Offs** | Territory yields income/spawns only while connected via an unbroken chain to the HQ/Warpgate; expanding stretches perimeter defenses and exposes upstream bottlenecks. | *Company of Heroes* sector chains; *PlanetSide 2* Lattice links. | In symmetric flat maps with no choke/flank routes, cut-offs become impossible to reach behind a stronger frontline. |
| **3. Dynamic Comeback Bounties** | The leader's accumulated power increases the payout awarded to the trailing team upon eliminating high-value targets. | *League of Legends* Shut Down gold bounties on kill streaks / farm leads. | Over-tuned bounties can punish efficient play ("int-to-reset" or excessive rubber-banding where early play feels pointless). |
| **4. Diminishing Marginal Yield & Earning Throttles** | Additional nodes, units, or hero uptime earn less net currency per action than baseline units. | *Star Wars Battlefront II* 1/10th (10%) Battle Point gain while playing a Hero. | If applied to core income without clear UI feedback, players feel confused or artificially throttled. |
| **5. Orthogonal Victory Sinks (Consuming the Lead)** | Winning requires *spending* accumulated resources on non-combat victory progress rather than reinvesting 100% into permanent combat stats. | Classic Eurogame/4X victory-point sinks (converting economic engine output into score rather than military hardware). | If combat units are still required to protect the victory sink, players may still over-invest in military before converting. |

---

## 2. Community Pool + Solo Pool Economies & Contribution Gating

Team multiplayer games frequently split economies into a **Community (Team) Pool** (funding shared infrastructure, commander drops, tech tiers, or elite slots) and **Solo (Personal) Pools** (funding individual loadouts, upgrades, or spawn vouchers). Balancing this split requires navigating two opposite failure modes.

### 2.1 The Twin Failure Modes

1. **Tragedy of the Commons (Unpriced Shared Draw):**
   * *Mechanism:* Individual players draw from a shared team pool whose costs are socialized while benefits are felt locally.
   * *Failure:* Weak, impulsive, or uncoordinated players burn shared resources on low-ROI personal requests or wasted elite spawns, starving the team of strategic infrastructure (tech buildings, spawns, logistics) and dragging down high-impact players.
2. **Rich-Get-Richer Starvation (Contribution Monopoly & Elite Hoarding):**
   * *Mechanism:* To stop weak players from wasting the pool, designers gate draws using solo performance (e.g., rolling contribution percentage caps or pure kill-based point accumulation).
   * *Failure:* The top 1–2 fraggers exceed the contribution threshold early, buy elite units/weapons, use those elites to generate vastly higher kills/damage, and permanently lock teammates out of the upper tier—while the winning team's top players monopolize elite spawns and snowball the lobby.

---

### 2.2 Multiplayer Case Studies

* ***Natural Selection 2* (Split Team Resources + Personal Resources):**
  * Marines split income into **Team Resources (TR)** (generated by map Resource Nozzles, spent by the Commander on global tech, Phase Gates, Armories, and equipment drops) and **Personal Resources (PR)** (earned individually to buy personal gear).
  * *Economic Lesson:* Because TR is pooled under the Commander while individual Marines request expensive weapon/ammo drops, *NS2* exhibits classic **Tragedy of the Commons** pressure: if players demand constant personal drops without defending Resource Nozzles, TR collapses and critical macro tech stalls.
* ***Star Wars Battlefront II* (Battle Points + 1/10th Hero Throttle):**
  * Players earn individual **Battle Points (BP)** for kills and objectives to purchase limited team-wide Hero/Reinforcement slots.
  * *Economic Lesson:* Because Heroes far outgun standard troopers, an unthrottled Hero would effortlessly farm enough BP to immediately re-buy a Hero upon death—creating **Rich-Get-Richer slot hoarding**. DICE solved this by throttling a Hero's BP gain to **10% (1/10th)** of normal trooper rates (e.g., 10 BP instead of 100 BP for equivalent actions), forcing Hero turnover so other players in the lobby can cycle into power slots.
* ***Company of Heroes* (Shared Tactical Economy + Sliding Upkeep):**
  * Uses Manpower, Munitions, and Fuel tied to territory control, paired with **sliding Manpower upkeep** tied to population cap.
  * *Economic Lesson:* Rather than splitting solo vs. team pools in 1v1, *CoH* regulates spending efficiency dynamically—an oversized elite army taxes the player's own Manpower baseline, preventing infinite passive scaling and giving wiped opponents an immediate income rebound.
* ***Heroes of the Storm* vs. *League of Legends* (Shared Team XP vs. Individual Economy + Bounties):**
  * *HotS* pools XP across the whole team so everyone levels together—eliminating individual carry hyper-snowballing and intra-team last-hit competition, though making a single lagging teammate's missed soak visibly drag down team power spikes.
  * *LoL* uses individual gold/XP (allowing solo carry agency) but counters runaway individual leads with dynamic **Shut Down bounties**, transforming a fed carry's statistical lead into an objective payout for the trailing team.

---

### 2.3 Proven Design Fixes for Community + Solo Pools

To eliminate both **Tragedy of the Commons** and **Rich-Get-Richer Starvation** simultaneously:

1. **Draw Vouchers / Priority Queues + Active-Unit Caps (Decouple Eligibility from Monopoly):**
   * Instead of letting high contributors spend infinitely from the community pool, convert solo contribution into **Draw Vouchers** or **Queue Priority** capped at 1–2 active charges, paired with **global active-unit caps** and **post-death cooldowns** on elite slots.
2. **Throttled Earning While Piloting Elites (The *Battlefront II* Rule):**
   * Apply a severe income/contribution throttle (e.g., 10%–25% rate) while a player is actively using an elite asset or vehicle funded by the pool, preventing self-sustaining elite loops.
3. **Elite Upkeep / Decay Sinks:**
   * Charge ongoing pool upkeep (or decaying fuel/ammo/timer) per active elite unit rather than a flat one-time purchase cost. Elite assets become temporary tactical surges rather than permanent snowball fixtures.
4. **Support & Logistics Parity Weights:**
   * Pure DPS/kill-based contribution metrics systematically starve defenders, healers, engineers, and logistics runners—creating role abandonment and rich-get-richer fragger monopolies. Contribution gating must weight **node capture, link defense, repair/resupply, and assists** on par with eliminations.
5. **Underdog Surge / Deficit Multipliers:**
   * Apply mild negative-feedback multipliers to the trailing team's community pool generation (or reduced elite cooldowns when trailing in territory), ensuring the losing team retains enough elite-counter budget to contest objectives rather than facing uncontested enemy elites.

---

## 3. ARAM Single-Lane Crucible vs. Ring + Central Core & Linked-Node Topologies

### 3.1 Why ARAM (*Howling Abyss*) Works as a Combat-Pacing & Class Crucible

*League of Legends'* **Howling Abyss (ARAM)** strips out 3-lane macro rotation, neutral jungle camps, side-lane split-pushing, and base recall healing in order to function as a pure **combat-pacing and class-interaction crucible**:

* **Elimination of Macro Noise:** With zero lateral flank routes or off-lane PvE recovery, players cannot dodge unfavorable skirmishes by rotating to an empty lane or farming safe jungle camps. Every cooldown spent has immediate territorial consequence.
* **Forced Front-to-Back & Engage Geometry:** The narrow single-lane bridge forces teams to operate as cohesive formations (frontline tanks zoning, backline carries spacing, divers/assassins looking for hard-engage windows). Class archetypes interact constantly rather than resolving in isolated 1v1 duels.
* **Attrition & Resource Pacing Without Recall:** Because players cannot recall to heal or spend gold until death, **HP, mana/ammo, and periodic lane health relics** govern tempo. Leading teams accumulate unspent gold (creating a natural vulnerability window where wounded survivors hold unspent resources against freshly respawned, itemized defenders), preventing infinite deathless steamrolls.

---

### 3.2 Ring + Central Core & Adjacent Linked-Node Topologies

Where ARAM uses **physical geometry** (a single bridge) to force constant head-on conflict, large-scale tactical maps use **logical graph topology**—such as a **Ring of peripheral nodes surrounding a Central Core** connected by explicit supply links—to balance focused frontlines with surgical counter-play.

#### Real-World Linked-Node Implementations
* ***PlanetSide 2* (Lattice System & Cut-Off Mechanics):**
  * Replaced an earlier free-form Hex adjacency system (which suffered from "ghost-capping" empty bases and dispersed, non-committal skirmishes) with a strict **Lattice graph**.
  * Every base must trace an unbroken path of Lattice links back to the faction's **Warpgate**.
  * **Effect of Severing One Link:** Capturing a single upstream node **cuts off** downstream territories/facilities. Cut-off bases immediately lose standard spawn/reinforcement-redeploy options, cease contributing regional resources, and stop counting toward alert territory metrics—forcing defenders to divert forces to restore the link rather than camping a fortified choke.
* ***Company of Heroes* (Contiguous Sector Supply Chains):**
  * Map sectors (Manpower, Munitions, Fuel) must maintain an unbroken contiguous territory chain back to the player's **HQ sector**.
  * **Effect of Severing One Link:** Flanking and flipping a single bottleneck "cut-off" sector instantly drops all upstream sectors' resource generation to zero (or a heavily penalized state), allowing an outgunned player to economically strangle a stronger opponent without winning a direct head-on army clash.

#### Strategic Architecture of Ring + Central Core with Paired-Node Links

```text
           [Ring Node N] -------- (Paired Link) -------- [Ring Node NE]
                 |                                             |
          (Supply Chain)                                (Paired Offense Link)
                 |                                             |
   [Ring Node W] +------> [[ CENTRAL CORE ]] <-----------------+
```

In a **Ring + Central Core** topology where major Central Core capabilities (e.g., shields, artillery/offense devices, super-spawns, or victory-rate multipliers) depend on **adjacent linked Ring nodes**:

1. **Directed Frontlines Without Stalemate:** Unlike free-form open maps (which devolve into scattered ghost-capping), explicit Ring-to-Core links channel major engagements along predictable contested lanes—preserving ARAM-like clarity of where fights happen.
2. **Surgical Counter-Play via Link Severance:** If a winning team seizes the Central Core and powers a paired offense device, a losing team is **not forced into a suicidal head-on assault** against entrenched defenders. Instead, a small squad can flank along the outer Ring to sever **one prerequisite link**.
3. **Asymmetric Risk on the Leader:** Holding the Central Core + Ring extensions stretches the leader's defensive perimeter across multiple graph edges. The trailing team enjoys shorter internal defensive lines and can apply concentrated local superiority against a single lightly defended Ring link—turning map topology itself into an organic, high-skill **negative feedback loop**.

---

## 4. Actionable Design Checklist for Economy & Topology Balancing

1. **Audit Compounding Loops:** Trace every `Territory -> Resource -> Combat Power` path in a tick-based simulation (Machinations-style). Ensure no path yields unbounded exponential growth without a scaling drain.
2. **Separate Combat Engine from Win Condition:** Require teams to spend accumulated resources on victory progress or vulnerable objectives rather than purely compounding permanent combat stats.
3. **Couple Upkeep & Throttles to Power Footprint:** Apply sliding upkeep to large active forces (*CoH* model) and steep contribution/point throttles to active elite/hero units (*SWBF2* 10% model).
4. **Gate Community Draws with Vouchers + Caps, Not Raw Cumulative Score:** Prevent both unpriced commons collapse (*NS2* TR drain) and top-2 fragger hoarding by awarding capped draw priority across combat, support, and logistics roles.
5. **Embed Cut-Off Vulnerability into Map Graphs:** Connect high-value central objectives or offense devices to peripheral Ring/Lattice nodes so losing teams always have a surgical flank target capable of shutting down the leader's power multiplier.
