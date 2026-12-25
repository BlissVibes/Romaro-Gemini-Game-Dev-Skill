# Master Cross-Game Character & Class Balance Design Document

> **Games Compared:** **Overwatch (1 & 2)** · **Valve's *Deadlock*** · **League of Legends** · **Valorant**  
> **Purpose:** Side-by-side synthesis of how four flagship competitive games architect role taxonomies, power budgets, item/ability economies, spatial control & telegraphs, macro team-comp triangles, and structural fixes for degenerate metas.

---

## 1. Executive Matrix

| Design Dimension | **Overwatch (1 & 2)** | **Deadlock** | **League of Legends** | **Valorant** |
| :--- | :--- | :--- | :--- | :--- |
| **Format & Team Size** | 6v6 (OW1) → 5v5 (OW2) Hero Shooter; **hero swaps allowed** mid-match | 6v6 Third-Person Hero Shooter + MOBA Hybrid; **no hero swaps** | 5v5 Top-Down MOBA; **draft-locked** (no mid-match swaps) | 5v5 Tactical Shooter; **agent-locked** across attack/defense halves |
| **Role Lock vs. Fluid Builds** | **Hard Role Lock (2-2-2 in OW1, 1-2-2 in OW2).** Solo Tank unilaterally defines macro identity (Dive / Poke / Brawl). | **Fluid / No Role Lock.** Open-ended economic scaling; base kit sets floor/flavor, shop sets ceiling/role. | **Soft Draft Roles / Official 7-Class Taxonomy.** Rigid kit identities; lanes are emergent, roles are defined by combat pattern & weakness. | **Flexible Draft, Rigid Agent Niches.** No role queue, but "extreme intentionality" prevents generalists; newer agents introduce light hybrid blurring (e.g., Clove, Vyse). |
| **Core Economy** | **Ultimate Charge Economy** (passive ~5 pts/sec, 1 dmg = 1 pt, 1 heal = 1 pt) + **Cooldown Windows**. No gold/items. | **Soul Economy + 3-Axis Shop** (Weapon / Vitality / Spirit). Floating Soul Orbs (secure Green / deny Red-Orange). Tiers: **800 / 1,600 / 3,200 / 6,400 souls** (component-discounted). | **Gold + XP Economy.** Additive base levels + linear AP/AD vs. multiplicative Crit/AS/Armor-Pen scaling. | **Round Credit Economy + 4-Slot Ability Economy** (2 credit-bought Basic, 1 free Signature, 1 Ult-point Ultimate) + shared Weapon Shop. |
| **Slot / Kit Architecture** | Fixed hero kit (Primary/Secondary, 2–3 abilities, 1 Ult) + Role Passives (OW2 S9: 20% DPS heal cut, universal delayed regen). | **Classic:** 16 slots (4W / 4V / 4S + 4 objective-unlocked Flex). **Reworked:** **12 Universal Slots** + non-linear cumulative soul-spend tree bonuses. | 4 abilities + passive + 6 item slots (plus Trinket/Boots). Itemization amplifies class curve or patches defensive needs. | 4 fixed slots (2 Basic, 1 Signature, 1 Ult) + uniform weapon/shield loadout. No stat-scaling items. |
| **TTK / Lethality Model** | **Medium-High TTK (post-S9).** Global +15%–20% HP scaling (+25 low HP, +50 standard, +75–100 Tank), enlarged projectile/hitscan hitboxes, 20% DPS healing reduction to kill burst/one-shot reliance. | **Dynamic Scaling TTK.** Early laning attrition → late-game hyper-carry melt or burst deletion, moderated by Vitality items & active mitigations. | **Asymmetric Scaling TTK.** Early base-damage skirmishes → late-game multiplicative ADC shred vs. tank EHP or instant Assassin/Burst Mage deletion windows. | **Ultra-Low, Parity-Locked TTK ("Gunplay First").** Shared weapons across all roles (Vandal 1-tap headshot at any range). Abilities create shots rather than replacing rifles. |
| **Primary Counterplay Mechanism** | **Cooldown baiting**, hero swapping, macro RPS triangle (Poke/Brawl/Dive), global audio/visual ult telegraphs & wind-up locks. | **Active counter-items** (*Metal Skin*, *Unstoppable*, *Debuff Remover*, *Curse*, *Warp Stone*), **Heavy Melee vs. Parry** mindgames, Stamina budgeting (3 pips default), Soul Orb denies. | **Draft/macro counters**, **intentional kit weaknesses**, **telegraphed skillshots/global cues**, vision control (fog of war), Grievous Wounds / % Armor Pen. | **Utility-for-utility trading** (Initiator info/suppression & Raze explosives vs. Sentinel webs), destructible/recallable gear, Shift-walk audio discipline, econ pressure. |

---

## 2. Class & Sub-Role Taxonomies

