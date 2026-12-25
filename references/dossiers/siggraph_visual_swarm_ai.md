# SIGGRAPH, Valve & GDC Technical Dossier: Visual Readability, Swarm/Director AI & Combat Animation Engineering

**Purpose:** Foundational engineering and perceptual-design reference for multiplayer game mechanics, swarm AI, adaptive pacing, and combat legibility, synthesized from landmark SIGGRAPH papers, Valve AIIDE publications, and GDC engineering talks.

---

## 1. Illustrative Rendering & Perceptual Readability (SIGGRAPH 2007 — Valve)

**Source:** Jason L. Mitchell, Moby Francke, and Dhabih Eng, *"Illustrative Rendering in Team Fortress 2"* (SIGGRAPH 2007).

### 1.1 Perceptual Goal: Sub-Second Combat Recognition
* **Design Target:** Sub-second (`< 0.5s`) identification of **class**, **team**, and **active weapon** at arbitrary combat distances, regardless of dynamic map lighting or chaotic VFX.
* **Art Direction Lineage:** Inspired by early-to-mid 20th-century commercial illustrators (J.C. Leyendecker, Dean Cornwell, Norman Rockwell), replacing photorealistic surface noise with clear value/hue hierarchy and sharp silhouette separation.

### 1.2 Silhouette & Value/Saturation Hierarchy
* **Silhouette-First Class Readability:** Every character class is engineered to read unambiguously from silhouette alone—including negative space/gaps between limbs and distinctive weapon profiles—before any texture or shading detail is evaluated.
* **Environment vs. Interactive Foreground Separation:**
  * **Environments:** Locked into a relatively desaturated, narrow middle-value range with muted detail so background geometry never competes for foveal attention.
  * **Characters & Interactive Objectives:** Utilize controlled shifts in luminance and higher color saturation (warm RED vs. cool BLU palettes) so gameplay-critical actors naturally draw focus out of visual clutter.
* **Chest-Up Value & Contrast Gradient:** Character textures deliberately push lighter values and stronger local contrast toward the upper torso, shoulders, head, and weapon silhouette ("chest-up" concentration), while muting and darkening the legs/lower body. This guides eye tracking straight to headshots, facial expressions, and weapon telegraphs.

### 1.3 View-Independent Shading: Half-Lambert + Warped Diffuse Ramp + Ambient Cube
Standard Lambertian diffuse ($\hat{n} \cdot \hat{l}$, clamped at $0$) terminates at $90^\circ$, crushing back-facing character geometry into flat black shadows that destroy form readability. TF2's view-independent term combines:
1. **Modified Half-Lambert Term:**
   $$\left( \alpha (\hat{n} \cdot \hat{l}_i) + \beta \right)^\gamma$$
   * Scale $\alpha = 0.5$ and bias $\beta = 0.5$ remap $\hat{n} \cdot \hat{l}_i \in [-1, 1]$ into $[0, 1]$, wrapping diffuse illumination smoothly around the form.
   * Unlike *Half-Life 2* (which used $\gamma = 2$), TF2 sets $\gamma = 1$ and passes the normalized value through a **1D warped diffuse lookup ramp** $w()$.
2. **Cool-to-Warm Warped Ramp (Gooch-Inspired):** Rather than darkening shadows toward muddy black/gray, the 1D ramp $w()$ encodes a stylized cel/painterly transition that shifts hues between **cool shadows** and **warm lit tones**, preserving vibrancy and internal volume across the terminator.
3. **Directional Ambient Cube:** Characters sample a spatially varying irradiance volume (**ambient cube**) rather than a flat global ambient constant, grounding characters smoothly inside local room lighting without losing surface legibility.

### 1.4 View-Dependent Shading: Grazing Rim Lighting & Up-Vector Bias
Instead of brittle, aliased comic-book black ink outlines, TF2 isolates character silhouettes from dark or noisy backgrounds using **view-dependent rim lighting** combined with specular highlights:

$$\sum_{i=1}^{L} \left[ c_i k_s \max\left(0, (\hat{v} \cdot \hat{r}_i)^{k_{\text{spec}}} f_s, \quad f_r k_r (\hat{v} \cdot \hat{r}_i)^{k_{\text{rim}}} \right) \right] + (\hat{n} \cdot \hat{u}) f_r k_r a(\hat{v})$$

