# Half-Brain Prototyping, Co-op Logistics, 3D Flying Swarm AI & Multi-Tier Graybox Audit Dossier

> **Dossier Slug:** `half_brain_prototyping_and_coop_logistics_audit.md`  
> **Pipeline Stage:** Stage 2 (`Helium` — Structured Reference & Dossier Assembler, `Flash -> Helium -> Neon -> Carbon`)  
> **Primary Sources:** *Halo: CE* (GDC 2002) · *Titanfall 2* (Respawn GDC) · *Halo 3* (GDC 2010) · *Gears of War* (Epic GDC 2014 & UX GDC) · *Volition* (*Saints Row 2/3*, *Red Faction: Guerrilla*) · *Dead by Daylight* (Behaviour GDC) · *Natural Selection 2* · *Deep Rock Galactic* · *Helldivers 2* (2024–2026 Patches) · *Ubisoft* Co-op (GDC 2011) · *Riot / Stray Bombay* · *Dead Space 3* · *Cursed Problems* (Alex Jaffe) · *Game AI Pro 1–3* (Ch. 24, 28, 17, 18, 21, 33) · *DOOM* (GDC) · *God of War* & *Ragnarök* (GDC) · *Warframe* (2021) · *Left 4 Dead 1/2* · *Darktide* / *Vermintide 2* · Multi-Tier Graybox (*Blood & Truth*, *Spider-Man*, *thatgamecompany*, *XCOM 2*, *Certain Affinity*) · Roblox 2026 Modern Stack  
> **Applicable Romaro Laws:** **Law 1–5** (Asymmetric Balance, Readability & Agency), **Law 10** (Orthogonal Verbs), **Law 11** (Dynamic Threat Audio Ducking), **Law 12** (Co-op Interdependence), **Law 13** (Defensive Escape Overrides)

---

## 1. 30-Second / 2-Second Core Loop & Graybox Prototyping Discipline

### 1.1 Comparative Prototyping & Loop-Validation Matrix