Every game prevents roster homogenization by splitting broad roles into **paired or adjacent subclasses** that occupy complementary tactical niches—ensuring teammates rarely compete for the exact same mechanics or engagement range.

### 2.1 League of Legends — Official 7-Class & Subclass Taxonomy
Defined by Riot (2016; refined May 2017 in *"Taking Another Look at Subclasses"*) by **combat pattern, teamfight trajectory, and explicit structural trade-offs** rather than lane assignment or aesthetic.

| Primary Class | Paired / Adjacent Subclasses | Core Strengths | Intentional Weaknesses & How Overlap Is Prevented | Representative Champions |
| :--- | :--- | :--- | :--- | :--- |
| **Tanks** | **Vanguards** (Offensive) vs. **Wardens** (Defensive) | **Vanguards:** Proactive hard initiation, long-range gap closers, AoE displacement. **Wardens:** Reactive peel, intercepting dashes/projectiles, shielding/saving allies. | **Vanguards** lack reactive peel & face a commitment trap if team can't follow up. **Wardens** lack reliable hard engage and must wait for enemies to commit into their zone. | Vanguard: Malphite, Leona, Nautilus, Zac, Rell · Warden: Braum, Tahm Kench, Poppy, Shen |
| **Fighters (Bruisers)** | **Juggernauts** vs. **Divers** | **Juggernauts:** Immovable close-range stat & damage/sustain threats. **Divers:** Targeted dashes/long-range gap-closers for backline access. | **Juggernauts** buy raw stat-check power by surrendering mobility (kiting vulnerable). **Divers** buy target access by surrendering close-range stat dominance & clean escapes (all-in commitment). | Juggernaut: Darius, Garen, Mordekaiser, Illaoi · Diver: Jarvan IV, Vi, Irelia, Camille |
| **Slayers** | **Assassins** vs. **Skirmishers** | **Assassins:** Surgical burst, flanking, single-squishy deletion + blink/dash escape. **Skirmishers:** Sustained melee DPS shredding *any* target (incl. tanks) + situational defense (parry/untargetability/windwall). | **Assassins** have poor sustained DPS and collapse post-rotation or vs. hard CC. **Skirmishers** lack burst reach and teamfight initiation; vulnerable to point-and-click CC. | Assassin: Zed, Talon, Fizz · Skirmisher: Fiora, Yasuo, Master Yi |
| **Mages** | **Burst** vs. **Battlemage** vs. **Artillery** | **Burst:** High-impact combo deletion. **Battlemage:** Mid/close-range low-CD sustained AoE spells + shields/sustain. **Artillery:** Extreme-range off-screen siege & poke. | **Burst:** Cooldown-gated & vulnerable between rotations. **Battlemage:** Short effective range; outranged by Artillery/Marksmen. **Artillery:** Extreme fragility & close-range helplessness; heavily telegraphed travel-time skillshots. | Burst: Lux, Annie · Battlemage: Cassiopeia, Ryze, Swain · Artillery: Xerath, Ziggs, Hwei |
| **Controllers (Supports)** | **Enchanters** vs. **Catchers** *(2017 replaced "Disruptor")* | **Enchanters:** Force multiplication (heals, shields, AS/AD buffs, MS, disengage). **Catchers:** Long-range pick & lockdown (hooks, bindings, displacement) from fog of war. | **Enchanters:** Zero solo threat & extreme fragility; cannot sidelane/face-check. **Catchers:** Heavy reliance on hitting key skillshots; poor raw sustain; multi-second vulnerability on whiff. | Enchanter: Lulu, Soraka, Janna, Milio, Nami, Karma · Catcher: Blitzcrank, Thresh, Morgana |
| **Marksmen (ADCs)** | Unified hyper-scaling class | Unmatched late-game sustained ranged physical DPS, objective shred, multiplicative scaling. | Minimal self-agency, low base defensive stats, weak early game, expensive item breakpoints, acute peel dependency. | Jinx, Caitlyn, Ashe, Tristana, Vayne, Kog'Maw, Varus, Draven |
| **Specialists** | Rule-bending catch-all (distinct from Marksmen/Mages) | Idiosyncratic win conditions: autonomous turret nests, micro-managed soldiers, chained kegs, proxy-farming, form-swapping. | Fragile/immobile outside setup or gated by high execution/enemy counter-hit windows (e.g., defusing GP barrels). | Heimerdinger, Azir, Gangplank, Singed, Teemo, Ivern, Gnar, Quinn |

### 2.2 Overwatch (1 & 2) — Complementary Role Splits
Within each locked role slot, Overwatch separates duties horizontally so teammates divide mechanical labor rather than overlapping:

