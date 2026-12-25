# Valve's *Deadlock* — Character, Role & Itemization Balance Architecture

**Reference Dossier (Game Design Analysis)**  
*Genre:* 6v6 Third-Person Hero Shooter + MOBA Hybrid  
*Scope:* Fluid hero archetypes, the 3-axis item economy (including Valve's slot/shop rework), shooter-MOBA hybrid mechanics, and counter-building / anti-snowball systems.

---

## 1. Fluid Archetypes Instead of a Hard Trinity

Unlike traditional hero shooters (which enforce role queues like Tank / Damage / Support) or rigid class-locked RPGs, *Deadlock* uses an **open-ended economic scaling model** with **no locked roles or mandatory lane assignments**. Any hero can pivot their build mid-match in response to lane matchups, team needs, and opponent itemization.

### Emergent Archetypes & 6-Position Farm Priority
Rather than hard class locks, heroes naturally cluster into fluid archetypes defined by base kit mechanics, ability scaling ratios (visible directly in tooltips), and farm priority (similar to *Dota 2*'s position system):

| Archetype | Representative Heroes | Core Kit Identity | Primary Scaling Lever |
| :--- | :--- | :--- | :--- |
| **Gun / Weapon Carries** | Haze, Wraith, Seven | High continuous bullet DPS, attack-speed synergy, high-ground positioning; weaker early, dominant late with soul farm. | **Weapon** (Bullet damage, fire rate, multishot, on-hit procs, bullet lifesteal) |
| **Spirit Mages / Casters** | Pocket, Lady Geist, Bebop | Burst ability rotations, AoE area control, skill-shot combos, cooldown-centric output over primary fire. | **Spirit** (Spirit power multipliers, cooldown reduction, cast range) |
| **Frontliners / Initiators** | Abrams, Mo & Krill, Kelvin | Fight pacing, damage absorption, target isolation, heavy crowd control (CC). | **Vitality** + situational Spirit/Weapon |
| **Assassins / Divers** | Lash, Mina, Shiv | High mobility, flanking, backline target deletion, rapid disengage. | Hybrid **Spirit / Weapon** + mobility actives |
| **Utility / Supports** | Dynamo, Ivy, McGinnis | Team healing, shields, ally/enemy repositioning, disruptive zoning. | **Spirit** + **Vitality** + team utility actives |

### Why Fluidity Works Here
1. **Kit-vs-Build Decoupling:** A hero's base kit establishes their *floor* and tactical identity (e.g., initiation vs. zoning), while the shop determines their *ceiling* and damage profile.
2. **Mid-Match Pivoting:** If a team lacks sustained objective damage or gets shut down by anti-gun tools, heroes with hybrid scalings can pivot between Gun-heavy ("Weapon") and Ability-heavy ("Spirit") or survivability ("Vitality") paths without needing a character swap.
3. **Draft Resilience:** Without role queue, team compositions avoid automatic hard-losses in hero select because utility, tankiness, and carry threat can be patched dynamically through itemization.

---

## 2. The 3-Axis Slot & Item Economy (Weapon / Vitality / Spirit)

*Deadlock*'s shop organizes all upgrades along three color-coded axes:
- **Weapon (Orange / Yellow):** Bullet damage, fire rate, reload efficiency, multishot, bullet lifesteal, and weapon-focused actives.
- **Vitality (Green):** Max HP, health regeneration, movement stamina, bullet/spirit resistances, and defensive/CC-immunity actives.
- **Spirit (Purple):** Spirit power (scaling ability damage and utility), cooldown reduction, cast range, and ability-enhancing imbues/actives.

### Architectural Evolution: Category-Locked + Flex Slots vs. Universal Slots
*Deadlock*'s development offers a notable case study in balancing build freedom against forced tradeoffs across two distinct slot architectures:

#### A. Classic Model (16 Slots: 4 Weapon / 4 Vitality / 4 Spirit + 4 Flex Slots)
- **Structure:** Players began with 4 dedicated slots per axis (12 base) plus up to 4 **Flex Slots** unlocked via team-wide map objectives (such as destroying enemy Walkers).
- **Design Intent:** Hard category caps forced every build to invest across all three axes—preventing pure glass-cannon Weapon or Spirit stacking early—and directly tied **map objective pressure to build ceiling expansion**.
- **Friction Point:** If a team fell behind on objectives and failed to unlock Flex Slots, mono-axis carries or teams needing multiple off-axis counter-items (e.g., extra Vitality survival tools) felt hard-blocked by slot color restrictions.

#### B. Reworked Shop & Slot Model (12 Universal Slots + Non-Linear Tree Scaling)
- **Structure:** Valve streamlined inventory capacity to **12 universal slots**, removing category restrictions so any slot can hold Weapon, Vitality, or Spirit items.
- **Preserving Tradeoffs Without Color Locks:** To stop players from blindly stacking 12 items of a single color, Valve decoupled passive tree stat bonuses from individual items and tied them to **total cumulative soul spend within each tree**. Because these tree bonuses scale **non-linearly**, maxing only one tree becomes mathematically inefficient compared to mixed branching across trees.
- **Shop Economy & Upgrade Flow:**
  - **Fixed Soul Tiers:** Items step cleanly across tiers (**800 / 1,600 / 3,200 / 6,400 souls** in the reworked economy; historically starting at 500–6,400+).
  - **Direct Component Discounting:** Owning a lower-tier component automatically discounts its higher-tier upgrade (e.g., an 800-soul Tier 1 component reduces a 1,600-soul Tier 2 upgrade to 800 souls), with shop highlights glowing when upgrades are available.
  - **Imbue & Auto-Sell Tooling:** The Build Browser supports ability-specific **imbue targets**, playstyle tags, and quick-buy/auto-sell priorities for smooth late-game slot replacement.

---

## 3. Shooter + MOBA Hybrid Push-and-Pull

*Deadlock* fuses mechanical shooter skill expression with MOBA macro economy through interlocking movement, melee, and lane-control rules:

### Movement & Stamina Budgeting
- **Stamina Pips:** Displayed near the crosshair (most heroes start with **3 pips**, with outliers at **2 or 4**), regenerating passively over time.
- **Dash (1 Pip):** Quick directional burst on the ground or mid-air.
- **Dash-Jump (2 Pips):** Chaining a jump immediately after a dash converts stamina into long-range horizontal/vertical momentum. Because it consumes two-thirds of a standard 3-pip bar, aggressive engages carry real escape risk.
- **Slide (0 Pips):** Crouching while sprinting or landing preserves speed and accelerates down slopes—and crucially grants **infinite ammo during the slide**, rewarding slope positioning and aggressive shooter tracking without reload downtime.
- **Wall Jump (0 Pips):** Jumping off vertical surfaces costs zero stamina, enabling vertical rooftop scaling and unpredictable chase/escape routing.

### Verticality & Ziplines
- **Ziplines** run down every lane for rapid hands-free transit. Players can **shoot, cast abilities, trigger speed boosts, and drop off mid-line** to ambush or flank, turning macro rotation paths into active combat lanes.
- Combined with wall jumps, dash-jumps, and slope slides, vertical terrain creates multi-layered sightlines where high-ground gun carries and flanking divers constantly contest space.

### Melee vs. Parry Mindgames
- **Light Melee:** Fast execution; reliable for finishing low-HP troopers and securing/denying close-range economy.
- **Heavy Melee:** Slow, heavily telegraphed wind-up dealing high burst damage and **piercing bullet shields**.
- **Parry:** A timed defensive stance. Parrying an enemy's Heavy Melee completely negates the hit and **stuns the attacker for several seconds**. This creates a high-stakes fighting-game mindgame in close-quarters brawls: attackers intentionally fake/whiff Heavy Melees to bait early Parries before committing.

### Soul Orbs: Securing vs. Denying
- Slain troopers and heroes release floating **Soul Orbs** rather than granting instant gold on death:
  - **Green Orbs (Friendly Kills):** Must be shot to immediately secure the souls (otherwise they auto-secure slowly).
  - **Red/Orange Orbs (Enemy Kills):** Can be shot by opponents to **deny** the soul payout.
- This bridges MOBA laning discipline with FPS aim and projectile control—turning every creep wave into an active duel over last-hits, positioning, and orb-sniping angles.

---

## 4. Counter-Building, Objectives & Anti-Snowball Mechanics

### Active Counter-Items (High-Skill-Ceiling Adaptation)
Rather than relying purely on passive stat sticks, *Deadlock* adopts *Dota 2*-style **active items** to ensure every dominant strategy has purchasable counterplay:
- **Anti-Gun / Physical Mitigation:** *Metal Skin* (blocks bullet damage), *Return Fire* (reflects/punishes high-DPS gun carries).
- **CC Immunity & Debuff Cleanses:** *Unstoppable* (CC immunity during critical channels/engages), *Debuff Remover* (purges stuns, silences, and slows), *Ethereal Shift* (invulnerability/stasis window).
- **Lockdown & Anti-Mobility:** *Slowing Hex*, *Knockdown*, *Silence Wave*, and *Curse* to shut down slippery divers or interrupt channeled ultimates.
- **Mobility / Repositioning Actives:** *Warp Stone*, *Phantom Strike*, *Majestic Leap* (allowing immobile heroes to create engage angles or escape encirclement).
- **Anti-Sustain:** Anti-heal itemization to check heavy lifesteal/regeneration builds.

### Objective Siege Structure & Anti-Dive Design
Matches escalate through a clear multi-stage siege ladder:
1. **Tier 1 Guardians:** Early lane anchors.
2. **Walkers (Tier 2):** Massive mechanical walking towers equipped with **ground stomps and flamethrowers** that heavily punish reckless dives without a trooper wave. Walkers expose a glowing **rear weakspot** that takes amplified damage—rewarding flanking and split-angle siege positioning—and historically unlocked team-wide **Flex Slots** upon destruction.
3. **Base Shrines & The Patron:** Breaching the base requires destroying **both Shrines** to render **The Patron** vulnerable; damaging the Patron triggers its final elevated phase before core destruction ends the game.

### Mid-Boss & Comeback / Anti-Snowball Loops
- **Mid-Boss & The Rejuvenator:** Located centrally, the Mid-Boss drops the **Rejuvenator**, granting faster team respawns and significantly buffed, upgraded lane troopers. Because starting Mid-Boss while enemies are alive invites high-risk contests, it acts as a deliberate **decisive-fight conversion tool** rather than passive PvE snowballing.
- **Net-Worth Bounties & Soul Spikes:** Eliminating ahead/spree leaders awards large comeback soul bounties to trailing teams, compressing gold leads when an overextended carry is caught out.
- **Contested Secondary Objectives:** Map features such as the **Unstable Rift** incorporate scaling resistance/control mechanics that create windows for trailing teams to contest map control and punish overextension.

---

## Summary: Key Design Takeaways
1. **Soft Roles via Economy, Not Hard Locks:** Kit design sets tactical flavor, while **Weapon / Vitality / Spirit** scaling lets players adapt roles live.
2. **Diminishing Returns Beat Rigid Slot Caps:** Moving from **4+4+4+4 Flex** to **12 Universal Slots + Non-Linear Tree Spend Bonuses** preserved anti-mono-build balance without starving behind teams of counter-items.
3. **Shared Resource Tension in Movement:** Tying Dash (1 pip) and Dash-Jump (2 pips) to a small Stamina pool—while making Slide (0 pips + infinite ammo) and Wall Jump (0 pips) skill-rewarding—turns traversal into an economic combat decision.
4. **Shooter Aim Governs MOBA Economy:** Floating **Soul Orbs** (secure vs. deny) and **Heavy Melee vs. Parry** mindgames ensure mechanical shooter and close-quarters reads directly translate into economic leads.
5. **Active Items as the Universal Release Valve:** High-impact actives (*Unstoppable*, *Metal Skin*, *Curse*, *Warp Stone*) prevent binary matchup stomps in a game without hero swaps or role queues.
