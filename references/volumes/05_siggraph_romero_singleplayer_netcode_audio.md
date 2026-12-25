# Volume 5: SIGGRAPH Perceptual/Swarm Engineering, Romero & Single-Player Combat Canon, and GDC Netcode/Audio/Systemic Meta-Design

> **Companion Documents:** Volume 1 (`02_helium_assembled_design_doc.md` — Hero/MOBA/Tac-Shooter Balance) · Volume 2 (`02b_helium_assembled_action_asymmetric_objectives.md` — Mech Scale, Asymmetric Versus & Objective Chains) · Volume 3 (`02c_helium_game_design_theory_and_economies.md` — Economy Theory, Pools & Topologies) · Volume 4 (`02d_helium_team_fortress_2_item_creep.md` — TF2 2007 Architecture & Item Creep)  
> **Scope:** Cross-discipline technical and design canon uniting **SIGGRAPH/AIIDE rendering, pacing & swarm papers**, **John Romero & landmark single-player combat/level masterclasses**, and **GDC multiplayer netcode, dynamic threat audio, game feel & systemic meta-design laws**.

---

## 1. Executive Matrix

| Domain / Source | Landmark Reference | Core Engineering / Design Problem | Signature Mechanism / Formula |
| :--- | :--- | :--- | :--- |
| **Visual Readability** | Mitchell, Francke & Eng (**Valve, SIGGRAPH 2007**) | Sub-second (`< 0.5s`) class/team/weapon ID in chaotic lighting | Modified **Half-Lambert** + **Gooch warped ramp** + **ambient cube** + **Fresnel grazing rim** + chest-up value gradient |
| **Adaptive AI Pacing** | Michael Booth (**Valve, AIIDE 2009 — *L4D***) | Avoiding flat attrition, predictable timers & memory bloat | **Flow Distance** + **Active Area Set (AAS)** + ~**75% rear out-of-LoS spawns** + **Survivor Intensity** 4-phase cycle |
| **Swarm / Crowd Motion** | Reynolds (**SIGGRAPH 1987/1999**), Treuille et al. (**2006**), **ORCA/RVO2** | Scaling **50–200** swarm agents without conga-lines, traps, or mesh overlap | **Flow Fields / Continuum Crowds** + 3D whisker cone + $1/d^2$ sep / **ORCA** + **3D Spatial Hash** ($O(N^2)\!\to\!O(N)$) |
| **Animation & Hitstop** | David Gibson (**Blizzard**), Motomura (**ArcSys GDC 2015**), **Capcom** | Kinetic snap, telegraph clarity, & responsive 1P melee feel | 3-phase frame envelope (**Startup → Active → Recovery**), **1P/3P rig decoupling**, **3–20+f Hitstop + Input Buffer** |
| **Level Flow & OUD** | **John Romero** (*DOOM/II, Quake*), Harvey Smith (**GDC 2003**) | Flat corridor monotony & stat-scaled mirror enemies | **8 DOOM rules** (Horseshoe loop, height/texture sync, light/dark contrast) + **Orthogonal Unit Differentiation** |
| **Modern Arena Combat** | **id Software** (*DOOM Eternal*), **Bungie** (*Halo*), **FromSoft**, **Capcom**, **Valve/Nintendo** | Hoarding/camping, unfair swarm blindsides & text-wall tutorials | **Push-Forward loops**, **Destructible Demons**, **AI Attack Tokens**, `0.5s→0.7s` cadence, **Posture/ACS**, **Kishōtenketsu** |
| **Netcode & Fairness** | Timothy Ford (**Overwatch GDC 2017**), **Source / Valorant** | High-ping shooting around corners, Peeker's Advantage, eaten escapes | **ECS 3-system replication**, **62.5/128 Hz**, **Defensive Escape Overrides**, **150–200ms rewind clamp**, spawn-offset smoothing |
| **Game Feel & Threat Audio** | Swink (**Game Feel**), Nijman (**Vlambeer**), Lawlor & Neumann (**Overwatch GDC 2016**) | Sluggish controls, lifeless hits & loud gunfire burying flankers | **ADSR curves**, **80–150ms Input Buffer**, **80–120ms Coyote Time**, **Threat-Level dynamic audio ducking** |
| **Systemic Meta-Design** | **Richard Garfield** (*MTG*) & **Mark Rosewater** (**GDC 2016**) | Homogeneous "good-stuff" metas & tedious optimal strategies | **Color Pie hard bans** ("Queen Problem"), Tempo vs. Resource, **Lenticular Design**, **Lesson #13** (*fun = optimal*) |