* **Fresnel Grazing Mask ($f_r$):** Driven by the angle between surface normal $\hat{n}$ and view vector $\hat{v}$ (e.g., $f_r = 1 - (\hat{n} \cdot \hat{v})$), concentrating rim highlights strictly along silhouette edges as surfaces turn away from the camera.
* **Broad Rim Exponent ($k_{\text{rim}}$):** Unlike material-specific tight specular highlights ($k_{\text{spec}}$), $k_{\text{rim}}$ is an artist-tuned broad exponent that paints wide, soft illustrative edge highlights along silhouettes.
* **Dedicated Ambient Up-Vector Term:** The $(\hat{n} \cdot \hat{u}) f_r k_r a(\hat{v})$ term evaluates the ambient cube along the view vector $a(\hat{v})$, masked by $f_r k_r$ and dotted against the world-space **up vector** $\hat{u}$. Even in unlit corners, upward-facing silhouette edges catch a clean, natural rim highlight rooted in the human visual bias that ambient sky/bounce light originates from above.

### 1.5 Multiplayer Balance & Engine Takeaways
* **Never balance visibility via dark skins:** Competitive readability requires a guaranteed minimum silhouette separation term (Fresnel rim + minimum ambient floor) independent of map lightmaps.
* **Texture budgets follow attention budgets:** Allocate high-frequency detail, contrast, and luminance to the upper torso, head, and weapon silhouette; aggressively mute ground-level and environment noise.

---

## 2. Adaptive Dramatic Pacing & Flow-Based Spawning (AIIDE 2009 — Valve)

**Source:** Michael Booth, *"The AI Systems of Left 4 Dead"* (AIIDE 2009, Valve / Turtle Rock Studios).

### 2.1 Spatial Backbone: NavMesh, Escape Route & Flow Distance
* **Navigation Mesh (NavMesh):** Walkable space is represented as connected convex rectangles storing spatial connectivity and **Potential Visibility / Line-of-Sight (LoS)** metadata (*Can area X see area Y?*).
* **Escape Route & Flow Distance:** The Director computes the shortest "straightest possible path" from the starting safe room to the exit safe room (**Escape Route**). Every NavMesh area receives a scalar **Flow Distance** along this graph, giving the AI a unified 1D coordinate system to measure progress, classify spaces as *ahead of* or *behind* the Survivors, and scale encounter/loot placement proportionally.

### 2.2 Active Area Set (AAS) & Out-of-Sight Spawning
* **Active Area Set (AAS):** Rather than simulating enemies across an entire level, the Director maintains a dynamic sliding bubble of NavMesh areas surrounding the Survivor team.
  * Areas entering the AAS dynamically spawn idle **wanderers** ahead of the team.
  * Areas falling behind and exiting the AAS despawn remaining idle infected, allowing a small, recycled entity pool to simulate hundreds of enemies at constant memory/CPU cost.
* **Strict Out-of-Sight Spawning:** Special Infected and hordes spawn inside the AAS exclusively on valid NavMesh areas **hidden from every Survivor's Line of Sight**:
  * **Special Infected:** Positioned opportunistically using spatial queries (e.g., Smokers look for elevated NavMesh areas above the team; Boomers spawn just ahead around blind corners).
  * **Common Mob Flanks:** Roughly **75%** of roaming/triggered mob hordes spawn *behind* the Survivors out of LoS to create flanking pressure while wanderers populate the ahead-flow.

### 2.3 Survivor Intensity Metric
The Director estimates an individual floating-point **Survivor Intensity** score per player and tracks the **team maximum intensity** to govern pacing:
* **Increases Intensity:**
  * Taking damage (proportional to damage received)
  * Becoming incapacitated
  * Being pinned, pulled, or pounced by Special Infected
  * Common Infected being killed in close proximity to the Survivor
* **Decays Intensity:** Decays smoothly toward `0` over time **only when no Infected are actively engaging the team**.

