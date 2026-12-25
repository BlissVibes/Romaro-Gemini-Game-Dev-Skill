# TF2 Core Class Architecture, Post-Launch Balance Erosion & Sketchfab Asset Metadata Dossier

---

## 1. TF2's Original 2007 9-Class Masterpiece Architecture

Released in *The Orange Box* (2007) alongside Valve's in-game Developer Commentary and SIGGRAPH 2007 technical paper (*"Illustrative Rendering in Team Fortress 2"* by Jason Mitchell, Moby Francke, and Dhabih Eng), *Team Fortress 2* was built on asymmetric class clarity, cooperative counterplay, and instant visual readability.

### 1.1 Visual Readability & Silhouette Pillars
- **20th-Century Commercial Illustration Aesthetic:** Inspired by J.C. Leyendecker and Norman Rockwell, Valve rejected photorealism in favor of muted, desaturated earth-tone environments paired with team-colored accents (RED vs. BLU) and custom shading (rim highlights and stylized value ramps rather than harsh black outlines).
- **Sub-Second Identification:** Early playtests showed players failed to distinguish classes when forms blurred together. Valve solved this by exaggerating body proportions, postures, and equipment placement (e.g., Heavy's massive barrel-chested bulk vs. Scout's thin, lanky frame) so a player can identify class, hitbox, orientation, and threat level within a fraction of a second at any distance.
- **Weapon-to-Threat Readability:** Because 2007 stock loadouts were fixed per class, seeing a silhouette automatically communicated that class's exact effective range, damage profile, HP pool, and mobility budget.

### 1.2 Strict HP / Speed / Role Power Budgets
Valve divided the 9 mercenaries into three functional pillars with tightly constrained HP pools and movement speeds (expressed relative to 100% standard base speed):

| Category | Class | Max HP | Base Speed | Core Role & Range/Utility Contract |
| :--- | :--- | :---: | :---: | :--- |
| **Offense** | **Scout** | 125 | 133% | Fastest flanker; captures points/payloads at 2x rate; deadly at point-blank scattergun range, fragile in sustained firefights. |
| **Offense** | **Soldier** | 200 | 80% | Versatile frontliner; trades ground speed for explosive rocket-jumping verticality and mid-range splash. |
| **Offense** | **Pyro** | 175 | 100% | Close-quarters ambush & spy-checking specialist; airblast (added post-launch to stock) counters projectiles and separates Über pairs. |
| **Defense** | **Demoman** | 175 | 93.3% | Indirect-fire explosive and area-denial specialist (grenades + stickybomb traps); lacks hitscan and struggles at extreme close range against rushdown. |
| **Defense** | **Heavy** | 300 | 77% | Slowest class, highest health; sustained close-to-mid-range hitscan suppression; vulnerable to Sniper sightlines and Spy backstabs. |
| **Defense** | **Engineer** | 125 | 100% | Defensive logistics anchor; fragile individually, derives power from map positioning and automated structures. |
| **Support** | **Medic** | 150 | 100% | Primary healer and macro-tempo anchor; weak solo combatant who builds ÜberCharge by healing teammates. |
| **Support** | **Sniper** | 125 | 100% | Long-range pick specialist; dominates open sightlines, intentionally weak against close-range flanks and Spies. |
| **Support** | **Spy** | 125 | 100% | Stealth, disguise, and sabotage specialist; punishes tunnel-visioned Heavies, Snipers, and Engineers; countered by paranoia, audio cues, and Pyro spy-checking. |

### 1.3 Core Macro Economies & Cooperative Counterplay
Valve explicitly avoided a brittle "rock-paper-scissors" hard-counter loop in favor of **asymmetric cooperative counterplay**:
- **Medic ÜberCharge Stalemate-Breaker Economy:** Healing fills the Medi Gun's **ÜberCharge** meter to 100%, granting temporary invulnerability to the Medic and pocket patient to break entrenched defenses. Because Medic loses all unspent charge on death, protecting/dropping the Medic creates high-stakes macro pacing. Counterplay relies on positioning, knockback (e.g., Pyro airblast separating Medic from patient to run out the clock), and timing rather than flat negation.
- **Engineer 3-Building Logistics vs. Siege & Sabotage:** Engineer shifts map macro-flow through three interdependent buildings:
  1. **Sentry Gun:** Automated area-denial turret locking down sightlines and chokepoints.
  2. **Dispenser:** Stationary health and ammo sustain hub for teammates.
  3. **Teleporter (Entrance/Exit):** Logistics pipeline shuttling slow or respawned teammates directly to the frontline.
  - *Intended Counterplay:* Sentries create spatial boundaries meant to be dismantled cooperatively—Spies infiltrate to apply Sappers, Demomen arc indirect explosives from outside Sentry line of sight, and coordinated Medic Über pushes or Soldier/Sniper focus fire break static nests.

---

