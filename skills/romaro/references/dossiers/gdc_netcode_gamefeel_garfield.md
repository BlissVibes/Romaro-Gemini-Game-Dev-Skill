# GDC Research Dossier: Multiplayer Netcode & Perceived Fairness, Combat Game Feel & Threat Audio Mixing, and Systemic Meta-Design

---

## 1. Multiplayer Netcode, Authority & Perceived Fairness (GDC)

### 1.1 Timothy Ford (GDC 2017) — *Overwatch Gameplay Architecture and Netcode*

#### Entity Component System (ECS) as a Netcode Enabler
* **Architectural Isolation:** *Overwatch* runs on a strict Entity Component System (ECS) where gameplay state is decomposed into pure data components operated on by decoupled systems. Out of hundreds of gameplay systems handling diverse heroes, projectiles, and movement abilities, the strict ECS boundary isolates the actual **network replication and prediction surface area down to just three core systems**.
* **Why ECS Enables Prediction:** Because simulation state lives cleanly inside components rather than sprawling object hierarchies, the engine can snapshot, serialize, compare, roll back, and replay entity state deterministically without side-effect leaks.

#### Fixed Command Frames, Client-Side Prediction & Rollback Reconciliation
* **Fixed Tick Simulation:** *Overwatch* runs on fixed command frames (natively 16 ms / ~62.5 Hz, and down to ~7 ms / ~143 Hz in tournament environments). Every input packet carries a deterministic command frame timestamp.
* **Aggressive Client-Side Prediction:** Rather than waiting for server round-trip confirmation, the client predicts almost everything locally—movement, complex mobility abilities, projectiles, and rockets—making controls feel immediate despite network latency.
* **Rollback Reconciliation:** When an authoritative server state snapshot arrives and disagrees with the client's predicted history at that command frame, the client **rolls back** to the authoritative server state and **re-simulates (replays)** all buffered unacknowledged command frames up to the current local frame.
* **Time Dilation for Jitter & Packet Loss Mitigation:** Instead of snapping or starving the server command queue during micro-jitter or minor packet loss, the server sends a subtle **time dilation** feedback signal instructing the client to slightly speed up or slow down its simulation clock. This smoothly absorbs network jitter and rebuilds a healthy server-side input buffer before visible desynchronization occurs.