---

## 2. SIGGRAPH Visual Readability, AI Pacing & 3D Swarm Simulation

### 2.1 Illustrative Rendering & Sub-Second Readability (*TF2*, SIGGRAPH 2007)
* **Target:** `< 0.5s` recognition of **class, team, and active weapon** regardless of dynamic lighting or VFX clutter (Leyendecker / Cornwell / Rockwell lineage).
* **Value & Attention Hierarchy:**
  * *Environments:* Desaturated, narrow middle-value range with muted detail.
  * *Foreground Actors / Objectives:* Higher saturation & luminance contrast (warm RED vs. cool BLU).
  * *Chest-Up Gradient:* Lighter values & sharp contrast concentrated on upper torso, shoulders, head, and weapon silhouette; legs/lower body muted to pull eyes straight to headshots and telegraphs.
* **View-Independent Shading (Half-Lambert + Warped Ramp + Ambient Cube):** Standard Lambert ($\hat{n}\cdot\hat{l}$, clamped at `0`) crushes back-facing silhouettes to flat black. TF2 wraps diffuse light:
  $$\left(\alpha(\hat{n}\cdot\hat{l}_i) + \beta\right)^\gamma \quad (\alpha = 0.5,\ \beta = 0.5,\ \gamma = 1)$$
  *(Note: Half-Life 2 used $\gamma = 2$; TF2 sets $\gamma = 1$ and passes the result into a 1D Gooch-inspired cool-to-warm warped diffuse lookup ramp $w()$, shifting shadows cool rather than muddy black, grounded by a directional ambient cube.)*
* **View-Dependent Rim Lighting (No Aliased Ink Outlines):**
  $$\sum_{i=1}^{L} \left[ c_i k_s \max\!\left(0,\, (\hat{v}\cdot\hat{r}_i)^{k_{\text{spec}}} f_s,\ f_r k_r (\hat{v}\cdot\hat{r}_i)^{k_{\text{rim}}}\right) \right] + (\hat{n}\cdot\hat{u}) f_r k_r a(\hat{v})$$
  * **Fresnel Mask ($f_r = 1 - (\hat{n}\cdot\hat{v})$):** Pins highlights strictly to grazing silhouette edges.
  * **Broad Rim Exponent ($k_{\text{rim}}$):** Soft, artist-tuned illustrative edge wrap (vs. tight material $k_{\text{spec}}$).
  * **Ambient Up-Vector Term ($(\hat{n}\cdot\hat{u}) f_r k_r a(\hat{v})$):** Samples ambient cube along view vector $\hat{v}$ biased upward so even unlit corners keep clean upper-edge silhouette separation.
* *Multiplayer Law:* Never balance visibility via dark skins; always guarantee a minimum silhouette separation floor.

### 2.2 Adaptive Dramatic Pacing & Out-of-LoS Spawning (Booth, AIIDE 2009 — *L4D*)
* **NavMesh + Escape Route + Flow Distance:** Convex walkable rectangles store **PVS/LoS** connectivity. Computing the straightest path from start to exit safe room defines a 1D scalar **Flow Distance** for classifying *ahead/behind*, scaling loot, and measuring team velocity.
* **Active Area Set (AAS) & Out-of-Sight Spawning:** A sliding NavMesh bubble around the team spawns idle **wanderers** ahead and despawns idle stragglers falling behind (constant memory/CPU with recycled entity pool).
  * **Strict LoS Gate:** Special Infected & mobs spawn *only* outside every Survivor's direct LoS (e.g., Smokers seek elevated NavMesh areas; Boomers pick blind corners ahead).
  * **~75% Rear Mob Flanks:** Roughly **75%** of roaming/triggered hordes spawn *behind* the team out of LoS for flanking pressure.
* **Survivor Intensity Metric:** Floating-point per-player score (team tracks **max**). *Rises* on damage taken, incapacitation, SI pin/pull/pounce, and nearby Common kills. *Decays* toward `0` **only when no Infected are actively engaging**.
* **4-Phase Adaptive Pacing Cycle:**