| Game / Studio | Talk / Paper & Primary Locator | Core Metric / Time Loop / Budget | Key Engineering / Design Lesson | Failure Mode / What Was Cut |
| :--- | :--- | :--- | :--- | :--- |
| ***Halo: CE*** (Bungie) | Chris Butcher & Jaime Griesemer, GDC 2002 (`http://www.bungie.net/.../gdc02_jaime_griesemer.pdf` `[Page 5, 9, 18]`) | **30s** AI/Code loop vs. **3m** Design loop; Target budget: **20–25 actors**, **2–4 vehicles**, **~15% CPU** | Tight 30s AI combat cycle nests cleanly inside a 3m encounter/design cycle; strict actor/CPU budgets protect framerate during iteration | Exceeding the 20–25 actor / ~15% CPU ceiling degrades AI simulation fidelity and playtest validity |
| ***Titanfall 2*** (Respawn) | *"Solving Titan-Sized Problems"*, Respawn GDC (`https://www.youtube.com/watch?v=5kFqrI11xTc` — [00:03:33](https://www.youtube.com/watch?v=5kFqrI11xTc&t=213s), [00:09:36](https://www.youtube.com/watch?v=5kFqrI11xTc&t=576s), [00:13:07](https://www.youtube.com/watch?v=5kFqrI11xTc&t=787s), [00:46:52](https://www.youtube.com/watch?v=5kFqrI11xTc&t=2812s), [00:47:15](https://www.youtube.com/watch?v=5kFqrI11xTc&t=2835s), [00:52:21](https://www.youtube.com/watch?v=5kFqrI11xTc&t=3141s), [00:57:23](https://www.youtube.com/watch?v=5kFqrI11xTc&t=3443s)) | 4-Layer Combat Stack: **Atomic (`<1s`)** / **Technique (`~2s`)** / **Tactical (`~10s`)** / **Strategic (`5–10m`)** | **20s+ TTK breaks Atomic shooting** unless bridged by a **`~2s` Technique layer** (shields, dashes, counters); prove **MP depth before SP** | **1v1 sandbox bias** ruins **6v6 objectives**; cut **limb-disabling gun-arm loss** (robs player agency) and **unwarned railgun knockbacks** |
| ***Halo 3*** (Bungie) | Jaime Griesemer, GDC 2010 (`https://www.youtube.com/watch?v=8YJ53skc-k4` — [00:33:00](https://www.youtube.com/watch?v=8YJ53skc-k4&t=1980s), [00:44:00](https://www.youtube.com/watch?v=8YJ53skc-k4&t=2640s), [00:45:24](https://www.youtube.com/watch?v=8YJ53skc-k4&t=2724s), [01:01:03](https://www.youtube.com/watch?v=8YJ53skc-k4&t=3663s)) | Sniper fire rate tweak: **`0.5s -> 0.7s`**; Min test FPS: **`≥30 FPS`**; Lighting loss: **`~15-pt` AI perception drop**; Min tuning delta: **`≥10%`** | **"Overshoot and come back"** (`≥10%` changes so testers actually feel the delta); **never playtest `<30 FPS` or without lighting** | Filing balance bugs before encounter **flow stabilizes** wastes cycles chasing moving targets |
| ***Gears of War*** (Epic Games) | Jay Hosfelt, Animation Prototyping, Epic GDC 2014 (`https://www.youtube.com/watch?v=a-zKMzboOec` — [00:02:19](https://www.youtube.com/watch?v=a-zKMzboOec&t=139s), [00:15:19](https://www.youtube.com/watch?v=a-zKMzboOec&t=919s), [00:23:10](https://www.youtube.com/watch?v=a-zKMzboOec&t=1390s)) | **Marshmallow Challenge** paradigm; **`1–2` variable daily iteration rule** | Combat grayboxes require **auto-rigged bipeds + key poses / hit-reacts**, not pure sliding cubes | Pure moving cubes fail to convey silhouette, telegraphing, melee reach, or stagger timing in combat tests |
| **Volition** (*SR2*, *RF:G*, *SR3*) | Greg Donovan, *"The Vertical Slice Challenge"* (`https://www.youtube.com/watch?v=1h4M7zDPg1Y` — [00:19:11](https://www.youtube.com/watch?v=1h4M7zDPg1Y&t=1151s), [00:24:05](https://www.youtube.com/watch?v=1h4M7zDPg1Y&t=1445s), [00:36:26](https://www.youtube.com/watch?v=1h4M7zDPg1Y&t=2186s)) | *Saints Row 2*: **`94,000` bugs** (vs. **`40k` avg**); *RF:G*: **4 tech demos**, **Dust remade `4+` times** | Vertical slice must exercise the real game loop and networking from day one | **Shotgun feature approach + late co-op** (*SR2*); **4 tech demos without a core loop** (*RF:G*); **smoke-and-mirrors visual bar debt** (*SR3*) |
| ***Dead by Daylight*** (Behaviour) | Dave, Behaviour GDC (`https://www.youtube.com/watch?v=EDO9SrOi1TE` — [00:05:55](https://www.youtube.com/watch?v=EDO9SrOi1TE&t=355s), [00:43:22](https://www.youtube.com/watch?v=EDO9SrOi1TE&t=2602s)) | **1v1 cardboard-split TV** prototype (extra lives simulating **4v1**); Telemetry quarantine: **first `2 weeks`** | Prove asymmetric tension with the cheapest physical/local hack before building network architecture | Reading telemetry inside the **first 2 weeks after asymmetric patches** captures meta-learning noise, not true balance |
| ***Natural Selection 2*** (Unknown Worlds) | Dev postmortem / prototyping discipline | Console-joined untextured **Marine-vs-Skulk box (`zero UI`)** | Validate core asymmetric feel in an untextured box with zero HUD before investing in systems | **Spark engine scope trap** slowed content velocity; **cut Marine Taser** and **deferred Combat Mode** |
| ***Deep Rock Galactic*** (Ghost Ship Games) | Dev postmortem / prototyping discipline | **`3-minute` cave loop first** + **Bosco** solo companion valve | Lock the repeatable extraction/cave micro-loop immediately; preserve solo playability via a capable AI companion | Overbuilding meta progression before the 3-minute cave loop feels great |

### 1.2 Graybox Prototyping Rules Checklist
1. **Layer Validation:** Confirm **Atomic (`<1s`) -> Technique (`~2s`) -> Tactical (`~10s`) -> Strategic (`5–10m`)** links before scaling content. Any **20s+ TTK** target demands an engaging **`~2s` Technique layer**.
2. **Test Rig Hygiene:** Enforce **`≥30 FPS`**, baked/representative **lighting** (avoiding the **`~15-pt` AI perception drop**), and **auto-rigged bipeds with poses/hit-reacts** (never raw moving cubes).
3. **Iteration Cadence:** Change **`1–2` variables daily** and tune in **`≥10%` increments** ("overshoot and come back"). Defer balance bug filing until flow stabilizes.
4. **Asymmetric Telemetry Discipline:** Discard the **first `2 weeks`** of live telemetry after asymmetric balance patches.

---

## 2. Co-op Logistics, Active Reload UX & Support Agency

### 2.1 *Helldivers 2* Live-Meta Postmortem (2024–2026)

| System / Entity | Baseline Spec / Failure Mode | Root Cause of Random-Lobby Failure | Patch / Hotfix Evolution | Concrete Numbers & Mechanics |
| :--- | :--- | :--- | :--- | :--- |
| **Backpack Team-Reload** | **Near-`0%`** random-lobby usage | Requires **backpack slot sacrifice**, chaotic **drop-swap**, and clashes with **silent solo-reload reflex** | Community demand to **reload directly from the gunner's own pack/rack** | Eliminating slot sacrifice and drop-swap friction is mandatory for random-queue co-op logistics |
| **Exosuits** (*EXO-45 Patriot*, *EXO-49 Emancipator*) | *EXO-45 Patriot*: **`1000` gatling + `14` rockets**; *EXO-49 Emancipator*: **`200` AC shells**; **`600s` CD** | **Non-reloadable brick abandonment** + severe arm fragility + accidental self-damage / friendly crush | **Hotfix `01.000.103`** | Fixed **turn rocket self-hit** on *EXO-45 Patriot* |
| **Exosuit Durability & Economy** | Glass-cannon limbs made high-CD mechs feel punishing | Fragile limbs and low call-in count reduced squad uptime | **Patch `01.002.001`** | **Hull `600 -> 850`**, **Cockpit `450 -> 500`**, **Armor `2 -> 3`**, **Arm `250 -> 350`**, **Leg `500 -> 600`** |
| **Exosuit Charge Count** | High downtime between call-ins | **`2` uses** per mission overly constrained tactical pacing | **Patch `01.002.200`** | Call-in uses increased **`2 -> 3`** |
| **Exosuit Friendly-Fire & Mobility Safety** | Team-kills from crush boxes & total mission-brick on leg break | Overly large crush zones & zero residual mobility after limb loss | **Patches `6.1.0` & `6.2.2`** | **Shrunk friendly-crush zones**, **`50%` arm explosion resist**, **no total leg-break immobility** |

### 2.2 Active Reload UX, Co-op Dynamics & Fairness Perception

| Principle / Case Study | Primary Source & Exact Locator | Core Failure / Anti-Pattern | Proven Solution / Equation |
| :--- | :--- | :--- | :--- |
| ***Gears of War* Active Reload UX** | *"Bridging the Gap Between UX Principles and Game Design"*, Epic GDC (`https://www.youtube.com/watch?v=73Pqsk74Jc0` — [00:24:14](https://www.youtube.com/watch?v=73Pqsk74Jc0&t=1454s)) | **Pre-Active spawn exploit** (dumping mag in spawn for buff) + **Beginner Avoidance "Double Punishment" trap** (missing sweet spot jams weapon + loses buff) | **"Magic Bullets" last-round floor** (removes incentive to pre-burn whole mag) + ***GoW3* non-stacking "Hot Shots"** |
| **Co-op Structure & Pacing** | Patrick Redding, Ubisoft GDC 2011 (`https://www.youtube.com/watch?v=uViXS7ozcM8` — [00:18:41](https://www.youtube.com/watch?v=uViXS7ozcM8&t=1121s), [00:24:08](https://www.youtube.com/watch?v=uViXS7ozcM8&t=1448s), [00:31:03](https://www.youtube.com/watch?v=uViXS7ozcM8&t=1863s), [00:37:42](https://www.youtube.com/watch?v=uViXS7ozcM8&t=2262s)) | Prolonged **Exotic Challenges / Gating**; helpless downed states | Favor **organic visual timers** (e.g., Smoker tongue) + **downed partial agency** (*Splinter Cell* **sidearm/duck**) |
| **Support Agency** | *Riot / Stray Bombay* (`https://www.youtube.com/watch?v=Fo-238XJaq8` — [00:24:31](https://www.youtube.com/watch?v=Fo-238XJaq8&t=1471s)) | Passive heal-bot roles stripping combat excitement | **Moira frontline support agency** — tie sustain/resource loops to aggressive frontline participation |
| **Concurrent vs. Sequential Co-op Tasks** | *Dead Space 3* (`https://www.youtube.com/watch?v=Fcydma5D7nc` — [00:21:29](https://www.youtube.com/watch?v=Fcydma5D7nc&t=1289s)) | Sequential **"Rubik's Cube" tasks** where teammates stand idle waiting | **Concurrent "Hold-While-I-Do-X"** encounters where both players stay under pressure simultaneously |
| **Co-op Win-Rate Perception** | Alex Jaffe, *"Cursed Problems"* (`https://www.youtube.com/watch?v=8uE6-vIi1rQ` — [00:35:35](https://www.youtube.com/watch?v=8uE6-vIi1rQ&t=2135s)) | True 50/50 odds feel unfair in co-op PvE/squad games | Target **`~70%` co-op win-rate** fairness perception to sustain squad morale and retention |

---

## 3. 3D Flying Swarm AI, Disabler Scaling & Multi-Tier Graybox Metrics

### 3.1 Tokenized Swarm AI, 3D Navigation & Hit-Token Equations

| Reference / Game | Exact Source / Locator | Core Algorithm / Pool / Formula | Operational Rule / Parameter |
| :--- | :--- | :--- | :--- |
| **Belgian AI Circle Grid** | *Game AI Pro 1* Ch. 28, Michael Dawe `[Page 2-7]` | **Outer Approach Circle (`Grid Cap 12`)** + **Inner Attack Circle (`Attack Cap 10`)** + **dynamic slot stealing** | Prevents dogpiling and guarantees readable melee/flank spacing around players |
| ***DOOM* (2016) Combat Tokens** | *DOOM* GDC (`https://www.youtube.com/watch?v=2KQNpQD8Ayo` — [00:06:18](https://www.youtube.com/watch?v=2KQNpQD8Ayo&t=378s), [00:33:59](https://www.youtube.com/watch?v=2KQNpQD8Ayo&t=2039s), [00:34:38](https://www.youtube.com/watch?v=2KQNpQD8Ayo&t=2078s), [00:41:51](https://www.youtube.com/watch?v=2KQNpQD8Ayo&t=2511s)) | **Token stealing**, **post-release global token cooldown**, **Combat Pause** during lock-in animations | Pair with **half-walls** in **360° arenas** to break crossfire sightlines cleanly |
| **Visual Fire vs. Hit-Token Delay** | *Game AI Pro 3* Ch. 33, Sergio Ocio Barriales `[Page 2-10]` | $$\text{delay} = \text{delay}_{\text{base}} \times \prod \text{rule}_i$$ | **`0.5x`**: distance `<5m` or `<30°` charge; **`2.0x`**: player crouch / cover / facing `>170°` / fleeing |
| ***God of War* & *Ragnarök* Aggression** | Mihir Sheth, GDC (`https://www.youtube.com/watch?v=hE5tWF-Ou2k` — [00:08:48](https://www.youtube.com/watch?v=hE5tWF-Ou2k&t=528s), [00:12:50](https://www.youtube.com/watch?v=hE5tWF-Ou2k&t=770s), [00:16:54](https://www.youtube.com/watch?v=hE5tWF-Ou2k&t=1014s), [00:20:25](https://www.youtube.com/watch?v=hE5tWF-Ou2k&t=1225s)); *Ragnarök* Accessibility (`https://www.youtube.com/watch?v=iA8tpcHwVtg&t=754s`) | **`14`-token aggression pool**, **front-crescent aggression zone**, **off-screen quadrant locking** | Use **orbiting reticle threat arrows** (not screen-edge flashes); **hold/stick escapes** instead of button mashing |
| **Steering, Flocking & 3D SVO Flight** | *Game AI Pro 1* Ch. 24 & *Game AI Pro 2* Ch. 17 (Graham Pentheny); *Game AI Pro 2* Ch. 18 (Andrew Fray); *Game AI Pro 3* Ch. 21 (Daniel Brewer) | **Context Steering** (interest/danger maps) + **SVO (Sparse Voxel Octree) 3D flight** | Decouples local obstacle/ally avoidance from global 3D volumetric pathfinding |
| ***Warframe* Pacing** | Daniel Brewer, 2021 Ch. 7 `[Page 6-12]` | Dynamic spawn/intensity wave pacing | Prevents flat exhaustion or empty lulls across multi-room objectives |
| ***Left 4 Dead* Director & Solo Disabler Valves** | Mike Booth, 2009 `[Page 47-50, 58-82]`; *Darktide* vs. *Vermintide 2* vs. *L4D2* | **AI Director** + **SurvivorBots**; *L4D2* ***Last Man on Earth*** solo valve | ***Darktide* Trapper (`0` self-release wipe)** punishes solo players harshly vs. ***Vermintide 2* geared bots** and explicit solo-mode disabler escape valves |

### 3.2 Multi-Tier Graybox Level Design Metrics

| Technique / Rule | Primary Source & Exact Locator | Concrete Spec / Spatial Check |
| :--- | :--- | :--- |
| **Vertical Strata Color-Coding** | *Blood & Truth* (`https://www.youtube.com/watch?v=mbOPAHwQmhk&t=294s`); *Spider-Man* (`https://www.youtube.com/watch?v=Bix1nLgneR4&t=1275s`, `&t=1415s`) | Color-code distinct **vertical elevation strata** directly in graybox to make traversal and sightline tiers instantly legible |
| **Asymmetric Landmarks & Squint Test** | *thatgamecompany* (`https://www.youtube.com/watch?v=Q1Tczf8vxCM&t=340s`, `&t=727s`) | Place **asymmetric directional landmarks** visible across the space; run the **squint test** to verify silhouette and value hierarchy |
| **Combat Tier Step-Ups** | *God of War* (`https://www.youtube.com/watch?v=eSB29qx6sWw&t=918s`) | Use **`3m` combat tier step-ups** for clear vertical framing and melee/ranged separation |
| **Clearance & Cover Density** | *XCOM 2* (`https://www.youtube.com/watch?v=5jrq5rDI4dk&t=237s`) | Enforce **`2×` clearance "One-Wide Rule"** on paths/chokepoints + a **sea of low cover** to maintain tactical agency |
| **Sightline & Framing Checks** | *Certain Affinity* (`https://www.youtube.com/watch?v=PxpjRuATxKE&t=528s`, `&t=614s`) | Audit **pin-hole sightline checks** (eliminate unintended cross-map snipe cracks) + **T-junction vertical framing** |

### 3.3 Roblox 2026 Modern Stack (High-Density 3D Swarm & Co-op Architecture)

| Layer | Roblox 2026 Primitive / API | Budget / Configuration / Purpose |
| :--- | :--- | :--- |
| **Server Swarm Simulation** | **Parallel Luau (`Actor`)** + flat numeric arrays | Offload steering, SVO/context-steering, and token evaluation off the main serial thread using cache-friendly flat numeric buffers |
| **Network Replication** | **`UnreliableRemoteEvent`** + raw **`buffer`** | **`<=900B` packet cap**, **`10–14B` per agent** at **`10–20 Hz`** (64–90 agents per packet before header overhead) |
| **Client Bulk Transform & LOD** | **`workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)`** + **`Skinned MeshPart` distance LOD** | Batch-update hundreds of swarm visuals per frame without triggering per-Part property replication/physics overhead |
| **Authority & Input** | **`Server Authority`** + **`Input Action System`** (`InputContext`, `InputAction`) | Authoritative movement/hit validation paired with clean context-switched bindings (combat / downed / mech / UI) |
| **Character & Rigging** | **`Character Controller Library`** + **`AnimationConstraint`** joints | Modern physics-consistent movement controllers and constrained articulated rigs (bipeds, mechs, procedural hit-reacts) |
| **Dynamic Threat Audio (Law 11)** | **`Audio API`** (`AudioPlayer`, `AudioEmitter`, `AudioListener`, `Wire`) | Dynamic threat ducking and spatial priority routing wired directly into the audio graph |
| **Live Balance Tuning** | **`ConfigService`** | Hot-tune `≥10%` balance deltas, token caps, and patch parameters without full server restarts |
