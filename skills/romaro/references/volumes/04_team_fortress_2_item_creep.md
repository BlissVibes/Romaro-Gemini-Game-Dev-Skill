# Volume 4: *Team Fortress 2* Class Architecture & Unlockable Item-Creep Postmortem

> **Companion Documents:** Volume 1 (`02_helium_assembled_design_doc.md` — Overwatch, Deadlock, League of Legends, Valorant) · Volume 2 (`02b_helium_assembled_action_asymmetric_objectives.md` — Titanfall 2, Pacific Rim, Gears of War 2/3, Left 4 Dead 1/2, Star Wars Battlefront, Battlefield) · Volume 3 (`02c_helium_game_design_theory_and_economies.md` — Economy Theory, Pools & Map Topologies)  
> **Scope:** Synthesizes *Team Fortress 2*'s 2007 launch 9-class architecture (SIGGRAPH 2007 readability rules, HP/speed budgets, ÜberCharge & 3-building Engineer logistics), a complete failure-mode postmortem of post-launch unlockable item creep & competitive whitelists (6v6 vs. Highlander), cosmetic readability erosion, and Sketchfab 3D asset registry metadata notes for *The Matrix* APU and Sentinel models.

---

## 1. Executive Summary Matrix: 2007 Stock Discipline vs. Unlockable Erosion

| Design Layer | **2007 Launch Architecture** | **Post-Launch Unlockable / Cosmetic Erosion** | **Structural Lesson / Competitive Response** |
| :--- | :--- | :--- | :--- |
| **Visual Readability** | Leyendecker/Rockwell commercial illustration aesthetic; muted earth-tone maps + sharp RED/BLU accents; rim lights & stylized value ramps (SIGGRAPH 2007) | Oversized hats, animal heads, full-body suits, neon paints, & floating **Unusual** particle noise | Sub-second silhouette/threat identification degrades into guesswork when cosmetics obscure posture, head hitboxes, and team contrast. |
| **Weapon-to-Threat Contract** | Fixed stock loadouts: seeing a class silhouette *immediately* communicated exact range, DPS, HP, & mobility | Single-slot swaps erased core weaknesses (*Razorback*, *DDS*, *Jaratewacka*, *Demoknight* shields, *Spy-cicle + Dead Ringer*) | Swapping out a class's intended counter inside one passive/secondary slot breaks asymmetric interdependence. |
| **Destructible Stall Balance** | Sentry Gun countered cooperatively via Spy Sapper, indirect Demoman arcs, Sniper/Soldier focus, or Medic ÜberCharge | **Wrangler** (66% shield, >600+ / ~648 EHP, 2× fire rate, unlimited manual range), **Rescue Ranger** remote heal/haul, **Short Circuit** projectile deletion, **Gunslinger** 100-metal mini-sentries | Aggressive **6v6 bans** (*Wrangler, Rescue Ranger, Short Circuit*); even Highlander (9v9 w/ permanent Spy/Sniper/Demo) restricts extreme spam deletion. |
| **Macro Meter Integrity** | **Medic ÜberCharge** (100% build via healing; **100% lost on death**) creates high-stakes drop/push macro pacing | **Pomson 6000** drained Über/Cloak at range; **Vita-Saw** passively retained up to 20% Über on death (-10 HP) forcing mirror locks | Never let passive items insure against losing macro meters or let spam projectiles erase hard-earned charges from safety. |
| **Movement-Shooter Contract** | Fragile high-speed flankers (Scout 133%) & blast-jumping verticality (Soldier) countered by aim & positioning | **Sandman** full ranged stun; **Natascha** hitscan movement slow | Hard stuns and on-hit slows violate movement-shooter skill expression; *Sandman* was gutted down to a minor utility slow. |

---

## 2. The 2007 9-Class Launch Architecture

Released in *The Orange Box* (2007) alongside Valve's Developer Commentary and SIGGRAPH 2007 paper (*"Illustrative Rendering in Team Fortress 2"* by Jason Mitchell, Moby Francke, and Dhabih Eng), *TF2* achieved lasting clarity through three pillars:

### 2.1 Silhouette, Palette & Sub-Second Readability Rules
* **Commercial Illustration Rendering:** Inspired by J.C. Leyendecker and Norman Rockwell—desaturated earth-tone environments paired with high-contrast RED vs. BLU team accents, **rim highlights**, and stylized value ramps (no harsh black outlines).
* **Sub-Second Identification:** Exaggerated proportions, postures, and gear silhouettes (e.g., Heavy's massive barrel-chested bulk vs. Scout's thin, lanky frame) let players read **class, hitbox, orientation, and threat level** in a fraction of a second at any distance.
* **Fixed Weapon-to-Threat Encoding:** In 2007, seeing a class silhouette automatically told you its exact effective range, damage profile, HP pool, and mobility budget.

### 2.2 Strict HP / Speed / Role Power Budgets
*(Speeds expressed relative to 100% standard base speed)*

| Category | Class | Max HP | Base Speed | Core Role & Range/Utility Contract |
| :--- | :--- | :---: | :---: | :--- |
| **Offense** | **Scout** | 125 | 133% | Fastest flanker; captures points/payloads at **2× rate**; deadly point-blank scattergun, fragile in sustained fights. |
| **Offense** | **Soldier** | 200 | 80% | Versatile frontliner; trades ground speed for explosive rocket-jump verticality & mid-range splash. |
| **Offense** | **Pyro** | 175 | 100% | CQB ambush & spy-checking specialist; airblast (added post-launch to stock) reflects projectiles & splits Über pairs. |
| **Defense** | **Demoman** | 175 | 93.3% | Indirect-fire explosive & area-denial specialist (grenades + stickybomb traps); lacks hitscan, vulnerable to CQB rushdown. |
| **Defense** | **Heavy** | 300 | 77% | Slowest class, highest HP; sustained close/mid hitscan suppression; vulnerable to Sniper sightlines & Spy backstabs. |
| **Defense** | **Engineer** | 125 | 100% | Defensive logistics anchor; fragile solo, derives power from positioning and 3 automated structures. |
| **Support** | **Medic** | 150 | 100% | Primary healer & macro-tempo anchor; weak solo combatant who builds **ÜberCharge** by healing allies. |
| **Support** | **Sniper** | 125 | 100% | Long-range pick specialist; dominates open sightlines, intentionally weak against close flanks & Spies. |
| **Support** | **Spy** | 125 | 100% | Stealth, disguise & sabotage specialist; punishes tunnel-visioned Heavies/Snipers/Engineers; countered by paranoia, audio cues & Pyro spy-checking. |

### 2.3 Cooperative Counterplay vs. Hard RPS
Valve avoided brittle rock-paper-scissors loops in favor of **asymmetric cooperative counterplay**:
* **Medic ÜberCharge Stalemate-Breaker Economy:** Healing fills the Medi Gun to 100% for temporary invulnerability (Medic + pocket). **Losing all unspent charge on death** turns protecting/dropping the Medic into the central macro pacing lever. Counterplay uses positioning, knockback (Pyro airblast separating Medic from patient to burn clock), and timing rather than flat negation.
* **Engineer 3-Building Logistics vs. Siege & Sabotage:**
  1. **Sentry Gun:** Automated area-denial turret locking down sightlines/chokes.
  2. **Dispenser:** Stationary HP/ammo sustain hub for the team.
  3. **Teleporter (Entrance/Exit):** Logistics pipeline shuttling slow/respawned allies directly to the frontline.
  * *Cooperative Counterplay:* Spies infiltrate to apply **Sappers**, Demomen arc indirect explosives from outside Sentry LoS, and coordinated Medic Über pushes or Soldier/Sniper focus fire dismantle static nests.

---

## 3. Post-Launch Unlockable Item-Creep & Competitive Banlists

### 3.1 Format Context: 6v6 vs. Highlander (9v9)
* **6v6:** Fast-paced competitive format where Engineer, Sniper, Heavy, Pyro, and Spy are situational "off-classes" (commonly defending "last" control points). Items stalling last-point pushes or warping spam/movement are aggressively banned.
* **Highlander (9v9):** Enforces 1 of every class full-time. Because a permanent Spy, Sniper, and Demoman exist to check static nests, several 6v6-banned Engineer/Sniper unlocks remain allowed—though extreme spam deletion (*Short Circuit*) stays banned or heavily restricted.

