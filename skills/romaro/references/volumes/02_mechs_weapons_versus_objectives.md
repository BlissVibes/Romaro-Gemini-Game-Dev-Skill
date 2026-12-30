# Volume 2: Mech Scale, Tactical Sandbox, Asymmetric Versus & Objective Economy Reference Document

> **Games/Franchises Compared:** **Titanfall 2** · **Pacific Rim** · **Gears of War 2 & 3** · **Left 4 Dead 1 & 2** · **Star Wars Battlefront (2015 / II 2017)** · **Battlefield (*Conquest*, *Breakthrough*, *Rush*)**  
> **Companion Document:** Volume 1 (`02_helium_assembled_design_doc.md` — Overwatch, Deadlock, League of Legends, Valorant)  
> **Purpose:** Side-by-side reference covering mech specialization & dual-scale geometry, cover-shooter weapon/reload/fortification sandboxes, asymmetric co-op-to-versus design, multi-stage objective chains, and non-fragger logistics scoring economies.

---

## 1. Executive Matrix (6 Titles / Franchises)

| Design Dimension | **Titanfall 2** | **Pacific Rim** *(Visual/Role Ref)* | **Gears of War 2 & 3** | **Left 4 Dead 1 & 2** | **Star Wars Battlefront (2015 / II)** | **Battlefield (*Conquest / Breakthrough / Rush*)** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Fantasy & Scale** | Dual-scale parkour Pilots + 7 specialized Titans sharing porous maps | Multi-story Jaegers with form-follows-function silhouettes | 3rd-person cover shooter + Horde 2.0 wave-defense fortifications | 4-Survivor Co-op vs. 4-Special Infected asymmetric Versus | 40-player asymmetric objective chains + purchasable Reinforcements/Heroes | Large-scale combined-arms territory & sector tug-of-war |
| **Class / Archetype Split** | 3 chassis weights (**Stryder / Atlas / Ogre**) × 7 distinct Titan kits + Pilot mobility | 4 core Jaeger roles (Mark-1 Bunker Tank, Mark-4 Multi-Arm Agile, Mark-3 All-Rounder, Mark-5 Fast Assault) | Weapon-defined roles (Rifle Stopping Power, CQB Burst, Precision, Anti-Cover Siege) + Horde fortifications | 6 Special Infected (4 hard-pin disablers, 1 anti-bunker AoE, 1 vision/horde disruptor) | Trooper classes (incl. Officer buffs) → Vehicles → Reinforcements → Heroes/Villains | Combat + Logistics classes (**Support**, **Engineer**, **Recon**) with scoreboard parity |
| **Signature Economy / Resource** | **Titan Meter** + **Battery Rodeo** (steal/carry/deliver) + Ion shared energy / Monarch 3-stage Upgrade Core | Visual armor/limb/mount tradeoffs (speed vs. soak vs. reach) | **Active Reload** ("hot shots" / jam risk) + **Horde 2.0 Cash** (fortify / repair / Silverback upkeep) | **AI Director Pacing** (punctuated equilibrium peaks) + **Ghost Spawn LoS** rules | **Battle Points (BP):** Match-scoped currency, 2x survival multiplier at 1,000 score, ~1/10th Hero BP throttle | **Ticket Bleed / Limited Respawns** + continuous **micro-payout ticks & Ribbons** |
| **Primary Spatial / Anti-Stalemate Valve** | **"Swiss Cheese" 3-tier geometry** separating Pilot parkour interiors from Titan lanes | Center of gravity, limb count, & concealed vs. external weapon mounts | **Stopping Power** (slows rushers) + **Anti-Cover Ordnance** (*Digger*, *Boomshot*, *Mortar*, *Ink/Incendiary*) + Boss Waves (every 10th) | **Spitter acid** (anti-closet/corner camping) + **Charger bowling** + strict isolation lethality | **Phase shifts** (Uplink → Y-Wing → AT-AT; Ground → Ship Boarding → Core w/ loopback) | **Contested freeze**, **back-capping** (*Conquest*), or **sector boundary resets** (*Breakthrough* / *Rush*) |
| **Counterplay / Telegraph Model** | Directional shields vs. *Phase Dash* / *Hover* / *Vortex Shield* catch-and-return; glowing green Battery carrier | Reactor decoy towers, visible weapon housings, silhouette readability | *Torque Bow* charge whine/glow; loud Active Reload jam; *Boomshield* choke physics | Audio cues, parabolic **Hunter pounce (1–25 impact)**, shove/dead-stop peel, identical Co-op→Versus kits | Objective activation decoupled from damage execution; kill/assist BP equivalence (100 BP) | Clear zone boundaries, spotting/sensor intel networks, under-fire repair prioritization |