### 2.4 The 4-Phase Adaptive Dramatic Pacing Cycle
Instead of constant attrition or pure RNG, the Director drives the team's collective intensity through a continuous horror-movie tension loop (while scripted set-pieces like Tanks, Witches, and crescendo finales layer on top):

| Phase | Threat Population | Transition Trigger | Engineering Purpose |
| :--- | :--- | :--- | :--- |
| **1. Build-Up** | Full (wanderers, mobs, Special Infected) | Team max Survivor Intensity crosses the **peak threshold** | Escalates pressure organically until a genuine firefight erupts. |
| **2. Sustain Peak** | Full (maximum pressure maintained) | Fixed hold timer of **3–5 seconds** *after* crossing peak | Prevents anti-climactic micro-spikes; guarantees the climax has weight and chaos fully manifests. |
| **3. Peak Fade** | Minimal (stops spawning new mobs/specials) | Intensity decays naturally as active threats are cleared | Transitional buffer so ongoing combat finishes organically instead of vanishing mid-fight. |
| **4. Relax** | Minimal (no mobs, no new Specials; stragglers may remain) | **30–45 seconds** elapsed *or* Survivors advance sufficient **Flow Distance** | Guarantees breathing room to heal, reload, loot, and regroup before looping back to *Build-Up*. |

### 2.5 Stall & Frustration Prevention
* **Flow-Velocity Monitoring (Stall Detection):** Because the Director tracks forward progress along the **Flow Distance** axis, it immediately detects when a team **stalls** (lingering, camping a chokepoint, getting lost, or over-looting).
* **Anti-Stall Pressure:** When forward flow velocity drops below threshold, the Director interprets the stall as insufficient pressure and accelerates Special Infected timers, triggers an unscheduled panic horde, or deploys a roaming Boss Infected to force forward momentum.
* **Adaptive Relief:** Conversely, because transitions into *Relax* are gated by actual *Survivor Intensity* (which spikes proportionally to damage taken and incapacitations), struggling teams naturally trigger peak thresholds earlier and receive guaranteed *Relax* recovery windows rather than getting snowballed by blind timer-based waves.

---

## 3. Swarm, Crowd & Group Motion Models (SIGGRAPH 1987 / 2006 & Modern Hybrid Pipelines)

**Sources:** Craig Reynolds, *"Flocks, Herds, and Schools: A Distributed Behavioral Model"* (SIGGRAPH 1987) & *"Steering Behaviors For Autonomous Characters"* (1999); Adrien Treuille, Seth Cooper, Zoran Popović, *"Continuum Crowds"* (SIGGRAPH 2006); Van den Berg et al. (ORCA / RVO2).

### 3.1 Reynolds' Boids: Local Distributed Steering
Reynolds modeled group motion as an elaborated particle system where each autonomous actor (**boid**) computes local steering vectors strictly from neighbors within a bounded perception radius/FOV:
1. **Separation (Collision Avoidance):** Steer away from nearby flockmates to prevent crowding and mesh overlap.
2. **Alignment (Velocity Matching):** Steer toward the average heading and speed of local flockmates for cohesive directional flow.
3. **Cohesion (Flock Centering):** Steer toward the local center of mass of flockmates to prevent straggling.

Later extensions (Reynolds 1999) added goal-directed primitives (*Seek, Flee, Arrive, Pursue, Evade, Wander, Path Following, Obstacle Avoidance*) combined via bounded steering force:
$$\vec{F}_{\text{steer}} = \text{ClampMagnitude}\left(\vec{V}_{\text{desired}} - \vec{V}_{\text{current}},\ F_{\max}\right)$$

### 3.2 Scaling to 50–200 Combat Swarm Enemies: Why Pure Boids or Pure NavMesh Fails
* **Pure Boids Failure Mode:** Gets trapped in local minima behind concave obstacles, vibrates/jitters in tight corridors, and lacks global topological awareness around walls/ceilings.
* **Pure NavMesh / Pure Flow Field Failure Mode:** Every agent queries identical path corners or identical grid vectors, causing 100 enemies to collapse into a single overlapping conga line or stack onto one point at the target.