### 3.2 "Single-Slot Counter-Deletion" Items
| Item | Class / Slot | Broken Counterplay Mechanism | Historical Nerfs & Competitive Status |
| :--- | :--- | :--- | :--- |
| **Razorback** | Sniper Secondary | Passive back shield blocks a Spy backstab & locks Spy out of attacking/cloaking/switching (**currently 2s**). Turns instant-kill ambush into Revolver duel, or near-invincibility when Sniper is pocketed near Medic/Sentry. | **2017 Meet Your Match:** Removed Medic overheal on Razorback Snipers + added **30s recharge timer**. Allowed in Highlander & 6v6 (rarely relevant). |
| **Darwin's Danger Shield (DDS)** | Sniper Secondary | Originally **+25 max HP** (later +15 HP), then reworked to add **bullet resistance**, letting Snipers survive a 150-dmg quickscope headshot — breaking the Sniper vs. Sniper mirror via a passive gear check. | Universally banned during bullet-resist era. **2017 Jungle Inferno:** Reworked to **+50% fire resistance & afterburn immunity** (anti-Pyro utility); now generally allowed. |
| **Spy-cicle + Dead Ringer** | Spy Knife + Watch | **Dead Ringer** faked death with massive DR + speed boost, turning a fragile assassin into a pseudo-tank eating rockets/headshots and refilling cloak via ammo packs. Combined with **Spy-cicle** (melts for **15s** instead of taking fire dmg), gave dual "get out of jail free" escapes vs. Pyro spy-checking. | Dead Ringer repeatedly nerfed (lower DR; ammo-pack recharge removed) though it still warps fake-kill psychology. Spy-cicle seen as fairer due to 15s knife loss. |
| **Pomson 6000** | Engineer Primary | Un-reflectable energy beams piercing players, damaging buildings, and **draining Medic ÜberCharge & Spy Cloak** on hit — erasing hard-earned macro meters from range via spam. | Historically banned. Heavily nerfed drain, projectile speed, penetration & building dmg; now unbanned on modern whitelists primarily because slow shots are weaker than stock Shotgun/Widowmaker. |
| **Short Circuit** | Engineer Secondary | Reworked in **Smissmas 2013**: alt-fire spends metal to fire an energy ball that **instantly deletes incoming projectiles** (rockets, grenades, stickybombs) — directly erasing Engineer's Soldier/Demoman siege counter. | Repeated metal cost & hitbox/dmg nerfs. **Banned in 6v6**; **banned or heavily restricted in Highlander** due to choke stalemate denial. |

### 3.3 Breaking Engineer Destructible Stall Balance
* **The Wrangler (Engineer Secondary):** Manual aiming (removes automated range limits), **2× firing rate**, and a **66% damage resistance shield** — pushing a Level 3 Sentry's effective HP past **600+ HP** (note: Level 3 Sentry 216 HP under 66% DR ≈ **635–648 EHP**). Breaks falloff and splash siege math, making last-point nests nearly unbreakable.
  * *Nerfs & Status:* Penalized wrench repair rate while wrangled + **3s shield decay/repair block** on weapon swap. **Banned in 6v6**; allowed in Highlander.
* **The Rescue Ranger (Engineer Primary):** Long-range healing bolts + **remote building pickup/teleport** out of danger. Erases the risk of repairing under splash fire or relocating a doomed nest.
  * *Status:* **Banned in 6v6** (makes last-point setups nearly unbreakable); mostly allowed in Highlander.
* **The Gunslinger (Engineer Melee):** Replaces standard Sentry with a **100-metal**, rapid-building **Combat Mini-Sentry**. Healthy intent for mobile offensive Engineer, but cheap spammable auto-aiming turrets create low-skill area denial disproportionately punishing Scout & Pyro movement in open spaces / KOTH.