* **Tank (6v6 Split → 5v5 Solo Synthesis):**
  * **Main / Anchor Tank:** Initiates fights, claims frontline geometry, absorbs primary spam, sets tempo (*Reinhardt, Winston, OW1 Orisa, Wrecking Ball*).
  * **Off / Peel / Enabler Tank:** Controls off-lanes, peels flankers off Supports, protects Main Tank via reactive mitigation (*D.Va, Zarya, Roadhog, Sigma*).
  * **5v5 Evolution:** The single solo Tank inherits primary initiation/space-holding burden; Off-Tanks were reworked into durable solo brawlers/pokers (e.g., Zarya dual-bubble flexibility, Orisa reworked away from static bunker).
* **Damage / DPS (Horizontal Roster Split: Hitscan vs. Flex):**
  * **Hitscan / Poke:** Instant-register mid/long-range tracking/flicking; high-ground & aerial contest (*Widowmaker, Ashe, Cassidy, Soldier: 76, Sojourn*).
  * **Flanker / Dive:** Burst mobility, small hitboxes, bypass chokes, isolate backline (*Tracer, Genji, Sombra, Echo*).
  * **Brawl / Close-Quarters:** High point-blank sustained DPS, self-sustain/space-splitting (*Reaper, Mei, Venture, Symmetra*).
  * **Siege / Spam Projectile:** Arced/slow splash projectiles, deployables, barrier shred, indirect fire (*Junkrat, Pharah, Hanzo, Torbjörn*).
* **Support (Competitive Labor Taxonomy vs. Raw Healing Axis):**
  * **Main Support (Macro/Tempo):** Ult tracking, peel, positional discipline, multiplicative tempo utility (*Lúcio, Mercy, Brigitte, Lifeweaver*).
  * **Flex Support (Mechanical/Burst):** High-aim damage-healing hybrids, precision offensive/defensive CDs, burst throughput (*Ana, Zenyatta, Baptiste, Kiriko, Illari, Moira*).
  * **Healing Axis Distinction:** *Main Healers* (Ana, Baptiste, Moira, Kiriko) anchor Tank sustain with raw HPS, whereas *Utility/Off-Supports* (Lúcio, Zenyatta, Mercy, Brigitte) trade HPS for Speed Boost, Discord/Damage Boost, anti-dive peel, or fight-reset ults.

### 2.3 Valorant — 4 Tactical Roles & Sub-Variants
Engineered around distinct tactical problems across Attack/Defense rather than cosmetic archetypes, preventing generalist overlap:

| Tactical Role | Sub-Variant A | Sub-Variant B | Core Functional Separation |
| :--- | :--- | :--- | :--- |
| **Duelists** (*Space Creators & First Contact*) | **Movement / Dive Space-Entry** (`Jett`, `Raze`, `Neon`, `Yoru`): Rapid horizontal/vertical burst mobility (dashes, satchels, slides, teleports) to cross choke killzones & break crosshair placement. | **Flash / First-Contact** (`Phoenix`, `Reyna`, `Iso`): Self-initiated flashes, near-sights, stims/shields, post-kill sustain/dismiss loops to win isolated 1v1s. | Dive Duelists carve deep site space immediately; First-Contact Duelists snowball duels via momentum/sustain without instant choke-crossing. |
| **Initiators** (*Enablers & Info*) | **Recon / Info** (`Sova`, `Fade`): Remote scouting drones/prowlers & LoS scanning darts/haunts to pinpoint defenders without risking a body. | **Flash / Breach-Clear** (`Breach`, `Skye`, `KAY/O`, `Gekko` hybrid): Concussions, suppression blades, pop-flashes through/around geometry to displace anchored defenders. | Recon finds *where* threats and traps are; Breach-Clear forces them off the angle or disables utility right before entry. |
| **Controllers** (*Map Sculptors & Tempo*) | **Dome Smokers** (`Brimstone`, `Omen`, `Astra`, `Clove`): Discrete spherical smokes blocking specific chokes/heaven sightlines individually. (`Clove` blurs aggression via post-death smokes + sustain.) | **Wall / Line Controllers** (`Viper`, `Harbor`): Long linear toxic screens/water walls bisecting entire sites or mid lanes in one cast. | Domes provide surgical, modular sightline slices; Walls split vast open geometry and double as pseudo-anchors/lurk enablers. |
| **Sentinels** (*Site Anchors & Flank Watch*) | **Hard Flank-Lock / Trap** (`Cypher`, `Killjoy`, `Chamber`): Persistent placeable tripwires, turrets, cameras, alarm sensors offering passive awareness & automated crossfire. | **Stall / Wall** (`Sage`, `Deadlock`, `Vyse`): Physical deployable barriers, slowing fields, audio-triggered concussions, reactive choke-cutoff traps. | Trap Sentinels gather passive flank info & telegraph timings; Stall Sentinels physically delay/split committed rushes to buy rotation time. |

