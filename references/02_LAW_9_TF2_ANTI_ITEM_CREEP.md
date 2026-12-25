# Stage 3 (Part III): Law 9 — Loadout Slot Integrity & Anti-Item-Creep Governance

> **Pipeline Stage:** Stage 3 (`Neon` — Systems Interpreter) · Companion to `03_neon_interpretation.md` (Laws 1–6) & `03b_neon_economy_and_topology_audit.md` (Laws 7–8)  
> **Empirical Basis:** Volume 4 (`02d_helium_team_fortress_2_item_creep.md` — *Team Fortress 2* 2007 Launch Architecture, SIGGRAPH 2007 Readability Rules, Post-Launch Unlockable Item-Creep & 6v6/Highlander Competitive Banlists) + cross-comparison with *Gears of War 3*, *Valorant*, and *League of Legends*.  
> **Purpose:** Explain *why* TF2's 2007 launch sandbox obeyed Laws 1–6 with textbook precision, diagnose the **5 Fatal Item-Creep Failure Modes** that eroded it via unlockable slot swaps, and establish the **Stage 4 (Carbon) "TF2 Anti-Creep Litmus Test"** governing every 3-Slot Infantry item, Mechanic gadget, and APU variant in *Matrix: Fall of Zion*.

---

## 1. Why 2007 Stock *Team Fortress 2* Obeyed Laws 1–6 Cleanly

Before post-launch unlockables accumulated, Valve's 2007 *Orange Box* 9-class sandbox was a closed, interlocking machine where every Law held without needing external banlists:

* **Law 1 (Unmasked Weaknesses & Honest Silhouettes):** Every class paid a rigid HP/Speed/Range tax (*Scout* 125 HP / 133% speed vs. *Heavy* 300 HP / 77% speed; *Sniper* 125 HP dominant at long range, helpless in CQB/flanks; *Demoman* 175 HP indirect explosive master, no hitscan, weak to CQB rushdown). Valve's **SIGGRAPH 2007** illustrative rendering (muted earth-tone maps, sharp RED/BLU accents, rim lights, exaggerated postures) turned the 3D silhouette into a **sub-second threat contract**: seeing a class shape *instantly* guaranteed its exact HP, speed, effective range, and counter.
* **Law 2 & Law 6 (Macro Economy & Cooperative Stalemate-Breaking):** **Medic's ÜberCharge** (100% build via healing; **100% lost on death**) anchored the entire match tempo. Because an unspent Über evaporated on death, dropping the enemy Medic became a high-stakes macro objective—creating clean attack/defense swings without passive attrition.
* **Law 4 (Destructible Stall vs. Cooperative Siege):** Engineer's **3-building logistics nest** (Sentry Gun, Dispenser, Teleporter) gave a fragile 125-HP support class massive stationary territory control, *strictly balanced* by four built-in vulnerabilities: (1) **Fixed automated range** (outranged by Snipers/Soldiers), (2) **Indirect splash siege** (Demoman arced grenades/stickies from outside Sentry LoS), (3) **Proximity repair risk** (Engineer had to stand beside the Sentry to swing his Wrench, eating the same splash damage), and (4) **Spy sabotage** (Sappers).
* **Law 5 (Micro-Commitment & Agency):** High-mobility classes (*Scout* double-jump, *Soldier* rocket-jump) were countered by aim, positioning, and knockback (*Pyro* airblast splitting Über pairs)—never by agency-stripping hard stuns.

**The Historical Inflection Point:** When Valve opened up hundreds of unlockable slot items without an invariant governance filter, individual items began **violating the class contract from inside a single loadout slot**. Competitive communities (6v6 and Highlander 9v9) were forced to maintain permanent banlists to restore the 2007 invariants.

---

## 2. The Five Fatal Item-Creep Failure Modes

### Failure Mode 1 — Single-Slot Passive Counter-Deletion ("Silver-Bullet" Items)
* **TF2 Case Studies:**
  * **Razorback (Sniper Secondary):** Passively blocked a Spy's primary kill tool (backstab) and locked the Spy out of attacking/cloaking/switching for 2 seconds—turning an asymmetric stealth ambush into a Revolver duel or near-invincibility near a Medic/Sentry (forcing Valve's 2017 nerf removing Medic overheal and adding a 30s recharge).
  * **Darwin's Danger Shield (Bullet-Resist Era):** Passively granted HP + bullet resistance so a Sniper survived a 150-dmg quickscope headshot—turning a pure skill mirror into a passive gear check (universally banned until reworked in 2017 Jungle Inferno).
  * **Spy-cicle + Dead Ringer:** Stacked a 15-second fire-immunity knife melt on top of a massive-DR, speed-boosted fake death refilled by ammo packs—giving Spy dual "get out of jail free" escapes against his intended *Pyro* spy-checking counter.
  * **Short Circuit (Engineer Secondary):** Alt-fire spent metal to **instantly delete incoming projectiles** (rockets, grenades, stickybombs) mid-air—letting one secondary slot erase Engineer's core *Soldier/Demoman* siege counter (banned in 6v6; banned/restricted even in Highlander).