### 3.4 Shattering Silhouette, Range & Tempo Contracts
* **Demoknight Shields (*Chargin' Targe / Splendid Screen / Tide Turner*) + *Eyelander*:** Replaces stickybomb area denial with explosive/fire resistances, high-speed charge bursts, and snowballing speed/HP scaling (**4+ Eyelander heads**). Turns an indirect-fire explosive class with a CQB weakness into a fast melee burst tank — polarizing casual lobbies & relying on latency/melee hitreg quirks (while underperforming vs. coordinated teams).
* **Jarate + Bushwacka ("Jaratewacka"):** Generous splash mini-crits converted by Bushwacka into full **195-damage critical hits**. Masks Sniper's intentional CQB weakness by one-shotting lightweight flankers in melee instead of requiring SMG tracking or clutch quickscopes.
* **The Sandman (Scout Melee) & Natascha (Heavy Primary):** Violate movement-shooter agency.
  * *Sandman* originally inflicted full **stun** via ranged baseballs → nerfed to variable-distance slow → eventually minor utility slow (effectively retired).
  * *Natascha* slows enemies on hit (trading DPS/spin-up) — "anti-fun" crutch neutralizing Scout & blast-jumping Soldier movement skill simply on line-of-sight clip.
* **The Vita-Saw (Medic Melee):** Originally passively retained up to **20% ÜberCharge on death** for only **-10 HP**, breaking drop risk/reward symmetry and forcing mirror-pick locks. **Historically banned.**
  * *Rework & Status:* **2017 Jungle Inferno** replaced passive retention with melee "organ harvesting" (up to **60%** retained by organs collected) → unbanned on modern global whitelists.

### 3.5 Cosmetic & Visual Readability Erosion
* **Silhouette Distortion:** Oversized hats, bulky backpacks, animal heads, and full-body suits obscure posture & head hitbox boundaries.
* **Color Palette Bleed & Particle Noise:** Neon paints, textured cosmetics, and floating **Unusual** particles violate muted-background / sharp-team-color contrast.
* **Tactical Recognition Failure:** Heavily costumed Snipers, Spies, Pyros, and Soldiers bleed into each other, turning instant threat reads into guesswork.

---

## 4. Sketchfab 3D Asset Registry Metadata Notes (*The Matrix* References)

> **Verification Scope:** Confirmed via public web search indexing only. Geometry/topology/rigging/texture/licensing/download details are **not** exposed in search snippets and require direct Sketchfab page inspection before pipeline commitment.

| Asset Reference | URL | Indexed Title & Creator | Indexed Format / Subject Notes | Pipeline Risk & Unverified Specs |
| :--- | :--- | :--- | :--- | :--- |
| **Zion APU** | `https://sketchfab.com/3d-models/apu-dcd94a3065c3432a9dbc2583866eb61d` | **APU** — **SorroW** (`@CoppoB`) | *Matrix* Armored Personnel Unit; metadata lists **SolidWorks assembly (`.sldasm`)**. | **CAD Conversion Flag:** `.sldasm` → dense, unoptimized triangulated mesh, non-game topology, no rig. Expect mandatory retopology, UVs, PBR baking, & custom bipedal rigging. **Unverified:** tri count, download, license, textures. |
| **Matrix Sentinel** | `https://sketchfab.com/3d-models/matrix-sentinel-tentacles-robot--eo-total-31a07562fff54911b75ab476f8b43920` | **Matrix - Sentinel - Tentacles - Robot _EO_Total** *(assoc. `_EO_001`)* — **osoedwin** | *Matrix* "Sentinel" ("squiddy") cephalopod chassis w/ multiple mechanical tentacles. | **Unverified:** tentacle rigging (IK/FK bones vs. baked anims), tri/poly count, texture set, license terms, download availability. |

---

## 5. Transferable Design Rules from the TF2 Postmortem

1. **Protect Intentional Weaknesses from Single-Slot Unlocks:** Never allow a passive secondary or melee combo (*Razorback*, bullet-resist *DDS*, *Jaratewacka*, *Spy-cicle + Dead Ringer*) to delete a class's primary intended counter.
2. **Never Let Defensive Unlocks Multiply EHP + Range + Repair Safety Simultaneously:** *Wrangler* + *Rescue Ranger* + *Short Circuit* stacked on top of destructible turrets breaks siege math; if you add a manual-aim shield, tax repair, range, or projectile deletion elsewhere.
3. **Keep Macro Meters Symmetrical on Drop:** Items that passively preserve team-swinging ultimates on death (*old Vita-Saw*) or erase them via low-risk spam (*old Pomson*) destroy high-stakes push/drop pacing.
4. **Enforce Cosmetic Readability Guardrails Early:** Protect core **silhouette, head hitbox outline, posture, and team-value contrast** against oversized accessories, neon paints, and noisy particles.
5. **Treat CAD Assets as High-Poly Bake Sources, Not Drop-In Game Meshes:** SolidWorks/CAD assemblies (`.sldasm`) require retopology, UV layout, PBR baking, and custom rigging before real-time engine integration.