| Phase | Threat Population | Transition Trigger | Engineering Purpose |
| :--- | :--- | :--- | :--- |
| **1. Build-Up** | Full (wanderers, mobs, Specials) | Team max Intensity ≥ **peak threshold** | Escalates pressure organically until a real firefight erupts. |
| **2. Sustain Peak** | Full (max pressure held) | Fixed **3–5 s** hold *after* peak | Prevents anti-climactic micro-spikes; ensures climax lands. |
| **3. Peak Fade** | Minimal (new spawns halted) | Intensity decays as threats clear | Lets active combat end organically instead of vanishing mid-fight. |
| **4. Relax** | Minimal (no mobs/new Specials) | **30–45 s** elapsed *or* sufficient **Flow Distance** | Guarantees time to heal, reload, loot & regroup before looping. |

* **Stall Detection & Adaptive Relief:** Low **Flow Velocity** (camping/lost) accelerates SI timers, panic hordes, or Boss spawns; struggling teams hit peak Intensity faster and earn guaranteed *Relax* recovery windows.

### 2.3 Swarm & Crowd Simulation (50–200 Agents)
* **Reynolds' Boids (SIGGRAPH 1987 / 1999):** Local *Separation*, *Alignment*, *Cohesion* + goal primitives (*Seek/Flee/Arrive/Pursue/Evade/Wander/Obstacle Avoidance*) with clamped steering force:
  $$\vec{F}_{\text{steer}} = \text{ClampMagnitude}\left(\vec{V}_{\text{desired}} - \vec{V}_{\text{current}},\ F_{\max}\right)$$
* **Failure Modes of Pure Systems:** Pure Boids trap behind concave walls & jitter in corridors; pure NavMesh/Flow Fields collapse 100 agents into one overlapping conga line.
* **Hybrid 3-Layer Pipeline** *(Priority Rule: **Avoidance & Separation MUST override Macro Flow/Cohesion**)*:
  $$\vec{V}_{\text{desired}} = (\vec{V}_{\text{flow}} \cdot w_{\text{flow}}) + (\vec{V}_{\text{sep}} \cdot w_{\text{sep}}) + (\vec{V}_{\text{avoid}} \cdot w_{\text{avoid}})$$
  1. **Macro Routing (Flow Fields / Continuum Crowds, SIGGRAPH 2006):** $O(1)$ per-agent vector lookup on 2D/layered/3D voxel grids. Injecting local agent density into the cost map creates emergent lane splitting & flanking around chokes.
  2. **3D Whisker / Cone Probes:** Fan of **3–5 feeler rays/spherecasts** (Center, L, R, Up, Down) with speed-scaled length:
     $$L_{\text{ray}} = L_{\text{base}} + \|\vec{V}_{\text{current}}\| \cdot t_{\text{lookahead}}$$
     *Tangent Deflection:* Project onto perpendicular surface tangent instead of reversing velocity → smooth skimming along walls/ceilings.
  3. **No-Overlap & Jitter Elimination:** Inverse-square separation ($\vec{F}_{\text{sep}} \propto 1/d^2$) + optional hard disc/sphere positional relaxation; **ORCA / RVO2** reciprocal velocity half-planes to kill head-on oscillation & "frozen robot" deadlocks; frame-rate-independent `Lerp`/`Slerp` + angular dead-zone hysteresis; **3D Spatial Hash Grid** ($O(N^2)\!\to\!O(N)$) + **time-sliced** raycasts across staggered buckets.

### 2.4 3-Phase Attack Frame Data, 1P/3P Decoupling & Hitstop
* **3-Phase Envelope (60 Hz / 16.67 ms per frame):**
  1. **Anticipation / Startup (Wind-Up):** Telegraph & reaction window (e.g., 3-frame jab vs. long-startup overhead); weight shift + audio/VFX cue before hitbox spawns.
  2. **Active (Strike):** Exact hitbox-vs-hurtbox overlap frames; crisp 1-frame snap + **3D smear frames** (stretched limbs/trail meshes).
  3. **Recovery (Follow-Through):** Punish & commitment window on whiff; overshoot/settle secondary motion.
* **Breaking Floaty Splines:** *ArcSys* steps animation on twos/threes & warps impact meshes; *Overwatch* (David Gibson) uses steep curve acceleration, overshoots/settles, and strong single **Lines of Action**.
* **1P vs. 3P Rig Decoupling:** **3P World Rig** serves *opponents/teammates* (accurate silhouettes, wind-ups, hitboxes). **1P View-Model Rig** runs in screen space (anatomical cheats, squash/stretch, recoil) while keeping **camera look 100% unlocked**.
* **Hitstop Without Sluggishness (3–20+ frames scaled to weight):** (1) **Input Buffering** captures presses during hitstop and fires on Frame 1 post-freeze; (2) **Cancel / Hit-Confirm Windows** convert pause into active decision time; (3) **Local/Selective Freeze** in multiplayer pauses view-model, VFX, and target flinch without freezing global server ticks or camera look.