### 3.3 Modern Hybrid Architecture: Flow Fields / Continuum Crowds + Local Avoidance + 3D Probes
Action games handling 50–200 simultaneous ground, wall, or aerial swarm enemies fuse three layers with strict **steering priority**:

$$\vec{V}_{\text{desired}} = (\vec{V}_{\text{flow}} \cdot w_{\text{flow}}) + (\vec{V}_{\text{sep}} \cdot w_{\text{sep}}) + (\vec{V}_{\text{avoid}} \cdot w_{\text{avoid}})$$

**Priority Rule:** Immediate Obstacle Avoidance and Overlap Separation **must override** Macro Flow/Cohesion whenever an imminent collision is detected.

1. **Macro Routing — Flow Fields & Continuum Crowds:**
   * **Flow Fields (2D Grid / 3D Voxel Grid):** Bake or dynamically compute directional vectors pointing toward the player across navigable cells (or layered 2D slices / 3D voxel grids for aerial/ceiling-crawling swarms). Lookup cost per enemy is $O(1)$, eliminating per-agent A* recalculation.
   * **Continuum Crowds (Treuille et al., SIGGRAPH 2006):** Models crowds via macroscopic potential fields incorporating **density, speed, and discomfort/cost maps**. Injecting local agent density into the flow field's cost map naturally produces emergent lane formation and dynamic flanking around crowded chokepoints instead of everyone jamming one doorway.
2. **3D Obstacle & Ceiling Avoidance (Whisker / Cone Probes):**
   * Single forward raycasts fail at corners and ceilings (causing binary bounce oscillation).
   * Cast a **3D cone/fan of 3–5 feeler rays/spherecasts** (Center, Left, Right, Up, Down) scaled dynamically by speed:
     $$L_{\text{ray}} = L_{\text{base}} + \|\vec{V}_{\text{current}}\| \cdot t_{\text{lookahead}}$$
   * **Tangent Deflection:** On hit, project steering onto the **perpendicular surface tangent** away from the obstacle/ceiling normal rather than inverting velocity, allowing swarms to skim fluidly along walls, pillars, and overhead ceilings.
3. **Eradicating Mesh Overlap & NavMesh Jitter:**
   * **Inverse-Square Separation + Personal Space Radius:** Replace linear separation with an inverse-square falloff ($\vec{F}_{\text{sep}} \propto \frac{1}{d^2}$) inside a strict personal-space radius, optionally backed by a hard disc/sphere positional relaxation pass so overlapping meshes are physically impossible.
   * **Reciprocal Velocity Obstacles (ORCA / RVO2):** Rather than reactive repulsion forces (where two agents mutually step left, collide, step right, and oscillate), ORCA computes collision-free velocity half-planes assuming shared reciprocal avoidance responsibility, eliminating head-on oscillation and "frozen robot" deadlocks.
   * **Velocity Smoothing & Hysteresis:** Integrate desired velocity through frame-rate-independent `Lerp`/`Slerp` damping and apply small angular dead zones (hysteresis) when opposing forces balance 50/50 so agents commit to a flank direction instead of vibrating frame-to-frame.
   * **Performance Scaling ($O(N^2) \to O(N)$):** Partition agents every frame in a **3D Spatial Hash Grid** (or octree) so separation/ORCA only inspects occupied adjacent cells, and **time-slice** expensive 3D raycast feelers across staggered agent buckets.

---

## 4. Combat Animation, Telegraph Readability & Hitstop Engineering (GDC — Blizzard & Fighting Games)

**Sources:** David Gibson & Matthew Boehm, *"Overwatch: How A Hero Is Mei'd"* & GDC Animation Bootcamp (Blizzard); Junya C. Motomura, *"Guilty Gear Xrd's Art Style"* (GDC 2015, Arc System Works); Capcom fighting game frame-data architecture.

### 4.1 The 3-Phase Attack Envelope
Every melee, ability, or ranged combat action is structured around three functionally distinct frame phases (canonically measured at 60 Hz / 16.67 ms per frame):