---

## 2. Mech Specialization, Silhouette & Dual-Scale Map Geometry

### 2.1 *Titanfall 2* — Chassis Weight & Health/Mobility Matrix
Seven Titans sit on three physical chassis weights that establish a strict **HP vs. Dash economy** (bars = 2,500 HP each, excluding Doomed state):

| Chassis | Base Health (excl. Doomed) | Base Dashes & Recharge | Design Role | Titans |
| :--- | :--- | :--- | :--- | :--- |
| **Stryder** | **7,500 HP** (3 bars of 2,500) | **2 base dashes** (fast recharge) | Glass cannon / flanker / sniper; avoids sustained trades | Northstar, Ronin |
| **Atlas** | **10,000 HP** (4 bars of 2,500) | **1 base dash** (2 with *Turbo Engine*) | Mid-line generalist / area anchor / scaler | Ion, Tone, Monarch |
| **Ogre** | **12,500 HP** (5 bars of 2,500) | **1 base dash** (slow recharge) | Heavy anchor / lane-denial / sustained suppression | Scorch, Legion |

### 2.2 *Titanfall 2* — All 7 Titans: Defensive Economies & Matchup Loops

| Titan (Chassis / HP / Dash) | Primary Weapon | Defensive Mechanic | Tactical & Ordnance | Core Win Condition | Strong Matchups vs. Vulnerable To |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ion** *(Atlas · 10,000 HP · 1 Dash)* | *Splitter Rifle* (full-auto plasma; alt-fire 3-way horizontal spread using energy) | *Vortex Shield* (energy-drained barrier; catches hitscan/projectiles & fires them back) | *Tripwire* (3 linked proximity laser mines) · *Laser Shot* (instant hitscan crit beam) | *Laser Core* (continuous high-dmg chest beam) | **Shared single regenerating energy pool** trades block vs. poke. **Beats:** Legion & Tone (catches *Predator Cannon* / *Tracker Rockets*). **Loses to:** *Ronin* / pressure punishing empty energy. |
| **Scorch** *(Ogre · 12,500 HP · 1 Slow Dash)* | *T-203 Thermite Launcher* (single arcing bouncing grenade leaving fire pools) | *Thermal Shield* (flame gauntlet melts hitscan/projectiles to zero + heavy close burn) | *Incendiary Trap* (ignitable gas canisters) · *Flame Wall* (linear ground fire wave) | *Flame Core* (screen-wide ground fire wave; instant doom/kill) | Short-range choke/trap-stacking specialist. **Hard-counters:** *Ronin* & close brawlers. **Hard-countered by:** *Northstar* & open-lane pokers. |
| **Northstar** *(Stryder · 7,500 HP · 2 Fast Dashes)* | *Plasma Railgun* (ADS-charged precision crit sniper) | *Tether Trap* (floor mines anchoring enemy Titans & disabling dashes) | *Hover* (vertical peek over cover/*Particle Walls*) · *Cluster Missile* (sub-munitions for denial/Pilot clear) | *Flight Core* (elevated downward tracking-rocket barrage) | Zero damage-blocking shield; survives via mobility/verticality/tethers. **Beats:** *Scorch* & *Tone* (*Hover* angles). **Loses to:** *Ronin* (*Phase Dash* past tether) & sustained hitscan (*Legion* / *Monarch*). |
| **Ronin** *(Stryder · 7,500 HP · 2 Fast Dashes)* | *Leadwall* (high-spread pump Titan shotgun) | *Sword Block* (**70% damage reduction from ANY angle**, incl. partial Core mitigation; cannot fire while blocking) | *Phase Dash* (brief invulnerable/invisible pass-through TP) · *Arc Wave* (ground shockwave; slows, drains energy/shields, disrupts HUD) | *Sword Core* (empowered melee, speed boost, rapid *Phase Dash* recharge) | Hit-and-run assassin mitigating 7,500 HP via 360° % DR + i-frames. **Beats:** *Tone* & *Northstar*. **Hard-countered by:** *Scorch*. |
| **Tone** *(Atlas · 10,000 HP · 1 Dash)* | *40mm Tracker Cannon* (semi-auto; hits build locks) | *Particle Wall* (stationary one-way energy barrier; blocks incoming, passes outward) | *Sonar Lock* (wall-reveal pulse + adds lock) · *Tracker Rockets* (homing salvo on full locks) | *Salvo Core* (crosshair-guided airborne rocket swarm) | Cadence burst trader (*40mm → Lock → Rockets*). **Strong in:** static mid-range duels. **Loses to:** *Ronin* (*Phase Dash*), *Northstar* (*Hover*), *Ion* (*Vortex Shield* returns rockets). |
| **Legion** *(Ogre · 12,500 HP · 1 Slow Dash)* | *Predator Cannon* (rotary minigun w/ spin-up & huge sustained DPS) | *Gun Shield* (barrel-mounted frontal kinetic shield active while firing) | *Mode Switch* (**Close-Range** vs. **Long-Range** ballistics) · *Power Shot* (wide knockback blast vs. precision heavy shot) | *Smart Core* (auto lock-on to visible enemies, incl. weak spots/peeks) | Walking gun platform winning raw DPS races at cost of mobility. **Beats:** exposed Stryders / *Monarch* / open lanes. **Hard-countered by:** *Ion* (feeds *Vortex Shield*). |
| **Monarch** *(Atlas/Vanguard · 10,000 HP [4 normal + 1 doomed] · 1 Dash)* | *XO-16 Chaingun* (40-rd accurate auto rifle vs. Pilots & Titans) | *Energy Siphon* (slows enemy + steals/generates personal shield; more vs. armored Titans) | *Rearm* (resets CDs on **Dash**, *Energy Siphon*, & *Rocket Salvo* → chained double-dash or quad-dash w/ *Turbo Engine*) · *Rocket Salvo* | *Upgrade Core* (**3-stage permanent progression**; each use restores shields + picks 1 upgrade; past Stage 3 keeps replenishing shields) | **Stage 1:** *Arc Rounds* (bigger mag, drains shields/*Vortex*), *Missile Racks* (2× *Salvo*), *Energy Transfer* (heals ally shields). **Stage 2:** *Rearm & Reload*, *Maelstrom* (buffed Electric Smoke), *Energy Field* (AoE *Siphon*). **Stage 3:** *XO-16 Accelerator*, *Multi-Target Missile System*, *Superior Chassis* (removes crit spot + high-durability armor). |

### 2.3 Dual-Scale Map Geometry & Battery Rodeo Logistics (*Titanfall 2*)
* **Segregated-Yet-Intersecting Two-Scale Spaces:** Every structure serves two functions simultaneously:
  * **Titan Scale:** Wide streets, courtyards, plazas, and bridges form **Titan Lanes** where buildings act as waist-to-shoulder cover and tactical canyons.
  * **Pilot Scale:** Those same buildings form vertical parkour gyms—rooftops, interior catwalks, overhangs, vents, and elevated ledges inaccessible to Titans—preventing instant sightline deletion while enabling ambush angles.
* **"Swiss Cheese" Porous Architecture:** Well-regarded maps (*Eden*, *Angel City*, *Glitch*) perforate buildings with **aligned windows, doorways, grates, skylights, and open roofs** so Pilots chain wall-runs *through* interiors without losing speed. Failure maps (*Crash Site*, *Complex*) pinch both scales into narrow shared corridors, trapping Pilots in accidental Titan splash.
* **3-Step Battery / Rodeo Objective Loop** *(replaces TF1 direct chassis-shooting rodeo)*:
  1. **Battery Pull (High-Risk Extraction):** First rodeo rips out an enemy Titan's **Battery** (strips shields + chunk HP dmg); subsequent rodeos drop a grenade in the open port.
  2. **Exposed Carry:** Glowing green Battery turns the Pilot into a high-visibility mobile objective escaping via Pilot-only "Swiss cheese" lanes.
  3. **Team Support / Delivery:** Inserting into a friendly Titan restores HP/grants overshield + accelerates the Pilot's own Titan meter (or saves for their fresh drop). Discourages passive Titan camping and turns Pilots into field medics.

### 2.4 *Pacific Rim* — Functional Silhouette & Visual-Telegraph Rules
Jaegers enforce **form-follows-function** readability before the first punch:

| Jaeger | Gen / Role | Silhouette & Proportions | Armor Strategy | Weapon Mounting & Visual Telegraph |
| :--- | :--- | :--- | :--- | :--- |
| **Cherno Alpha** | Mark-1 Heavy Bunker Tank | Boxy, monolithic, top-heavy, broad-shouldered, low-slung thick limbs (walking submarine/bunker) | Extreme thick blast-plating on upper torso/shoulders for static soak | External pneumatic pile-bunker fists + thermal venting; **decoy top tower houses reactor while pilots sit armored deep in chest** |
| **Crimson Typhoon** | Mark-4 Agile Multi-Arm Melee | Slender, lithe, elongated limbs, **tri-radial symmetry (3 arms)** | Lightweight composite plating trading soak for acrobatics/parrying/rotation | 3 independent arms w/ palm plasma cannons + **high-frequency rotating saw blades**; sleek single central visor |
| **Gipsy Danger** | Mark-3 Balanced All-Rounder | Classic heroic humanoid: broad shoulders, defined waist, long stride legs | Dual-layer titanium-obsidian hull protecting dual-core chest reactor; detachable head pod | Hybrid **forearm plasmacasters** + **retractable elbow molecular swords** |
| **Striker Eureka** | Mark-5 Fast Assault / Finisher | Tall, athletic V-taper torso, slender waist, angular fighter-jet geometry | Lightweight ultra-dense carbon-nanotube / steel-composite alloy | Flush **chest-mounted rapid-fire assault cannons / missile battery** + **retractable forearm execution blades**; predatory head |

*Transferable Silhouette Rules:* (1) **Center of Gravity & Limb Thickness** = tanking vs. lunge speed; (2) **Symmetry & Limb Count** = combat cadence (tri-radial = multi-angle flurry); (3) **Armor Concentration** telegraphs real vs. decoy weak spots; (4) **External vs. Retractable Mounts** separate blunt brawlers from aerodynamic finishers.

---

## 3. Infantry Weapon Envelopes, Active Reloads & Destructible Fortifications (*Gears of War 2 & 3*)

### 3.1 Weapon Role Triangle & Cover-Shooter Tension (GoW2 → GoW3)
| Role Category | Weapons | Core Design Function | GoW2 → GoW3 Structural Fix |
| :--- | :--- | :--- | :--- |
| **Rifle Stopping Power** | **Lancer**, **Hammerburst**, **Retro Lancer** | Decelerates open-lane Roadie Runners under fire, enforcing cover-to-cover movement & crossfires. | GoW2 Lancer had heavy hip-fire spread + weak bullets/netcode → Gnasher rushers ignored fire. GoW3 made stopping power reliable and split 3 distinct starting rifles: **Lancer** (balanced auto/chainsaw), **Hammerburst** (semi-auto mid/long precision), **Retro Lancer** (high stopping power + bayonet charge, heavy recoil). |
| **Close-Quarters Burst** | **Gnasher**, **Sawed-Off Shotgun** | High-lethality CQB "gib" threat in cover pockets/flanks; forces rifles to hold sightlines. | GoW2 Gnasher had "blank" hit-reg yet dominated because rifles couldn't slow rushes. GoW3 tightened Gnasher hit-reg/spread while balancing with strong rifle stopping power (forcing wall-bouncing/smoke setups). Added **Sawed-Off** (1-shell chamber, multi-kill wide point-blank cone, very long reload — high-risk/high-punish). |
| **Telegraphed Precision** | **Longshot**, **Torque Bow** | High-skill single-pick power weapons holding mid/long lanes with narrow counterplay windows. | **Longshot** rewards headshots on peeks. **Torque Bow** pairs lethal explosive arrows with audible **charge whine & visible bowstring/tip glow** so targets duck or bait release timing. |
| **Cover-Flushing Siege** | **Boomshot**, **Digger Launcher**, **Mortar**, **Ink / Incendiary Grenades** | Break stalemates and punish entrenched chest-high-wall campers. | Added **Digger Launcher** (burrowing projectile tunneling *under* cover to detonate beneath/behind campers) alongside splash *Boomshot*, arcing *Mortar*, and DoT *Ink/Incendiary*. |

### 3.2 Active Reload Risk/Reward & Anti-Exploit Normalization
Turns reload downtime into a live execution check: hitting the sweet spot gives a fast reload + tactical buff; missing **jams the weapon** with extended downtime and loud audio/animation cues opponents push.
* **GoW2 Failure:** Flat damage bonuses allowed **"pre-active" exploits** (dumping bullets in spawn to enter fights pre-buffed).
* **GoW3 Normalization:** Converted into **"hot shots"** (only freshly loaded rounds, no early-reload stacking) tuned to each weapon's bottleneck:
  * **Lancer / Retro Lancer / Gnasher:** Bonus damage per active round.
  * **Hammerburst / Boltok:** Increased **rate of fire** instead of raw bullet damage.
  * **Torque Bow:** Faster **arrow charge time** (compresses telegraph window).

### 3.3 Planted Boomshields & Horde 2.0 Fortifications (GoW3)
* **Planted Boomshields:** Enemy/map heavy ballistic shields plant into ground as movable waist-high micro-cover blocking doorways/stairwells, forcing AI to path around or spend time clearing.
* **Fortification Tiers & Roles:**
  * **Barriers** *(Spike → Razor Wire → Electrified Fence → Laser; Short/Long)*: Channel pathing, slow rushers, chip/stagger light threats.
  * **Decoys** *(Standee/Dummy → Explosive/Boombox Dummy)*: Draw AI aggro off players/turrets; top tier detonates on death punishing heavies.
  * **Auto-Turrets / Sentries** *(Light → Heavy → Static)*: Automated perimeter DPS staggering swarmers (Tickers/Polyps) + Tac-Com spotting.
  * **Manned Turrets** *(Retro Lancer → Lancer → Troika → Armored Troika)*: High-DPS player-operated emplacements.
  * **Silverback Exo-Suit** *(unlocked via Barrier upgrade path; high upfront cost, rocket upgrades)*: Mobile minigun + rocket mech balanced by expensive repair upkeep under focus fire.
* **Boss Wave Pressure & Repair Economy:** Every **10th Wave (10, 20, 30, 40, 50)** spawns apex threats (*Berserkers, Brumaks, Corpsers, Lambent Berserkers*) tuned to smash static fortifications. High-tier repairs drain cash needed for ammo/upgrades/Silverback upkeep, forcing deliberate triage when flanks collapse.

---

## 4. Asymmetric Co-op & 2-Sided Versus Architecture (*Left 4 Dead 1 & 2*)

### 4.1 Special Infected Pin, Peel, Displacement & Anti-Bunker Synergy
4 of the 6 Special Infected impose **complete loss of player agency** until rescued by an ally—making spatial cohesion mathematically mandatory:

| Special Infected | Primary Role | Core Mechanics & Exact Numbers | Counterplay & Multi-Vector Synergy |
| :--- | :--- | :--- | :--- |
| **Hunter** | **Stealth Ambush & Burst Pin** | Crouches/crawls silently or perches high for parabolic pounce. **Impact scales 1–25 damage** by leap distance/height/arc velocity; **pin deals 5 dmg / 0.5s (10 DPS)** until cleared. | Zero self-peel; ally must shove (melee bash) or kill. Dead-stop melee interrupts leap. Turns verticality (rooftops/scaffolding) into damage multiplier. |
| **Smoker** | **Long-Range Pull & Isolation** | Long-range tongue yank: **3 DPS while dragging**, **5 DPS once constricted/stationary**. | Punishes trailing stragglers/ledge-peeks; drags victims into kill zones/drops. Clear by shooting tongue, shoving victim, or killing Smoker. |
| **Charger** | **Line-Breaker & Initiator** | Bowls straight through formations (stumble bystanders), carries primary target (**10 impact dmg**) + **15 dmg per repeated slam**. | Breaks tight hallway clumping; **cannot be quick-shoved off** — requires focus fire. Sets up stationary Spitter acid + scatter pins. |
| **Jockey** | **Displacement & Secondary Pin** | Leaps onto Survivor's head and steers them away from cover/allies (toward ledges, hazards, acid, ambushes). | Abducts would-be rescuers *away* from pinned allies or steers into fire/acid. |
| **Spitter** | **Anti-Bunker Area Denial** | Launches acid glob pooling across floors with rapidly escalating AoE DoT. | Added in L4D2 specifically to kill L4D1 **"closet/corner camping"**. Force-multiplies stationary pins (Hunter/Smoker/Charger) forcing rescuers to eat acid or lose teammate. |
| **Boomer** | **Vision Denial & Horde Trigger** | Low-HP disruptor; bile vomit & death burst blind HUD/screen and spawn Common horde prioritizing biled targets. | Masks audio/visual cues for Hunters/Chargers, induces friendly-fire panic, swamps rescuers reaching pinned allies. |

### 4.2 Co-op-to-Versus Parity, Ghost Spawning & Director Pacing
* **Identical Kits Across Human & AI Control:** Campaign Co-op (AI SI) and 2-Sided Versus (human SI) share the **exact same SI kits, HP pools, pin rules, and damage numbers**. Players learn audio cues, shove timing, Hunter dead-stops, and tongue cuts organically in Co-op before facing coordinated human ambushes.
* **Ghost Spawn & Strict Line-of-Sight (LoS) Rules:** Human SI move ahead in **Ghost state** to scout and pick angles, but **cannot materialize within any Survivor's direct FoV or tight proximity LoS check**. Eliminates unfair pop-ins while rewarding map blind-spot mastery.
* **Synchronized Wipe Loop:** Solo pins facing 4 grouped Survivors die in <1 second. Wipes chain strikes: *Boomer bile (blind + horde) → Charger scatter/pin → Spitter acid on pin/rescue choke → Smoker/Hunter/Jockey lock rescuers*.
* **AI Director Pacing (Punctuated Equilibrium):** Alternates quiet exploration with sharp horde/SI cluster peaks tuned dynamically to Survivor HP, cohesion, and progress—relentlessly exploiting stragglers caught alone.

---

## 5. Macro Objective Chains & Support/Logistics Scoring Economies

### 5.1 *Star Wars Battlefront* — Multi-Stage Objective Chains (40-Player Modes)
Decouples **objective activation** (territory/consoles/disruptors) from **damage execution** (boss/core vulnerability windows) so kills only win when converted into objective states:

| Mode | Topology | Stage Progression Chain | Structural Design Takeaway |
| :--- | :--- | :--- | :--- |
| **Walker Assault** *(SWBF 2015)* | Asymmetric timed escort / shield-break | 1. Hold/activate **communication uplinks** → 2. Queue **Y-Wing bomber** runs → 3. Temporarily strip AT-AT shields for timed DPS window before transport reach. | Prevents pure TDM by separating zone control from damage execution. |
| **Galactic Assault** *(SWBF II 2017)* | Linear multi-stage escalation | Pick up/fire **Ion Disruptors** at transports → **hack terminals / override codes** → **defend/destroy final interior core**. | Escalates scale smoothly from open vehicle lanes to dense infantry interiors. |
| **Capital Supremacy / Supremacy** *(SWBF II 2017)* | Sandbox + Ship Boarding loopback | **Phase 1 (Ground):** Capture Command Posts → **Phase 2 (Boarding):** Hack ship consoles (open doors) → destroy/plant **generator core**. *Loopback:* Failed breach returns match to Ground phase. | Fuses non-linear conquest with high-stakes demolition; bounce-back prevents one lost phase from abruptly ending matches. |

### 5.2 *SWBF II* Battle Points (BP) Economy & Anti-Snowball Throttling
Decouples **match-scoped spendable power (BP, resets every match)** from **persistent XP/Scoreboard**:
* **Income & Support Parity:**
  * *Objective Chunks:* High flat BP payouts for Command Posts, terminals, Ion Disruptors + passive defense ticks.
  * *Kill / Assist Equivalence:* Elimination assists grant the **exact same base BP as a full kill (100 BP in Galactic Assault)**—eliminating "kill steal" resentment.
  * *Support Auras:* Officer *Battle Command* buffs & *Officer's Presence* Star Card earn passive BP from nearby/buffed ally damage.
  * *Economic Star Cards:* e.g., *Bounty Hunter* multiplies BP gain percentage early.
* **The 2x Survival Multiplier:** Earning **1,000 cumulative Score in one life** as a standard trooper unlocks **2x BP gain** for the rest of that life (e.g., 500 BP action → 1,000 BP). Rewards smart survival + objective stacking **without distorting leaderboard score**.
* **Tiered Spend Ladder:**
  * **Entry Vehicles / Speeders:** ~200+ BP (early force multiplier / score farming).
  * **Special Reinforcements:** **1,000–2,000 BP** (Aerials, Enforcers like Clone Commandos/B2 Super Battle Droids, Infiltrators).
  * **Heroes & Villains:** **4,000 BP** standard.
* **Hero BP Penalty (Anti-Snowball Throttle):** While playing a Hero, BP generation drops dramatically (**often ~1/10th of standard trooper rate**), while scoreboard tracking remains normal—stopping top players from monopolizing Heroes indefinitely and rotating objective/support troopers into power roles.

### 5.3 *Battlefield* — Territory / Sector Tug-of-War & Non-Fragger Scoreboard Parity
| Feature | **Conquest** *(Non-Linear Sandbox)* | **Breakthrough** *(Linear Front)* | **Rush** *(Linear Demolition)* |
| :--- | :--- | :--- | :--- |
| **Topology** | Fixed lettered flags (A, B, C, D...) | Sequential sectors w/ 1+ linked capture zones | Sequential sectors w/ 2 destroyable **M-COM stations** |
| **Objective Rule** | Stand in zone; speed scales w/ player count (capped). Enemy presence **contests & freezes** progress. | Capture **all** zones in active sector to force defender retreat. | Arm M-COM explosives + hold countdown; defenders can defuse. |
| **Win / Attrition** | Majority flags trigger **ticket bleed** on enemy reinforcements. | Attackers share limited ticket pool; sector capture replenishes/advances, locking old zones OoB. | Attackers spend limited respawn tickets (unrevived deaths drain); defenders have infinite respawns, retreat per sector. |
| **Anti-Stalemate Valve** | Broad spawn graph (HQ, owned flags, squad) enables **back-capping** rear flags to break center meatgrinders. | Dynamic frontline spawns; sector capture shifts OoB boundaries forward to reset trapped fronts. | Pushing spawns per destroyed sector flips macro push→micro M-COM defense continuously. |

**Non-Fragger Logistics Scoring (Competing at Top of Scoreboard):**
* **Support (Resupply & Suppression):** Ammo crates/pouches award points on every ally reload/resupply; sustained LMG fire awards **Suppression Assists** when allies kill suppressed foes.
* **Engineer (Vehicle Sustain):** Repair Tool generates continuous score ticks on tanks/transports/aircraft—especially **under active fire**.
* **Recon (Intel Network):** Manual spotting + gadgets (*Motion Sensors, T-UGS*) award **Spot Assists** on ally eliminations.
* **Milestone Ribbons:** Thresholds trigger mid-match Ribbons (*Wingman/Loyalty*, *Mechanic*, *Intel*) awarding bonus XP + assignments—letting pure logistics players match or exceed high-K/D fraggers.

---

## 6. Cross-Volume Synthesis Principles (Transferable Patterns)

1. **Enforce Physical & Economic Tradeoffs via Weight Classes:** Whether Stryder/Atlas/Ogre (7,500 / 10,000 / 12,500 HP vs. 2 / 1 / 1 slow dashes) or Jaeger silhouettes (Cherno decoy reactor vs. Striker V-taper), players should read combat envelopes at a glance before trading fire.
2. **Use Dual-Scale & Porous Geometry for Mixed-Scale Combat:** Separating high-speed infantry interiors ("Swiss cheese") from wide vehicle/mech lanes—connected by logistics objectives like TF2's 3-step Battery Rodeo—prevents instant sightline deletion while making both scales interdependent.
3. **Every Defensive Tool Needs an Explicit Counter-Geometry Key:** Strong cover + stopping power stalls without burrowing/arcing/splash ordnance (*Digger*, *Boomshot*, *Mortar*); corner-camping stalls without *Spitter* acid or Boss Waves; static shields stall without *Hover*, *Phase Dash*, or *Vortex Shield*.
4. **Normalize Skill Checks Inside Downtime & Shared Kits:** *GoW3* Active Reload "hot shots" prevent pre-buff exploits while creating micro-drama inside reloads; *L4D* sharing identical SI kits between Co-op AI and Versus humans turns campaign play into competitive onboarding.
5. **Pay Currency for Logistics & Throttle Apex Monopolies:** Equal kill/assist BP (100 BP), 2x survival BP multipliers, ~1/10th Hero BP throttling (*SWBF II*), and tick-based resupply/repair/spot scoring + Ribbons (*Battlefield*) ensure non-fragger support players power the team economy without creating runaway K/D snowballs.