---

## 3. John Romero & Single-Player Combat/Level Design Canon

### 3.1 John Romero's 8 *DOOM* Level Rules & Signature Flow
*(From Romero's docs, Devs Play E1M1, GDC 2011 DOOM & GDC 2021 Quake postmortems)*
1. **Change floor height whenever changing floor textures** (tactile height/material sync).
2. **Border textures between different wall segments & doorways** (clean framing for high-speed portals).
3. **Strict texture alignment** (preserves 3D spatial illusion).
4. **Contrast light/dark & cramped/open areas** (pacing heartbeat: dark tight corridor → bright towering arena).
5. **If the player can see outside, they can somehow get there** (vistas are reachable loops).
6. **Multiple secret areas per level** (rewards observation with resource spikes).
7. **Flow loops revisiting areas to teach 3D space** (avoid flat A-to-B corridors; cement mental map from new angles).
8. **Easily recognizable landmarks** (speed orientation without HUD clutter).
* **The "Horseshoe" Layout (*DOOM* E1M1 *Hangar*):** Goal/key/exit visible immediately across a chasm or window, reached via curved perimeter detour → forces 360° sweep, reveals flankers early, creates earned spatial progression.
* **Controlled Sightline Previews & *Quake* E1M1 (`jrbase1`):** Onboards true 3D mouse-look, vertical drops, and 60 fps pacing before ramping gothic-horror combat density.

### 3.2 *DOOM II*: Orthogonal Unit Differentiation (Harvey Smith, GDC 2003)
Units occupy **independent functional verbs**, never parallel HP/DPS scaling:

| Archetype | Orthogonal Functional Axis | Forced Player Verb / Tactical Check |
| :--- | :--- | :--- |
| **Imp / Baron of Hell** | Linear ballistic projectiles | Continuous strafe-dodging; punishes stationary play. |
| **Zombieman / Shotgun Guy / Chaingunner** | Instant **hitscan** LoS tax | Un-dodgeable mid-flight; enforces cover & corner peeking. |
| **Pinky (Demon)** | High-speed melee space invader | Shrinks maneuvering space; forces backpedal/vertical/choke escapes. |
| **Mancubus** | Alternating wide-angle area denial | Blankets corridors/arcs; forces wide lateral dodge or hard cover. |
| **Revenant** | Homing/dumb missiles + fast melee | Homing forces pillar/corner LoS breaks while respecting close punch. |
| **Pain Elemental** | Exponential spawner threat | Spawns Lost Souls continuously → urgent target-priority crisis. |
| **Arch-Vile** | **LoS timer burst + corpse resurrection** | Breaks the kill-loop; forces instant cover-break, stun-lock, or top-priority focus. |

### 3.3 Modern Arena Combat Masterclasses
* ***DOOM 2016 / Eternal* (Hugo Martin & Marty Stratton):**
  * **Push-Forward Combat:** Kills hoarding/camping by tying survival directly to aggression — **Glory Kill → Health**, **Chainsaw → Ammo**, **Flame Belch (*Eternal*) → Armor**.
  * **Destructible Demons (Weak-Point Stripping):** Precision breaks downgrade threats (*Arachnotron* top turret = removes suppression; *Mancubus* arm cannons = strips fireballs/flamers; *Revenant* shoulder launchers = removes homing rockets & grounds jetpack).
  * **AI Attack Token Pool & Fairness:** Enemies share a finite encounter **token pool** to attack; token-starved enemies circle/flank/taunt. **Off-screen throttling** blocks viewport-outside enemies from claiming tokens. **Velocity-aware accuracy curves** grant miss margins during high-speed dashing/sprinting.
* ***Halo: CE / Halo 3* (Jaime Griesemer & Chris Butcher, Bungie GDC):**
  * **"30 Seconds of Fun" & Golden Triangle:** Instant **Guns + Grenades + Melee** (no inventory cycling; *Halo 2* dual-wielding temporarily broke this, fixed in *Halo 3*).
  * **Micro-Cadence Case Study:** *Halo 3* Sniper Rifle shot interval tuned **`0.5s → 0.7s`**, cascading across duel rhythm, peek windows, and meta balance.
  * **Regenerating Shield over Hard Health:** Separates forgiving chip damage from lethal permanent health → natural 3-act skirmish loop (push/strip → lethality spike → cover reset).
  * **Squad Morale (*"The Illusion of Intelligence"*, GDC 2002):** Killing Elite leader triggers Grunt panic/flee barks (*"Leader dead, run away!"*), rewarding decapitation strikes.
* ***Sekiro* & *Armored Core VI* (FromSoftware):**
  * **Posture / ACS Stagger:** Secondary stability gauge rewards aggressive pocket trading; filling triggers armor-break burst punish (*Deathblow* / direct-hit).
  * **Weight, EN Load & EN Supply Efficiency (*AC6*):** Exceeding generator EN Output = **EN Shortfall** (cannot sortie); leaving spare EN headroom directly boosts energy recharge (**EN Supply Efficiency**). Total weight trades armor/firepower against boost speed & **Attitude Recovery** (stagger recovery rate).
* ***Devil May Cry 3–5* & *Bayonetta* (Capcom / PlatinumGames):** Enemies outside the **camera frustum** are strictly forbidden from *initiating* attacks (passive reposition only unless wind-up started on-screen).
* ***Half-Life 2* & Nintendo (*Kishōtenketsu*):** Silent zero-text onboarding via **4-step structure**: **Ki** (safe intro) → **Shō** (mild escalation) → **Ten** (twist/inversion) → **Ketsu** (climax/synthesis). Lighting (Ravenholm neon/fires) & framing (tilted ladders, saw blades) teach mechanics before lethal testing.

---

## 4. GDC Multiplayer Netcode, Dynamic Threat Audio & Systemic Meta-Design

### 4.1 Multiplayer Netcode & Perceived Fairness
* **Timothy Ford (*Overwatch*, GDC 2017):**
  * **ECS Netcode Isolation:** Strict pure-data Entity Component System narrows replication & prediction across hundreds of gameplay systems down to just **3 core systems**.
  * **Fixed Tick + Client Prediction + Rollback + Time Dilation:** **16 ms (~62.5 Hz)** native (**~7 ms / ~143 Hz** tournament). Aggressive client prediction; disagrees → rollback & replay buffered inputs. Subtle **time dilation** adjusts client sim speed to absorb jitter/loss before desync snaps.
  * **"Favor the Shooter" WITH Defensive Escape Overrides:** Standard hitscan rewinds targets to shooter's timestamp (*backwards reconciliation*). **Critical Exception:** if a defender triggers designated escapes/invulns (`Tracer Blink`, `Reaper Wraith Form`, `Mei Ice Block`, `Phase`) and the server processes it *before* the shot confirmation, **the server overrides and favors the defender** (brief attacker misprediction splash/tick acceptable to protect clutch reactive trust).
* **Source Engine & Riot *Valorant* Networking:**
  * **Max Rewind Clamp (Anti-Abuse Cap):** Server history buffer refuses rewinds past **150 ms–200 ms** so 400–500 ms latency / lag-switchers cannot wall-bang targets behind cover half a second earlier.
  * **Peeker's Advantage Formula (*Valorant*):**
    $$\text{Peeker's Advantage} = \text{Enemy Client Frame} + \text{Enemy 1-Way Latency} + \text{Server Tick/Frame} + \text{Your 1-Way Latency} + \text{Network Interp/Buffer}$$
    *Mitigations:* **128-tick servers** (~7.8 ms vs. ~15.6 ms at 64 Hz / ~33 ms at 30 Hz), low-jitter routing (*Riot Direct*), minimal interpolation buffer.
  * **Projectile Spawn-Offset Smoothing:** Avoids both *eye-space headglitching* and *muzzle-space wall parallax* — hitscan resolves from camera ray; projectiles spawn nearer center axis (or converge smoothly) while visuals emerge from weapon barrel and blend onto authoritative trajectory.

### 4.2 Game Feel, Kinesthetics & Dynamic Threat Audio
* **Steve Swink (*Game Feel*) — ADSR Control Envelopes:** **Attack** (minimal input-to-peak lag), **Decay** (initial kick settle), **Sustain** (steady strafe/fire), **Release** (friction/recoil recovery curve).
* **Forgiveness Windows:** **Input Buffering** (~**80–150 ms** pre-window caches presses and fires on first legal frame) + **Coyote Time** (~**80–120 ms** post-ledge jump grace).
* **Jan Willem Nijman (Vlambeer — *The Art of Screenshake*):** **Hitstop** (**2–6 frames / ~30–100 ms**; 1–3f micro-hitstop for rapid hits), **directional camera impulse** (tied to recoil/blast vector, not random noise), and layered micro-juice (muzzle flash, white hit-flash, knockback, casings, pitch variance).
* ***Overwatch* Dynamic Threat Audio (Scott Lawlor & Tomas Neumann, GDC 2016 — *"The Elusive Goal: Play by Sound"*):**
  * **Why Naive HDR Audio Fails:** Traditional loudness ducking assumes *loudest = most important*, letting friendly gunfire or distant explosions bury a lethal flanking enemy's footsteps or sniper charge.
  * **Rolling Entity Threat Scoring:** Scores every entity relative to local player by **Proximity & Vector**, **Gaze/Aim Alignment** (enemies aiming *at your back* spike sharply), **Lethality/Ability State**, and **Direct Damage Attribution**.
  * **Priority Buckets (`High / Normal / Low / Cull`):** Friendly footsteps/reloads/chatter ducked systematically beneath enemy cues; high-threat enemy cues boosted with cleaner EQ and reduced reverb; excess low-threat voices culled.
  * **Audio Path Diversion:** Geometry-based audio pathfinding (not naive straight-line raycasts) distinguishes *around a doorway* vs. *behind a solid wall upstairs*, paired with 3D object spatialization (Dolby Atmos) for verticality.

### 4.3 Systemic Meta-Design (Richard Garfield & Mark Rosewater)
* **Richard Garfield (*Magic: The Gathering*, *Characteristics of Games*):**
  * **Color Pie & Hard Capability Bans ("Queen Problem"):** Without hard bans, customizable builds converge on one "good-stuff" meta. Explicitly *forbid* factions from performing specific effects (not just soft efficiency tweaks) to preserve distinct identity & counter ecosystems.
  * **Mana Curve & Tempo vs. Card/Resource Advantage:** Players trade long-term *Resource Advantage* (2-for-1s, draw engines) for immediate *Tempo* (board initiative per unit time/cost) — keeping both win paths orthogonal.
  * **Skill vs. Variance Orthogonality:** *Not zero-sum.* Variance controls **small-sample upsets/replayability**; skill controls **large-sample expected win rate**.
* **Mark Rosewater (GDC 2016 — *"Twenty Years, Twenty Lessons Learned"*):**
  * **Lenticular Design:** Simple, intuitive surface for beginners concealing deep synergies, timing traps, and counterplay for veterans (low complexity floor, high skill ceiling).
  * **Lesson #18 — *"Restrictions Breed Creativity"*:** Hard constraints kill choice paralysis and autopilot builds.
  * **Lesson #13 — *"Make the Fun Part Also the Correct Strategy to Win"*:** Players optimize fun out of a game if optimal play is passive/turtle-heavy; align incentives so expressive, kinetic play *is* the highest-EV path.
  * **Emotional Spikes Over Bland Averages (Lessons #6, #8, #11):** *"If everyone likes your game, but no one loves it, it will fail."* Design memorable, sharp peaks rather than safe, lukewarm consensus.

---

## 5. Cross-Volume Master Synthesis Checklist

1. **Readable Before Realistic:** Enforce sub-second silhouettes, Half-Lambert + Fresnel rim separation, chest-up contrast, 3-phase animation wind-ups, and Threat-Level dynamic audio ducking over naive HDR loudness.
2. **Fairness at the Frame & Packet Layer:** Pair ECS rollback + **150–200 ms rewind clamps** + **Defensive Escape Overrides** with **80–150 ms Input Buffering**, **80–120 ms Coyote Time**, and **off-screen AI attack lockouts / token pools**.
3. **Orthogonal Verbs & Push-Forward Loops:** Differentiate enemies/classes via *behavioral verbs* (OUD) and hard bans (Color Pie), couple survival to aggression (*Glory Kill/Shield Siphon*), and teach silently via *Kishōtenketsu* + Romero sightline loops.
4. **Adaptive Pacing Over Dumb Timers:** Drive enemy flow with *Flow Distance*, **Active Area Sets** (~75% rear spawns out of LoS), **Survivor Intensity** 4-phase cycles, and *3D Spatial Hash + Flow Fields + ORCA* for clean 50–200 agent swarms.
5. **Align Fun = Optimal:** If camping, mono-building, or hoarding elites wins, players will do it and hate it — align resource curves, tempo vs. value, and *Lenticular* mechanics so the most thrilling play wins.