| Phase | Role in Combat & Balance | Visual & Animation Execution |
| :--- | :--- | :--- |
| **1. Anticipation / Startup (Wind-Up)** | **Telegraph & Reaction Window.** Fast pokes (e.g., 3-frame jab) punish close spacing; heavy/overhead threats use longer startup to allow human reaction and counterplay. | Weight shift, wind-up coil, weapon draw, and clear audio/VFX cue communicating attack height, arc, and lethality before any hitbox spawns. |
| **2. Active (The Strike)** | **Hitbox Window.** Exact frames where hitboxes overlap hurtboxes to deal damage or apply status. | Crisp snap to maximum extension (often on 1 key frame), backed by **3D smear frames** (stretched limbs/weapons or swapped trail meshes) to convey extreme velocity without motion-blur smearing. |
| **3. Recovery (Follow-Through)** | **Punishment & Commitment Window.** Character returns to neutral; missed ("whiffed") attacks leave the attacker vulnerable during recovery. | Overshoot, settle, and overlapping secondary motion (cloth, hair, recoil) selling mass and momentum. |

### 4.2 Snappy Keyposes, Curves & Lines of Action
* **Breaking Smooth Interpolation ("Limited Animation" & Stepped Curves):** Continuous 60 fps spline interpolation feels floaty and robs strikes of kinetic snap. Both *Overwatch* and *Guilty Gear Xrd* manipulate animation curves aggressively:
  * **Arc System Works:** Deliberately steps/drops intermediate frames ("animation on twos/threes") and swaps/warps meshes on single impact frames so poses snap instantaneously from anticipation to extension.
  * **Overwatch (David Gibson):** Shapes Maya curves with steep acceleration into keyposes, deliberate **overshoots and settles**, and subtle limb squash-and-stretch.
* **Unmistakable Lines of Action:** Every keypose is built around a single dominant curved or diagonal spine/limb axis (**Line of Action**) that drives silhouette energy and directional intent—ensuring an attack's trajectory (overhead, sweep, lunge, recoil) is legible even in a frozen single frame or at high peripheral speed.

### 4.3 First-Person (1P) vs. Third-Person (3P) Animation Decoupling
Multiplayer shooters and first-person melee games face an inherent conflict: fighting-game recovery locks feel heavy and tactical in 3P, but locking camera/movement in 1P feels like input lag or causes motion sickness. Blizzard's solution is **strict presentation-vs-simulation decoupling**:
* **3P World Rig (Readability First):** Built for *opponents and teammates*—prioritizes full-body silhouettes, clear anticipation wind-ups, readable jump/turn telegraphs, and accurate hitbox alignment.
* **1P View-Model Rig (Feel & Precision First):** Built strictly in camera/screen space—allows extreme anatomical cheats, rapid weapon squash-and-stretch, smear frames, and heavy visual recoil settles **while keeping camera aim and player look-control 100% unlocked and responsive**.
* **Client-Side Prediction Alignment:** The 1P rig triggers startup feedback immediately on button press while gameplay hitscans, projectiles, and authoritative recovery cooldowns resolve cleanly on simulation ticks.

### 4.4 Hitstop / Hit-Freeze Without Input Sluggishness
* **What Hitstop Does:** Upon hit confirmation, **hitstop** pauses the attacker, defender (or local animation/physics state) for **3 to 20+ frames** (scaling with attack weight) outside normal startup/active/recovery timers. This sells physical resistance, kinetic mass, and gives the player's brain a clean hit-confirm window.
* **Why Hitstop Does Not Feel Sluggish (3 Engineering Rules):**
  1. **Input Buffering During Hitstop:** Player inputs pressed *during* hitstop (and the tail of recovery) are **captured in an input buffer** and automatically dispatched on Frame 1 when hitstop ends or cancel windows open—preventing dropped combos or "eaten" inputs.
  2. **Cancel / Chain Windows:** Hitstop gives human reaction time to **hit-confirm** (e.g., deciding on-hit to chain into a special vs. blocking on-block), turning a pause into an active tactical advantage rather than dead time.
  3. **Selective / Local Freeze in Multiplayer:** In real-time multiplayer action games where freezing the entire world clock breaks other players' simulation, apply **local animation micro-stalls** (pausing/slowing the weapon view-model, hit VFX, and target flinch pose for a few frames) while keeping camera look, server ticks, and global movement unblocked.