### 2.4 Deadlock — Emergent Archetypes & 6-Position Farm Priority
No hard Trinity or locked lanes. Instead, **kit design sets the floor/tactical identity** while **scaling ratios + farm priority** (akin to *Dota 2* positions) produce five emergent archetypes:

| Emergent Archetype | Representative Heroes | Core Kit Identity | Primary Scaling Lever |
| :--- | :--- | :--- | :--- |
| **Gun / Weapon Carries** | Haze, Wraith, Seven | Continuous bullet DPS, attack-speed synergy, high-ground control; weak early, dominant late with soul farm. | **Weapon** (bullet dmg, fire rate, multishot, on-hit, bullet lifesteal) |
| **Spirit Mages / Casters** | Pocket, Lady Geist, Bebop | Burst ability rotations, AoE area control, skill-shot combos, cooldown-centric output. | **Spirit** (Spirit power, CDR, cast range) |
| **Frontliners / Initiators** | Abrams, Mo & Krill, Kelvin | Fight pacing, damage absorption, target isolation, heavy CC. | **Vitality** + situational Spirit/Weapon |
| **Assassins / Divers** | Lash, Mina, Shiv | High mobility, flanking, backline target deletion, rapid disengage. | Hybrid **Spirit / Weapon** + mobility actives |
| **Utility / Supports** | Dynamo, Ivy, McGinnis | Team healing, shields, ally/enemy repositioning, disruptive zoning. | **Spirit** + **Vitality** + team utility actives |

*Why Fluidity Works:* Kit-vs-Build decoupling enables **mid-match pivoting** (e.g., shifting between Gun and Spirit if countered by anti-gun items) and **draft resilience** without needing hero swaps or role queues.

---

## 3. Power Budgets, Slot/Item Economies & Scaling Curves

### 3.1 Intentional Weakness Mandates & Power-Budget Taxes
Across all four titles, finite power budgets force every strength to be "paid for" with an exploitable deficit:

* **League of Legends — 6-Axis Allocation Rule:** Budget is split across *Mobility/Target Access, Range, Durability/Sustain, Sustained DPS, Burst Damage, CC & Utility*. Over-indexing in 1–2 axes requires a sharp deficit elsewhere (e.g., LeBlanc/Akali pay for target access with fragility, low sustained DPS, and constrained waveclear; Kayle banks almost her whole budget into late-game thresholds).
  * **Failure Mode — "Masked Weaknesses" ("Frustration Design"):** When a kit covers its own intended weakness (e.g., Assassin with safe waveclear + %HP tank shred, or burst with unconditional escape), draft counters stop working. Riot's fix is to **sharpen the intentional weakness**, never flatten everyone to the middle.
* **Overwatch — Hitbox / Mobility / EHP / Lethality Taxes:**
  * *Hyper-Mobile Flankers* (Tracer): Lowest HP + strict close-range falloff tax extreme horizontal mobility & tiny hurtboxes.
  * *High-HP Tanks* (Reinhardt, Winston, Roadhog): Large hurtboxes feed enemy ultimate charge; compensated with huge HP, armor/shields, and active mitigation.
  * *Glass-Cannon Poke* (Widowmaker, Zenyatta): High lethal range/damage amp taxed with low mobility & peel dependency.
  * **OW2 Season 9 Overhaul (Solving the "Unkillable Pocket" / One-Shot Loop):**
    1. **Global HP Scaling (+15%–20%):** +25 HP (low-HP), +50 HP (standard 200–300 HP), +75–100 HP (Tanks), proportional armor/shield scaling → longer TTK, unreliable cheap one-shots.
    2. **Global Projectile/Hitscan/Beam Hitbox Expansion:** Shifts skill expression toward consistent tracking rather than burst lotteries.
    3. **DPS Role Passive (20% Healing Reduction):** Breaks infinite-sustain pockets, rewards focus fire.
    4. **Universal Out-of-Combat Regen:** Delayed passive heal (weaker than Support passive) frees Support budgets from top-off chores.
* **Deadlock — Shared Movement Resource Tension (Stamina Budgeting):** Most heroes start with **3 Stamina pips** (outliers: **2 or 4**). **Dash = 1 pip**, **Dash-Jump = 2 pips** (aggressive engage consumes 2/3 of standard pool, risking escape!), while **Slide = 0 pips + infinite ammo** (rewarding slopes/tracking) and **Wall Jump = 0 pips** (vertical rooftop routing).
* **Valorant — Gunplay Parity & Economy Integrity:** Same weapons and movement-accuracy penalties across all roles. Abilities are *positional threats*, not solo nuclear buttons. ("Data-informed, not data-driven": Insights cross-references telemetry with esports meta and player frustration metrics.)