## 2. How Post-Launch Unlockables Eroded Balance, Silhouettes & Counterplay

As Valve introduced unlockable weapons and cosmetics, single-slot equipment swaps increasingly invalidated core class weaknesses, created competitive stalemate loops, and degraded silhouette readability.

### 2.1 Competitive Whitelist Impact (6v6 vs. Highlander Context)
- **6v6:** Fast-paced format where Engineer, Sniper, Heavy, Pyro, and Spy are situational "off-classes" (often used on "last" control point defenses). Items that stall last-point pushes or warp spam/movement dynamics are aggressively banned.
- **Highlander (9v9):** Enforces one of every class permanently. Because a full-time Spy, Sniper, and Demoman exist to check static defenses, several Engineer/Sniper unlocks banned in 6v6 remain allowed in Highlander, though extreme spam-denial tools (like Short Circuit) are still banned or heavily restricted.

### 2.2 Erasing Hard Counters ("Single-Slot Counter-Deletion" Items)

| Item | Slot / Class | Broken Counterplay Mechanism | Historical Nerfs & Competitive Status |
| :--- | :--- | :--- | :--- |
| **Razorback** | Sniper Secondary | Passive back shield absorbing a Spy backstab and locking the Spy out of attacking, cloaking, or switching weapons (currently 2 seconds). Turns an instant-kill ambush into a forced Revolver duel, or near-invincibility when Sniper is pocketed near a Medic/Sentry. | **2017 Meet Your Match:** Stripped Medic overheal from Razorback Snipers and added a 30s recharge timer. Allowed in Highlander (forces Spy to use Revolver/Ambassador) and 6v6 (rarely relevant). |
| **Darwin's Danger Shield (DDS)** | Sniper Secondary | Originally granted +25 max HP (later +15 HP), then reworked to add **bullet resistance**, allowing a Sniper to survive an enemy Sniper's 150-damage quickscope headshot with a sliver of HP—breaking the Sniper vs. Sniper mirror duel with a passive gear check. | Universally banned in competitive during its bullet-resistance era. **2017 Jungle Inferno:** Reworked entirely into +50% fire resistance and afterburn immunity (anti-Pyro utility); now generally allowed. |
| **Spy-cicle + Dead Ringer** | Spy Knife + Watch | **Dead Ringer** faked death while granting massive damage resistance and a speed boost on hit, transforming a fragile stealth assassin into a pseudo-tank who could tank rockets/headshots and refill cloak via ammo packs. Paired with **Spy-cicle** (which melts for 15s instead of taking fire damage), it gave Spy dual "get out of jail free" escapes against Pyro spy-checking. | Dead Ringer repeatedly nerfed (damage resistance reduced over time; ammo-pack recharge removed), though it still warps match psychology around fake kills. Spy-cicle is generally seen as a fairer trade-off because losing the knife for 15s forces defensive play. |
| **Pomson 6000** | Engineer Primary | Fired un-reflectable energy beams that pierced players, damaged buildings, and **drained Medic ÜberCharge and Spy Cloak** on hit—allowing spam fire to erase hard-earned macro meters across distance. | Historically banned in competitive. Valve heavily nerfed drain mechanics, projectile speed, penetration, and building damage; now unbanned on modern whitelists primarily because slow projectiles make it weaker than stock Shotgun/Widowmaker. |
| **Short Circuit** | Engineer Secondary | Reworked in Smissmas 2013 so alt-fire consumes metal to emit an energy ball that **instantly deletes incoming projectiles** (rockets, grenades, stickybombs), directly erasing Engineer's intended Soldier/Demoman explosive siege counter. | Repeated metal cost and hitbox/damage nerfs. **Banned in 6v6**; **banned or heavily restricted in Highlander** due to degenerate chokepoint stalemate denial. |

### 2.3 Breaking Engineer Destructible Stall Balance
- **The Wrangler (Engineer Secondary):** Grants manual Sentry aiming (removing automated range limits), doubled firing rate, and a **66% damage resistance shield**—pushing a Level 3 Sentry's effective HP past 600+ HP. This breaks range falloff and splash siege math, making last-point nests nearly unbreakable without massive overcommitment.
  - *Mitigations & Status:* Valve penalized wrench repair rates while wrangled and added a 3-second shield decay/repair block on weapon swap. Still **banned in 6v6**; allowed in Highlander where permanent Spy/Sniper presence helps manage it.
- **The Rescue Ranger (Engineer Primary):** Fires long-range healing bolts and allows remote building pickup/teleportation out of danger. Eliminates the positioning risk of repairing under splash fire or relocating a nest before it dies.
  - *Status:* **Banned in 6v6** (makes last-point Engineer setups nearly impossible to break cleanly); mostly allowed in Highlander.