* **Systems Diagnosis:** This is the purest form of **Law 1 "Masked Weaknesses" via Loadout Creep**. Asymmetric multiplayer collapses when a player can equip a *zero-skill, zero-coordination passive item* in Slot 2 to delete an opposing specialist's entire role. Counters must require **positioning, active timing, or teammate peel**—never a passive checkbox in the loadout menu.

### Failure Mode 2 — Engineer Stall-Inflation & Remote Sustain Stacking
* **TF2 Case Studies:**
  * **The Wrangler (Secondary):** Replaced automated range limits with unlimited manual aim, **2× firing rate**, and a **66% damage resistance shield**—inflating a Level 3 Sentry (216 HP) to **~635–648 EHP**.
  * **The Rescue Ranger (Primary):** Allowed **cross-map healing bolts** and **remote building teleport/haul**, completely deleting the Engineer's *proximity repair risk* under splash fire.
  * **The Gunslinger (Melee):** Replaced high-investment nests with cheap, spammable **100-metal rapid-build Combat Mini-Sentries**, creating low-skill auto-aim area denial that choked mobile flankers (*Scout*/*Pyro*) in open arenas.
* **Systems Diagnosis:** Together, *Wrangler* + *Rescue Ranger* + *Short Circuit* triggered the **Law 4 Bunker Death-Spiral** by multiplying **EHP + Range + Repair Safety + Projectile Deletion** simultaneously.
* **Exact Rules Engineer/Mechanic Deployables Must Never Violate:**
  1. **No Multiplicative EHP + Range Unlocks:** Never allow a deployable turret to simultaneously gain heavy DR shielding *and* bypass its hard automated range envelope.
  2. **Proximity Risk Is Mandatory:** Repairing or rescuing a turret under siege must expose the Mechanic/Engineer to the same sightline/splash threat (or require physical line-of-sight tether risk, *never* cross-map teleportation).
  3. **No Zero-Cost Spammable Auto-Aim:** Automated turrets must carry meaningful resource/cooldown investment so destroying one creates a real territorial push window (mirroring *Valorant*'s harsher CD on destroyed Sentinel gear).

### Failure Mode 3 — Sub-Class Silhouette & Range-Envelope Betrayal
* **TF2 Case Studies:**
  * **Demoknight Shields (*Chargin' Targe / Splendid Screen / Tide Turner*) + *Eyelander*:** Converted an indirect-fire explosive class with a deliberate CQB weakness into a blast/fire-resistant, high-speed melee burst tank snowballing HP and speed off head kills.
  * **Jarate + Bushwacka ("Jaratewacka"):** Generous splash mini-crits converted into guaranteed **195-damage melee crits**, letting a fragile 125-HP Sniper one-shot flankers who successfully closed the distance to exploit his intended CQB deficit.
  * **Cosmetic Readability Erosion:** Oversized hats, animal heads, neon paints, and floating **Unusual** particle effects simultaneously destroyed SIGGRAPH 2007's posture, head-hitbox, and team-color readability.
* **Systems Diagnosis:** Violates **Law 1's Honest Silhouette Contract**. If a player reads a long-range Sniper silhouette, invests mobility/flank cooldowns to close into melee range, and gets instantly deleted by a hidden CQB burst combo, tactical decision-making breaks down into guesswork.
* **Multi-Slot Loadout Rule:** Any loadout slot that materially alters a unit's **engagement envelope, durability, or lethality** MUST: (a) preserve the class's core intentional weakness, AND (b) **physically telegraph on the 3D silhouette/VFX** (distinct backpack/weapon geometry, visible shield/aura rig, clean muted-map vs. high-contrast team palette with zero neon/particle clutter).

### Failure Mode 4 — Macro Economy Drain & Mandatory Mirror-Picks
* **TF2 Case Studies:**
  * **Pomson 6000 (Engineer Primary):** Un-reflectable spammable energy beams that **drained enemy Medic ÜberCharge and Spy Cloak** on hit—letting low-risk choke spam erase hard-earned macro meters from across the room.
  * **Old Vita-Saw (Medic Melee):** Passively retained up to **20% ÜberCharge on death** for a trivial -10 HP penalty. Because retaining 20% Über broke drop symmetry, *both* teams' Medics were mathematically forced to equip it—creating a **mandatory mirror-pick lock**. (Notice how Valve's 2017 *Jungle Inferno* rework fixed it: replacing passive retention with active **melee organ harvesting** forced high-risk CQB exposure to earn retention, allowing it back onto whitelists.)
* **Systems Diagnosis:** Violates **Law 2 & Law 6 Macro Meter Integrity**. Match-swinging meters (ÜberCharge, EMP Charge, Community Pool Vouchers) must remain **symmetrical on death** and **immune to low-risk ranged spam drain**. Any meter-manipulation mechanic must demand commensurate high-risk commitment (*Law 5*).

### Failure Mode 5 — Hard Movement Stuns vs. Soft Stopping Power
* **TF2 Case Studies:**
  * **The Sandman (Scout Melee):** Originally inflicted a **full ranged movement/action stun** via baseballs, stripping total player agency in a high-speed movement shooter (eventually gutted down to a minor utility slow).
  * **Natascha (Heavy Primary):** Applied continuous **on-hit movement slow** via hitscan, neutralizing *Scout* and blast-jumping *Soldier* skill simply by clipping them in LoS.
* **Cross-Game Contrast (*Gears of War 3* Lancer Stopping Power):** Why did *GoW3*'s Lancer stopping power *save* Gears' sandbox while *TF2*'s *Sandman*/*Natascha* poisoned TF2?
  * **Gears 3 Stopping Power** is a **directional, envelope-enforcing soft deceleration**: it slows *only* forward Roadie-Run sprinting down open sightlines, never strips aiming, shooting, rolling, or cover-taking, and exists strictly to enforce cover-to-cover geometry (*Law 3*).
  * **TF2's Sandman / Natascha** stripped movement agency *inside* a movement-centric arena without requiring commitment, turning aim/dodge duels into frozen executions.
* **The Hard Line:** Never add ranged hard stuns or passive hitscan movement locks to movement-heavy shooters. Any deceleration tool must be **directional, soft, telegraphed, or tied to a risky close-range commitment** (e.g., *L4D* Hunter/Charger binary pin with ally peel, or *GoW3* open-lane stopping power).

---

## Law 9 — Loadout Slot Integrity & Anti-Item-Creep Governance

> **Law 9:** *Loadout slots exist to express tactical side-grades within a class's established envelope—never to passively erase a class's signature weakness, stack remote sustain/EHP on deployables, betray 3D silhouette contracts, drain/insure macro meters safely, or strip movement agency via uncommited CC.*

---

## Stage 4 (Carbon) "TF2 Anti-Creep Litmus Test" — 5 Banlist Questions

Every proposed **3-Slot Infantry item**, **Mechanic/Engineer gadget**, and **APU / Sentinel variant** in *Matrix: Fall of Zion* MUST pass all five questions below before implementation. **A "YES" to any question = immediate reject or mandatory redesign.**

| # | Litmus Test Question (Reject if YES) | TF2 Failure Prevented | *Matrix: Fall of Zion* Application Guardrail |
| :---: | :--- | :--- | :--- |
| **Q1** | **Does this single slot passively negate or hard-delete an opposing specialist's primary counterplay without active skill or teammate peel?** | *Razorback*, bullet-resist *DDS*, *Spy-cicle + Dead Ringer*, *Short Circuit* | No passive anti-Vulture back-plates, no one-button projectile deletion, no passive headshot/flare immunity slots for Runners or APUs. |
| **Q2** | **Does this Mechanic/Engineer gadget multiply deployable EHP, extend automated range, or allow zero-risk remote repair/rescue out of splash range?** | *Wrangler* (~648 EHP), *Rescue Ranger*, spammable *Gunslinger* mini-sentries | Mechanic turrets/barriers stay destructible stall tools (*Law 4*); repairs require physical proximity risk; no cheap spammable auto-aim turrets. |
| **Q3** | **Does this item flip the unit's intended range/durability envelope (e.g., making a long-range/support unit a CQB burst killer) OR hide its threat profile from a sub-second 3D silhouette read?** | *Demoknight*, *Jarate + Bushwacka*, neon hats & *Unusual* particle noise | Every 3-Slot Runner loadout & APU weapon mount must visibly attach to the 3D rig/silhouette with strict Zion/Machine palette contrast and preserve core range deficits. |
| **Q4** | **Does this item let low-risk spam drain enemy macro meters (EMP Charge / Community Pool / Vouchers), OR passively insure a player against losing macro progress on death?** | *Pomson 6000* Über drain, old *Vita-Saw* passive 20% retention | Macro meters (EMP Charge, Community Pool, Draw Vouchers) are never drained by spam projectiles and never passively insured on death; meter swings require contested risk (*Law 5/7/8*). |
| **Q5** | **Does this item inflict a ranged hard stun or effortless on-hit hitscan movement lock that strips player agency outside of a telegraphed commit-and-peel or directional stopping-power rule?** | *Sandman* stun, *Natascha* hitscan slow | Vulture lunges/pins require full spatial commit + ally peel (*Law 5*); any rifle suppression uses directional soft stopping power (*Law 3*), never ranged stuns or hitscan snares. |