### 3.2 Multiplicative vs. Additive Scaling (LoL ADC J-Curve)
* **Additive / Level Scaling (Mages, Assassins, Fighters, Tanks):** Power grows via spell ranks + linear stat accumulation (AD/AP × fixed ratio, gated by cooldowns). Tanks remain relevant on low gold via high base CC durations and defensive stats, peaking mid-game before late-game % Armor Pen catches up.
* **Multiplicative Scaling (Crit Marksmen):** Basic attacks combine four independent factors simultaneously:
  $$\text{Effective DPS} \propto (\text{Base AD} + \text{Bonus AD}) \times (1 + \text{Bonus Attack Speed}) \times \left(1 + \text{Crit Chance} \times (\text{Crit Multiplier} - 1)\right) \times \text{Armor Mitigation Factor}$$
  * *Why It Explodes Late-Game:* Attack Speed multiplies how often AD + Crit trigger; Crit Chance + Infinity Edge multiplies both AD and AS; % Armor Pen (Lord Dominik's Regards / Mortal Reminder) neutralizes Tank armor divisors.
  * **The J-Curve:** Early trough (weak base stats, expensive components; exception: early bullies like Draven) → Mid inflection (~2 items, still vulnerable to armor components/Divers/Assassins) → Late exponential spike (3–4+ items, highest theoretical DPS).
  * **Enchanters as External Multipliers:** AS/on-hit buffs (Lulu, Ardent Censer) plug directly into the carry's multiplicative formula, while shields/heals/disengage convert theoretical DPS into **realized uptime** (dead carry = 0 DPS).

### 3.3 Deadlock's 3-Axis Slot & Economy Rework (Weapon / Vitality / Spirit)
All upgrades live in three color-coded trees: **Weapon** (Orange/Yellow: bullet dmg, fire rate, reload, multishot, bullet lifesteal), **Vitality** (Green: max HP, regen, stamina, bullet/spirit resists, CC-immunity actives), and **Spirit** (Purple: spirit power, CDR, cast range, imbues/actives).

| Architecture | Slot Count & Rules | Design Intent | Tradeoff / Friction Outcome |
| :--- | :--- | :--- | :--- |
| **Classic Model** | **16 Slots:** 4 Weapon + 4 Vitality + 4 Spirit + **4 Flex Slots** (unlocked via team map objectives like Walkers). | Hard category caps blocked early mono-axis glass-cannon stacking & tied map objectives to build ceiling. | **Failure/Friction:** Behind teams failing to kill Walkers got locked out of Flex Slots and starved of off-axis counter-items (e.g., extra Vitality survival). |
| **Reworked Model** | **12 Universal Slots** (no color locks) + **Non-Linear Cumulative Soul-Spend Tree Bonuses**. | Removes slot starvation while keeping mono-axis builds mathematically inefficient vs. mixed branching via diminishing returns on single-tree investment. | Clean tier ladder: **800 / 1,600 / 3,200 / 6,400 souls** (historically 500–6,400+). **Direct component discounting** (800 T1 discounts 1,600 T2 to 800). Build Browser adds **ability imbue targets**, playstyle tags, & auto-sell priorities. |

### 3.4 Valorant's Asymmetric Ability Economy & Signature Recharge Rules
Four fixed kit slots prevent ability-spam chaos while preserving class identity on broke/eco rounds:
* **Basic Abilities (2 slots):** Credit-purchased charges each round → forces trade-offs vs. rifles/shields.
* **Signature Ability (1 slot):** **Free every round**, governed by role-specific refresh rules:
  1. **Time-Based Cooldowns (Initiators & Controllers):** Recon (`Sova` Recon Bolt, `Fade` Haunt) & core dome smokes (`Omen` Dark Cover, `Clove` Ruse). Riot lengthens CDs (e.g., shifting ~40s → 60s in major sweeps) to prevent repeated scanning/re-smoking within one fast execute window.
  2. **2-Kill Recharge (Duelists):** Rewards aggressive, successful entry loops over passive waiting:
     * **2-kill reset:** `Jett` (Tailwind dash), `Raze` (Paint Shells), `Phoenix` (Hot Hands), `Yoru` (Gatecrash TP).
     * **Partial refill + 2-kill full reset:** `Neon` (High Gear sprint/slide energy).
     * **Exceptions:** `Reyna` uses kill/assist **Soul Orbs** (Devour/Dismiss); `Iso`'s **Double Tap** refreshes active shield state by shooting kill-spawned orbs within the same activation loop.
  3. **Destructible & Recallable Placed Gear (Sentinels & Select Recon):** Physically exists in-world; destructible by gunfire/splash. **Safe recall** → moderate CD for rotation. **Destroyed** → harsher CD (or full-round loss for single-charge traps), rewarding attacker clearing without stripping Sentinels (e.g., Cypher Spycam) of agency for the full 100s round.
* **Ultimate Ability (1 slot):** **Ult Points** via kills, deaths, Spike plants/defuses, and map Ult Orbs.

---

## 4. Spatial Control, Deployables/Stall & Telegraph Windows

High-impact abilities, turrets, alarms, shields, traps, and dive threats are kept fair by ensuring they **slow, split, or telegraph**—giving opponents explicit reaction or resource-trade windows rather than autonomous kills.

### 4.1 Telegraph Design & Reaction Windows
| Game | Audio / Visual Telegraphs | Temporal / Exposure Windows | Environmental / Vision Gate |
| :--- | :--- | :--- | :--- |
| **Overwatch** | Distinct global ult voicelines encode team allegiance without HUD check (friendly Zenyatta *"Experience tranquility"* vs. enemy *"Pass into the iris"*; native-language enemy cues like Genji's *"Ryūjin no ken o kurae!"*). Startup delays & stance/mobility locks (Cassidy *Deadeye* slow, D.Va *"Nerf this!"* fuse). | **Cooldown Windows:** Alternating *windows of safety* (shields up, Immortality Field/Suzu ready, escape off CD) and *vulnerability*. High-level play = **cooldown baiting** & dry pushes to bait enemy ults. | Sightlines/high grounds vs. choke geometry and flanking routes. |
| **Deadlock** | Heavily telegraphed **Heavy Melee** wind-up (pierces bullet shields) vs. **timed Parry** stance (full negate + multi-second stun → fighting-game fake/bait mindgame). Floating **Soul Orbs** (Green friendly secure vs. Red-Orange enemy deny) broadcast last-hit duels. | **Walkers (T2)** feature **ground stomps, flamethrowers**, and exposed glowing **rear weakspots** punishing dive without waves and rewarding flanking. Mid-Boss contest creates decisive-fight window. | Verticality (wall jumps, slope slides, dash-jumps) + **Ziplines** (shoot, cast, boost, drop off mid-lane to ambush). |
| **League of Legends** | Skillshot wind-ups & ground outlines (Sion *Decimating Smash*, Blitzcrank hook, Lux binding). Global/semi-global audio/screen alerts (Karthus, Nocturne, Twisted Fate, Sion). | **Cooldown Exposure:** Whiffed Catcher hooks or Poke spells open multi-second punish windows. **Barrel Defusal:** Enemies can counter-hit Gangplank's Powder Kegs. | **Fog of War / Vision Control:** Warding neutralizes Artillery/Marksmen flanks; sweeping creates Assassin/Diver/Catcher ambush windows. |
| **Valorant** | Sentinels reveal timing/numbers rather than auto-killing: traps force attackers to look away to shoot wires or absorb slow/vulnerable/tag debuffs. | **Proximity Tethers:** `Killjoy` Turret/Alarmbot deactivate outside her active radius, opening weak-site timing windows. **Audio-Gated Traps:** `Deadlock` Sonic Sensors trigger *only* on sound (running/jumping/gunfire) — **Shift-walking bypasses them**. | **Physical Barriers:** `Deadlock` Barrier Mesh blocks movement, not bullets (chippable). `Vyse` Shear erupts reactively post-entry to split trailing teammates. |

### 4.2 Deployable/Stall vs. Siege & Initiator Counter-Utility
* **Valorant's Entry vs. Stall vs. Info Equilibrium:**
  * *Hard Hard-Counter (Suppression):* `KAY/O` `ZERO/point` blade immediately disables `Killjoy` turrets/bots, `Cypher` wires/cages, and `Vyse` traps.
  * *Recon & Flush:* `Sova` (`Recon Bolt`/`Owl Drone`) & `Fade` (`Haunt`/`Prowler`) locate hidden anchors and trigger traps before the Duelist swings.
  * *Flash & Concuss:* `Breach` (`Fault Line`) & `Skye` flashes displace defenders holding off-angles behind utility.
  * *Explosive Utility Clearing (`Raze`):* **Paint Shells** (cluster grenade) simultaneously destroys clustered choke setups (wires, Alarmbot/Nanoswarm nests) and flushes the Sentinel; **Blast Packs** (satchels) launch over low wires, `Vyse` Razorvines, or `Deadlock` barriers.
  * *Resource-Trading Equilibrium:* Clearing a setup costs attacker execute utility (grenade/drone/knife). If attackers clear then rotate away, the Sentinel won the trade by draining utility and buying rotation info.
* **Deadlock's Active-Item Counterplay & Anti-Snowball Loops:**
  * *Anti-Gun:* `Metal Skin` (bullet block), `Return Fire` (reflects/punishes gun carries).
  * *CC Immunity / Cleanse / Stasis:* `Unstoppable`, `Debuff Remover`, `Ethereal Shift`.
  * *Lockdown / Anti-Mobility:* `Slowing Hex`, `Knockdown`, `Silence Wave`, `Curse`.
  * *Repositioning:* `Warp Stone`, `Phantom Strike`, `Majestic Leap` (gives immobile heroes engage/escape angles).
  * *Anti-Sustain:* Anti-heal items check heavy lifesteal/regen.
  * *Objectives & Comebacks:* Tier 1 Guardians → Walkers (T2, rear weakspot) → Base Shrines (both required) → The Patron (elevated final phase). **Mid-Boss** drops **Rejuvenator** (faster respawns + buffed troopers). **Net-worth bounties** + contested **Unstable Rift** scaling resistance curb runaway snowballs.
* **Overwatch Ultimate Investment Economy:** Fast-charging tempo/pick ults (e.g., Tracer) swing skirmishes frequently, while expensive fight-resetting ults (e.g., Lúcio *Sound Barrier*, Zenyatta *Transcendence*) require extended investment—driving "spend vs. dry push" decisions.

---

## 5. Macro Team-Comp Triangles & Historical Meta Breakdowns

### 5.1 Macro Composition Archetypes

#### Overwatch — The 3-Way RPS Triangle
```text
          POKE / BUNKER (Long Range)
                 /\
      beats     /  \     loses to
    (kites)    /    \    (bypassed)
              /      \
             /________\
   BRAWL / RUSH  --->  DIVE
  (Close Sustain)     (Mobility / Isolation)
            beats (shreds isolated divers)
```
* **Poke / Bunker** (Sigma, Orisa, Widowmaker, Ashe, Hanzo, Ana, Baptiste): Controls long sightlines & chips resources. *Beats Brawl* (kites across open space); *loses to Dive* (mobility skips poke phase).
* **Dive** (Winston, D.Va, Doomfist, Genji, Tracer, Sombra, Lúcio, Kiriko): Synchronizes mobility CDs to isolate one vulnerable backliner. *Beats Poke* (closes faster than attrition); *loses to Brawl* (close-range sustain/CC shreds failed picks).
* **Brawl / Rush** (Reinhardt, Junker Queen, Ramattra, Reaper, Mei, Lúcio, Brigitte): Tight deathball (Rush uses Lúcio Speed Boost) forcing unavoidable close attrition. *Beats Dive*; *loses to Poke*.
* *Core Rule:* Teams lose by "fighting their own comp" (e.g., diving Winston + stationary Widowmaker + close-range Moira).

#### League of Legends — The 4-Archetype Strategic Matrix
| Archetype | Core Classes & Win Condition | Built-in Vulnerability & Counterplay Window |
| :--- | :--- | :--- |
| **Siege / Poke** | **Artillery Mages + Poke Marksmen + Disengage** (Xerath, Ziggs, Jayce, Varus). Chip HP from extreme range before Dragon/Baron so enemies can't contest or defend turrets. | **Flanks, Hard Engage & CD Windows.** Fragile when collapsed on; whiffed poke/disengage lets Engage run them down. |
| **Hard Engage / Wombo Combo** | **Vanguards + Divers + AoE Burst Mages** (Malphite, Jarvan IV, Rell, Orianna). Close distance explosively, stack AoE CC + burst to end fights in seconds. | **Split-pushing, Disengage/Peel & Whiffed Ults.** Telegraphed ults can be Flashed or negated by Wardens/Enchanters; stalled/spread fights waste ult windows. |
| **Pick** | **Catchers + Assassins + Semi-Globals** (Blitzcrank, Thresh, Ahri, Pyke, Twisted Fate). Deny vision, exploit fog of war to delete one isolated target → permanent 5v4 objective pressure. | **Vision Control & Grouping ("Deathballing").** Weak in straight 5v5 front-to-back vs. tanky Protect-the-Carry teams with solid wards. |
| **Protect the Carry ("Hypercarry")** | **1–2 Scaling Marksmen + Wardens + Enchanters** (Jinx/Kog'Maw + Lulu/Janna/Braum). Funnel gold into multiplicative carry, stack peel/buffs to win extended front-to-back 5v5s. | **Early Tempo & Multi-Angle Dive.** Vulnerable pre-3 items; susceptible to heavy AoE Wombo, flank Assassins/Divers splitting peel, or Siege/Pick starving early map. |

#### Valorant — The "Tac Cycle" & Round Equilibrium
No rigid class-triangle draft lock; macro flow follows **`Intel → Plan → Execute → Repeat`**. Abilities dominate *Intel/Plan/Setup*, guns resolve *Execute*. Attackers trade Initiator/Explosive utility to crack Sentinel anchor webs before committing Duelist entry; Defenders trade passive trap info/stalls to delay, drain utility, and rotate.

#### Deadlock — Dynamic Composition Adaptation
Fluid drafts avoid automatic hard-losses in hero select. Instead of swapping heroes to fix a bad triangle matchup, teams **pivot item trees** (Weapon / Vitality / Spirit) and purchase **active counter-items** mid-match to patch missing frontline, anti-gun, anti-heal, or lockdown tools.

---

### 5.2 Historical Meta Breakdowns & Structural Fixes (Case Studies)

| Game | Failure Mode / Degenerate Meta | Root Design Failure | Developer Structural Fix |
| :--- | :--- | :--- | :--- |
| **Overwatch 1** | **GOATS (3 Tanks, 3 Supports)** | Stacked Tank HP + AoE Support healing + Brigitte anti-dive completely invalidated Damage role and negated Poke/Dive burst. | **Role Queue (2-2-2 Lock):** Enforced mandatory role diversity at the matchmaking/rules layer. |
| **Overwatch 1 → 2** | **Double Shield (Sigma + Orisa)** | Overlapping barrier uptime built huge effective HP walls that shut down Poke sightlines and stalled fights into tedious attrition. | **5v5 Transition (1 Tank) & Hero Reworks:** Removed dual-tank barrier stacking outright; reworked static shield tanks (e.g., Orisa) into active brawlers. |
| **Overwatch 1 → 2** | **Bunker / Pirate Ship (Bastion + Shields + Immortality)** | Static fortified payload positions (barriers + turrets + Baptiste Immortality Field) turned single angles into zero-downtime meat-grinders. | **Barrier/Hero Reworks & Off-Angle Design:** Cut static barrier uptime, reworked Bastion out of immobile turret-camp loops, emphasized high-ground/flank geometry. |
| **Overwatch 2** | **Pre-Season 9 One-Shot / Unkillable Pocket Spiral** | High baseline healing made sustained primary fire feel worthless, forcing power budgets into cheap one-shots/extreme burst combos just to secure kills. | **Season 9 Overhaul:** +15%–20% global HP, expanded attack hitboxes, **20% DPS healing reduction passive**, and universal delayed out-of-combat regen. |
| **Valorant** | **Chamber Economy-Bypass Meta** | Free pocket Sheriff + independent Sniper ultimate allowed Chamber to ignore credit/eco constraints while holding flank traps. | **Economy & Power-Budget Re-anchoring:** Dragged kit back toward standard credit economy rules and enforced tighter trap-range limits. |
| **Valorant** | **Initiator / Utility Spam Creep** | Short signature cooldowns (~40s) allowed repeated recon scans and re-smokes across multiple chokes inside one fast phase. | **Signature Cooldown Lengthening:** Swept standard utility/Initiator timers upward (e.g., ~40s → 60s), forcing decisive commits or slower defaults. |
| **Deadlock** | **Classic 4+4+4+4 Flex Slot Lockout** | Teams falling behind failed to kill Walkers, missing Flex Slots and becoming hard-blocked from buying needed off-axis counter-items (e.g., extra Vitality). | **12 Universal Slots + Non-Linear Tree Scaling:** Removed color slot locks; moved passive tree bonuses to cumulative soul spend with diminishing returns on mono-tree stacking. |
| **League of Legends** | **"Disruptor" Label Confusion & Masked Weaknesses** | Messy overlapping subclass definitions blurred counterplay; overloaded champions covered their own intended weaknesses, breaking draft counters & creating frustration design. | **2017 Subclass Overhaul** (dissolved Disruptor, formalized Catchers vs. Enchanters) + strict **intentional weakness sharpening** rather than flattening stats. |

---

## 6. Cross-Game Synthesis Takeaways

1. **Non-Overlapping Sub-Roles Force Team Interdependence:** Whether via hard locks (OW 1-2-2), draft niches (LoL Vanguards vs. Wardens; Valorant Dome vs. Wall Smokers), or emergent scaling (Deadlock), healthy rosters make teammates solve *different* problems rather than stacking one optimal stat.
2. **Diminishing Returns Outperform Hard Caps When Swaps Don't Exist:** In no-swap games like *Deadlock*, rigid slot locks starve behind teams of counterplay; universal slots paired with non-linear tree bonuses preserve build tradeoffs while keeping adaptation open.
3. **Every Economy Needs an Anti-Spam Release Valve:** Cooldown lengthening (Valorant 40s→60s), credit-bought Basic slots, 2-kill Duelist resets, OW's S9 20% heal-cut + HP inflation, and LoL's whiffed-skillshot exposure windows all prevent defensive/utility loops from turning matches into stalemates.
4. **Telegraphs & Destructibility Convert Lethal Power into Dialogue:** Global voicelines (OW), wind-up animations (LoL/OW), Heavy Melee vs. Parry (Deadlock), and shootable/recallable/audio-gated traps (Valorant) ensure strong abilities create *decisions* rather than unpreventable deaths.
5. **Structural Problems Require Structural Fixes:** When metas break the core RPS triangle (GOATS, Double Shield, Chamber eco bypass, Deadlock Flex lockouts), minor number tweaks fail—developers must intervene at the **rules, slot, cooldown-tier, or economy layer**.