- **The Gunslinger (Engineer Melee):** Replaces the standard Sentry with a 100-metal, rapid-building **Combat Mini-Sentry**. While healthy for encouraging mobile offensive Engineer play on paper, cheap spammable auto-aiming turrets create tedious, low-skill area denial that disproportionately punishes Scout and Pyro movement in open spaces and KOTH maps.

### 2.4 Shattering Silhouette, Range & Tempo Contracts
- **Demoknight Shields (*Chargin' Targe / Splendid Screen / Tide Turner*) + *Eyelander*:** Replaces the Demoman's stickybomb area-denial launcher with explosive/fire damage resistances, high-speed charge bursts, and snowballing speed/HP scaling (4+ Eyelander heads). Converts an indirect-fire explosive specialist with an intentional close-quarters weakness into a high-speed melee burst tank—polarizing casual lobbies while relying heavily on latency/melee hitreg quirks (and underperforming against coordinated high-skill teams).
- **Jarate + Bushwacka ("Jaratewacka"):** Jarate coats nearby flankers in mini-crits via a generous splash radius; Bushwacka converts mini-crits into full **195-damage critical hits**. Instead of needing SMG tracking or clutch quickscopes to survive flanks, Sniper deletes lightweight flankers in a single close-range melee swing, masking his core CQB vulnerability.
- **The Sandman (Scout Melee) & Natascha (Heavy Primary):** Violate TF2's core movement-shooter contract.
  - *Sandman* originally inflicted full **stun** via ranged baseballs, stripping player agency and causing unavoidable deaths. Multiple nerfs converted stun to variable-distance slow and eventually minor utility slow, effectively retiring its original design.
  - *Natascha* slows enemies on hit at the cost of lower DPS and spin-up speed—acting as an "anti-fun" crutch that neutralizes Scout and blast-jumping Soldier movement skill simply by clipping them in line of sight.
- **The Vita-Saw (Medic Melee):** Originally let Medic passively retain up to 20% ÜberCharge on death for a minor -10 HP penalty. Because retaining charge after a drop broke the risk/reward symmetry of killing the enemy Medic, it forced mandatory mirror-picks and was **historically banned in competitive**.
  - *Rework & Status:* **2017 Jungle Inferno** replaced passive retention with an "organ harvesting" melee hit mechanic (up to 60% retained based on organs collected), leading to its unban on modern global whitelists.

### 2.5 Cosmetic & Visual Readability Erosion
- **Silhouette Distortion:** Community and seasonal cosmetics introduced oversized hats, bulky backpacks, animal heads, and full-body suits that obscure class posture and head hitbox boundaries.
- **Color Palette Bleed & Particle Noise:** Neon paints, textured cosmetics, and floating **Unusual** particle effects violated Valve's muted-background / sharp-team-color contrast rules.
- **Tactical Recognition Failure:** In chaotic fights, heavily costumed Snipers, Spies, Pyros, or Soldiers increasingly bleed into each other's silhouettes, degrading split-second threat assessment into guesswork.

---

## 3. Sketchfab 3D Asset Metadata Check (Public Search Index)

Public web search indexing confirms the identities of both referenced Sketchfab URLs, though technical geometry/rigging specs (triangle count, bone hierarchy, texture maps, licensing, and download availability) are not exposed in search snippets and require direct inspection on Sketchfab.

### 3.1 Zion APU Model
- **URL:** `https://sketchfab.com/3d-models/apu-dcd94a3065c3432a9dbc2583866eb61d`
- **Indexed Title:** **APU** (Armored Personnel Unit from *The Matrix* trilogy)
- **Creator / Author:** **SorroW** (`@CoppoB`)
- **Indexed Source/Format Note:** Described in Sketchfab listing metadata as a **SolidWorks assembly (`.sldasm`)** of the Zion APU.
- **GDD Pipeline Flag:** CAD/SolidWorks assemblies (`.sldasm`) typically convert into dense, unoptimized triangulated meshes with non-game-ready topology and no skeletal rig. If acquired for real-time gameplay, expect mandatory retopology, UV unwrapping, PBR baking, and custom bipedal rig authoring.
- **Unverified Metadata (Requires Direct Page Check):** Polygon/vertex count, download status, license terms, and whether textures/materials are included.

### 3.2 Matrix Sentinel Model
- **URL:** `https://sketchfab.com/3d-models/matrix-sentinel-tentacles-robot--eo-total-31a07562fff54911b75ab476f8b43920`
- **Indexed Title:** **Matrix - Sentinel - Tentacles - Robot _EO_Total** (associated with *Matrix - Tentacle - Sentinel _EO_001*)
- **Creator / Author:** **osoedwin**
- **Indexed Subject:** The iconic *Matrix* "Sentinel" ("squiddy") search-and-destroy robot featuring cephalopod-like chassis and multiple mechanical tentacles.
- **Unverified Metadata (Requires Direct Page Check):** Rigging/animation presence (whether tentacles use IK/FK bones or baked animations), polygon/triangle count, texture set, license terms, and download availability.