#### "Favor the Shooter" WITH Defensive Escape Overrides
* **Standard "Favor the Shooter" Rule:** For hitscan weapons and standard attacks, the server performs **backwards reconciliation (lag compensation)**: when a shot packet arrives with the shooter's command-frame timestamp, the server rewinds target hitboxes to where they appeared on the shooter's screen at that moment. This prevents high-ping or normal-ping shooters from missing shots that were cleanly lined up on their crosshair.
* **The Perceived-Fairness Failure Mode:** Pure "Favor the Shooter" punishes defenders disproportionately: a player who reacts in time and presses a high-commitment defensive or escape ability (e.g., **Tracer's Blink**, **Reaper's Wraith Form**, **Mei's Ice Block**) still dies on the server and watches their screen snap them back to death after their ability already triggered locally.
* **The Defensive Escape Override (Mitigation Exceptions):** Blizzard engineered explicit server-side exceptions to "Favor the Shooter" for reactive defensive/mobility abilities:
  * If the defender activates a designated escape/invulnerability ability (`Wraith Form`, `Ice Block`, `Blink`, `Phase`-style abilities) and the server receives and processes that defensive activation **before** it processes the attacker's shot confirmation, **the server overrides "Favor the Shooter" and favors the defender**.
  * **Trade-off & Visual Artifact:** The attacker may experience a client-side hit-registration misprediction (seeing a brief blood splatter or hearing a local hit tick that deals zero damage once the server reconciliation rejects the hit), but the defender does not feel cheated out of a clutch reaction.
  * **Design Law:** High-commitment, cooldown-gated defensive/escape abilities require **defender priority overrides** on the server; otherwise latency invalidates reactive counterplay and erodes competitive trust.

---

### 1.2 Valve Source Engine & Riot *Valorant* Networking

#### Lag Compensation & the Max Rewind Clamp
* **Server History Buffer:** Both Source Engine games (*CS:GO*, *TF2*) and *Valorant* maintain a rolling server-side history buffer of authoritative entity positions/hitboxes indexed by tick/timestamp. When a client fires, the server looks up the shooter's render timestamp (accounting for RTT + interpolation delay) and rewinds target hitboxes to validate the hit.
* **Max Rewind Clamp (Anti-Abuse Cap):** Without a ceiling on how far back the server will rewind, a 400–500 ms player (or malicious lag-switcher) can shoot a target who crossed safely behind solid cover half a second earlier on their own screen.
  * Engines enforce a strict **max rewind clamp** (typically in the **150 ms–200 ms** range, depending on the game's competitive tolerance).
  * If a shooter's latency exceeds the clamp, the server **refuses to rewind further**. Beyond that cap, hit compensation degrades gracefully and the high-ping player must manually lead targets—preventing extreme latency from weaponizing backwards wall-bangs against low-ping defenders.

#### Peeker's Advantage & Mitigation
* **Mathematical Formula (Riot *Valorant* Engineering):** Peeker's advantage is the physical time window in which a moving attacker sees a stationary defender before the defender's client renders the attacker:
  $$\text{Peeker's Advantage} = \text{Enemy Client Frame Time} + \text{Enemy 1-Way Latency} + \text{Server Tick/Frame Time} + \text{Your 1-Way Latency} + \text{Network Interp/Buffer Delay}$$
* **Mitigation Strategies (*Valorant*):**
  1. **128-Tick Servers:** Cuts server frame processing time down to ~7.8 ms (versus ~15.6 ms at 64 Hz or ~33 ms at 30 Hz).
  2. **Deterministic Tick & Low-Jitter Routing (*Riot Direct*):** Minimizes one-way transit latency and variance.
  3. **Minimal Configurable Network Buffering:** Keeps the client-side entity interpolation buffer as tight as connection stability permits, because every millisecond of interpolation delay directly adds to peeker's advantage.
  4. **Design Note:** Peeker's advantage can only be *shrunk*, never eliminated; map geometry, wide-swing acceleration, and defensive utility must be tuned around the remaining latency window.

#### Projectile Spawn-Offset Smoothing vs. Hitscan Authority
* **Eye-Space vs. Muzzle-Space Conflict:**
  * **Eye-Space (Camera Origin):** Spawning traces/projectiles from the camera center matches the crosshair 100% and eliminates parallax clipping against nearby cover, but enables "headglitching" (shooting when only the top of the head/camera peeks over cover).
  * **Muzzle-Space (World Barrel Origin):** Physically authentic and prevents headglitching, but causes severe close-range parallax errors where the crosshair clears a corner while the physical barrel shoots into the wall.
* **Projectile Spawn-Offset Smoothing (Overwatch / Source Hybrid):**
  * **Hitscan Authority:** Hitscan traces typically resolve cleanly from the eye/camera ray on the server (with optional muzzle-to-impact visual tracer lines on the client).
  * **Projectile Spawn-Offset & Trajectory Convergence:** For physical projectiles, games like *Overwatch* often spawn the authoritative simulation projectile closer to the center axis ("the nose"/eye) or converge the offset smoothly over a short initial travel distance, while rendering the first-person/third-person visual projectile emerging from the weapon muzzle and smoothly blending onto the authoritative trajectory. This prevents close-range wall-clipping and visual desync without making projectiles feel detached from the weapon model.

---

## 2. Combat Game Feel, Kinesthetics & Dynamic Threat Audio Hierarchy (GDC)

### 2.1 Steve Swink (*Game Feel*) & Jan Willem Nijman (Vlambeer — *The Art of Screenshake*)

#### Steve Swink's Formal Model & ADSR Control Envelopes
* **Definition:** Swink defines Game Feel as *"real-time control of virtual objects in a simulated space, with interactions emphasized by polish."*
* **The ADSR Envelope Applied to Controls & Weapons:** Adapted from audio synthesis, every input/weapon action follows an **Attack, Decay, Sustain, Release** curve:
  * **Attack:** Time from input press to peak response (e.g., acceleration ramp, muzzle ignition, turn-rate wind-up). Crisp combat requires minimal dead-time on Attack.
  * **Decay:** Transition from initial peak impulse into steady-state behavior (e.g., initial recoil kick settling into sustained fire spread).
  * **Sustain:** Steady-state behavior while input is held (e.g., max strafe speed, sustained automatic fire cadence/spread).
  * **Release:** Return to neutral after input ends (e.g., movement friction/deceleration damping, **weapon recoil recovery curve** returning the reticle/camera to baseline).
* **Turn-Rate & Acceleration Curves:** Raw linear response often feels robotic; un-tuned heavy damping feels sluggish. Tuned asymmetric Attack/Release curves (snappy acceleration, controlled micro-deceleration, smooth recoil recovery envelopes) give actions perceived mass without sacrificing responsiveness.

#### Real-Time Forgiveness Mechanics (Input Fairness)
* **Input Buffering:** Caches a player's button press for a short pre-window (commonly ~80–150 ms / a few frames) *before* the action becomes legally executable (e.g., pressing attack/dash/jump just before landing or before a recovery animation finishes) and fires it on the exact first legal frame. Eliminates dropped inputs during high-APM combat.
* **Coyote Time:** A brief grace window (~80–120 ms) after stepping off a ledge during which jump input is still honored. Turns strict edge-pixel failure into forgiving, intuitive kinesthetics.

#### Jan Willem Nijman (Vlambeer) — Tactical "Juice" & Kinesthetic Impact
* **Hitstop (Freeze Frames):** Freezing entity/world simulation (or animation) for a tiny, deliberate window (typically 2–6 frames / ~30–100 ms depending on hit weight) on the exact frame of impact. Communicates kinetic transfer, armor/flesh resistance, and strike authority. *Micro-hitstop* (1–3 frames) works for rapid melee/high-impact shots without breaking flow.
* **Directional Camera Impulse & Screenshake:** Instead of uniform random noise, tie camera kick/shake directionally to recoil vectors, blast origins, and impact angles, scaling amplitude and decay dynamically by damage/caliber so heavy hits pop while light hits stay readable.
* **Layered Kinesthetic Feedback:** Nijman demonstrated that stacking subtle, non-fatiguing micro-layers—muzzle flash, brief enemy hit-flash (white/tint silhouette), directional knockback, persistent debris/casings, pitch-varied audio, micro-hitstop, and damped screenshake—transforms identical underlying math from "lifeless" into visceral combat.

---

### 2.2 Blizzard / DICE Dynamic Combat Audio Mixing (*Overwatch* GDC 2016 — Scott Lawlor & Tomas Neumann: *"The Elusive Goal: Play by Sound"*)

#### Why Naive HDR Mixing Fails in Chaotic Combat
* **Traditional Audio HDR (High Dynamic Range):** Pioneered in shooters like DICE's *Battlefield* and adopted in *Overwatch*, HDR audio dynamically ducks quieter/ambient sounds whenever high-energy sounds (explosions, nearby gunfire) peak, preventing mix muddiness and preserving perceived loudness.
* **The "Loudest Sound Wins" Trap:** In a chaotic 12-player or swarm battle, naive HDR mixing fails tactical readability because **loudness ≠ lethality**. Friendly automatic fire right beside the player's ear or distant explosions can duck out a quiet, lethal threat—such as a flanking shotgun user's footsteps, a sniper charge, or an ambush cue right behind you.

#### Overwatch's Dynamic Threat Scoring & Prioritization Architecture
To enable players to literally *"play by sound"*, Blizzard's Scott Lawlor and Tomas Neumann built a real-time **Threat Level Calculation System** driving the mix:
1. **Per-Entity Rolling Threat Scoring:** Every entity/hero on the map is continuously scored relative to the local player based on:
   * **Proximity & Vector:** Distance to player and whether the enemy is moving toward or flanking the player.
   * **Gaze / Aim Alignment:** *Who is looking at / aiming at you?* (An enemy aiming directly at your back scores dramatically higher than one looking away.) *Who are you aiming at?*
   * **Lethality / Weapon & Ability State:** Active weapon fire, dangerous cooldowns/ultimates, high-burst close-range threats (e.g., Reaper/Pharah/Reinhardt nearby vs. a distant Mercy).
   * **Direct Damage Attribution:** Enemies actively dealing damage to you immediately spike to top threat priority.
2. **Priority Buckets & Dynamic Ducking / Culling:**
   * Entities and cues are routed into **High, Normal, Low, and Cull** processing buckets.
   * **Enemy vs. Friendly Asymmetry:** Friendly footsteps, reloads, and chatter are systematically placed in lower priority buckets and **dynamically ducked** beneath enemy cues.
   * **Boosting High-Threat Cues:** High-threat enemy footsteps, sniper charges, reload/ambush cues, and ultimate callouts receive volume boosts, cleaner frequency separation, and reduced reverb/delay sends so they punch cleanly through friendly gunfire and ambient chaos.
   * **Culling:** Excess low-threat voices are culled entirely rather than competing for headroom.
3. **Path Diversion & Spatial Geometry (Beyond Naive Raycasts):**
   * Simple straight-line occlusion raycasts fail to distinguish an enemy *just around a doorway* from an enemy *behind a solid wall upstairs*.
   * Blizzard implemented **audio path-diversion (pathfinding)** around level geometry to compute realistic sound propagation distances and high-frequency muffling, paired with 3D object-based spatialization (Dolby Atmos) for verticality (above vs. below cues).

---

## 3. Systemic Meta-Design Laws (Richard Garfield & Mark Rosewater GDC)

### 3.1 Richard Garfield (*Magic: The Gathering*, *Characteristics of Games*)

#### The Color Pie & Hard Capability Bans
* **Solving the "Queen Problem":** In customizable/class-based systems, if every faction or build has access to every tool, players converge on a single optimal "good-stuff" build combining all best-in-slot answers.
* **Hard Capability Bans:** Garfield's **Color Pie** divides mechanical capabilities across factions not merely by *efficiency* (soft tuning), but by **hard structural bans**—explicitly forbidding certain factions/colors from performing specific core effects (e.g., Red cannot destroy enchantments efficiently; Blue lacks direct efficient creature destruction without bounce/counter).
* **Systemic Payoff:** Hard weaknesses force asymmetric deckbuilding/loadout compromises, create meaningful counter-play ecosystems, prevent homogeneous metas, and give each faction a distinct mechanical identity.

#### Mana Curve, Tempo vs. Card/Resource Advantage
* **Resource Curve (Mana Curve):** Structuring costs along an intentional distribution curve ensures smooth turn-by-turn resource deployment, balancing cheap early-game efficiency against expensive late-game payoffs.
* **Tempo vs. Card/Resource Advantage (The Core Economic Tension):**
  * **Card/Resource Advantage:** Generating net positive material over the opponent (e.g., 2-for-1 trades, draw engines, efficient AoE removal).
  * **Tempo:** Efficiency of board development and initiative per unit of time/resource spent.
  * **Strategic Tension:** Players can intentionally spend *extra cards/resources* (sacrificing long-term card advantage) to seize immediate **tempo** and win before the opponent's resource advantage can materialize—or absorb early tempo loss to stabilize and out-value late game. Great combat/strategy economies preserve this orthogonal trade-off rather than letting one axis dominate.

#### Skill vs. Variance (Luck) Orthogonality
* **Garfield's Thesis (*Characteristics of Games*, *"Lost in the Shuffle"*):** **Luck and skill are NOT zero-sum opposites.** A game can simultaneously possess high variance (luck) *and* high strategic skill (e.g., Poker, *Magic: The Gathering*).
* **What Variance Actually Controls:**
  * Variance governs **who wins over a small sample size** (allowing underdogs occasional upsets, increasing replayability, and creating dynamic problem-solving around imperfect information/draws), while skill governs **expected win-rate over large sample sizes**.
  * Well-tuned input/output randomness forces real-time adaptation and risk management rather than rote memorization of deterministic openings.

---

### 3.2 Mark Rosewater (GDC 2016 — *"Twenty Years, Twenty Lessons Learned"*)

#### Lenticular Design
* **Definition:** Named after lenticular printing (images that change depending on viewing angle), **Lenticular Design** creates mechanics, cards, or encounters that appear **clean, intuitive, and straightforward to beginners**, while concealing **deep tactical synergies, timing traps, and emergent counterplay for veterans**.
* **Why It Matters:** Avoids overwhelming new players with upfront rules bloat (high complexity floor) while preserving an extraordinarily high skill ceiling—allowing beginners and masters to enjoy the exact same game piece from two different vantage points.

#### *"Restrictions Breed Creativity"* (Lesson #18)
* Giving designers or players unlimited freedom leads to choice paralysis, homogenous optimal builds, and stale gameplay.
* Strict mechanical constraints, color/class bans, cost caps, and scenario limitations force players (and designers) off autopilot and generate inventive emergent combinations.

#### *"Make the Fun Part Also the Correct Strategy to Win"* (Lesson #13)
* **Incentive Alignment:** Players naturally optimize toward victory (*"Given the opportunity, players will optimize the fun out of a game"*).
* If the optimal winning line is passive, repetitive, turtle-heavy, or tedious, players will still play that way—and then resent the game. Mechanics, scoring, and risk/reward curves must ensure that **the most exciting, expressive, kinetic lines of play are also the mechanically optimal path to winning**.

#### Designing for Sharp Emotional Spikes Rather Than Bland Averages
* **Lesson #6 (*"Understand what emotion your game is trying to evoke"*), Lesson #8 (*"The details are where the players fall in love with your game"*), & Lesson #11 (*"If everyone likes your game, but no one loves it, it will fail"*):**
  * Averaging out rough edges to please everyone produces a bland, forgettable experience.
  * Players remember **sharp emotional peaks**—high-tension comebacks, polarizing high-identity mechanics, clutch escapes, and memorable risk/reward moments—even if specific elements feel intense or polarizing. Passion and emotional spikes drive long-term attachment far more effectively than safe, lukewarm consensus.
