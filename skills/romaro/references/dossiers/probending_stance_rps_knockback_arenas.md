# Romaro Research Dossier: Stance-RPS, Simultaneous-Read Pacing & Multi-Zone Knockback Arenas

> **Domain:** Fast-Paced Hexagonal Stance Combat, Ring-Out Physics, Simultaneous-vs-Real-Time Tempo, and Asymmetric Elemental Arenas  
> **Trigger Project:** *BendingArenaGame* (Pro-Bending Arena — Roblox prototype -> Unreal Engine 5 target)  
> **Romaro Laws Anchored:** Laws 1, 3, 4, 5, 7, 9, 10, 11, 12, 13

---

## 1. Primary Vault Sources (GDC, Game AI Pro & Historical GDDs)

### 1.1 PlatinumGames' *The Legend of Korra* GDD Ver. 2.1 (Feb 5, 2014)
* **Source:** `https://archive.org/details/legend-of-korra-platinumgames-gdd-2014-02-05` (`[Pages 10–14]`)
* **Key Architectural Lessons:**
  * **Foot-Fault Tempo Fix (`[Page 13]`):** Show-canon Pro-Bending stops play with referee whistles whenever a fighter steps across a zone line. PlatinumGames explicitly replaced referee stops with **hard invisible zone-line barriers** so combat tempo never stalls on rule-enforcement menus.
  * **Threshold Multi-Zone Knockback (`[Page 13]`):** Knockback distance scaled directly to the percentage of HP lost in an exchange—specifically **`2/3 HP` loss = 2-zone knockback**, **`100% HP` loss = 3-zone instant ring-out**—paired with `"Zero Hour"` (brief stun at `0 HP` followed by `2×` attack power comeback state).
  * **Why PlatinumGames' Model Fails PvP Multiplayer (`[Page 10, 12]`):** Relied on single-player slow-motion 8-way QTE `"Clash Mode"` (`[Page 10]`) and 3-minute HP-attrition rounds (`[Page 13]`) with AI teammates (`Mako`/`Bolin`). Slow-motion QTEs cannot run in synchronous 3v3 PvP, and 3-minute HP attrition violates a **10–20 second** high-intensity round budget.

### 1.2 Ben Brode — *Designing 'MARVEL SNAP'* (GDC)
* **Source:** `https://www.youtube.com/watch?v=HjhsY2Zuo-c&t=1611s` (`[00:26:51–00:29:03]`)
* **Simultaneous-Reveal & Context Law:** Brode recounted that early simultaneous-reveal prototypes without board context felt flat and random (*"yo this game sucks"*, `[00:27:25]`). Simultaneous mindgames only become strategic when the board provides **asymmetric spatial context** (*Locations* / terrain anchors) so players can deduce *where* and *what* an opponent is incentivized to play—and double-bluff around those incentives (`[00:27:37–00:29:03]`).

### 1.3 *Game AI Pro 2*, Ch. 25 — *Monte Carlo Tree Search and Related Algorithms for Games*
* **Source:** `http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter25_Monte_Carlo_Tree_Search_and_Related_Algorithms_for_Games.pdf` (`[Pages 3, 7–8]`)
* **Yomi vs. Uniform Nash Coin-Flips:** Pure symmetric Rock-Paper-Scissors (`[Page 3, 7]`) converges to a flat `33% / 33% / 33%` mixed-strategy Nash equilibrium—statistically indistinguishable from rolling a die. David Sirlin's **"Yomi"** (`[Page 8]`, `[Sirlin 08]`) emerges only when **payoffs are asymmetric across board states** (knockdown/wakeup, corner/rope proximity, stamina/posture thresholds), forcing players to weight risk-reward rather than guess blindly.

### 1.4 Insomniac Games — *Thwips and Hugs: The Animation of 'Marvel's Spider-Man 2'* (GDC)
* **Source:** `https://www.youtube.com/watch?v=WMlEyfqVZLk&t=1195s` (`[00:19:55–00:20:06]`)
* **Super Knockbacks With Fast Recovery:** Massive arena-spanning knockbacks feel exhilarating only when paired with **crisp, quick recovery transitions** so launched players re-enter combat immediately rather than watching long, agency-stripping ragdoll animations.

### 1.5 Jason VandenBerghe — *Forging Honor: Providing a Coherent Vision for a New IP* (GDC) & Timothy Ford — *Overwatch Netcode* (GDC 2017)
* **Source (`Forging Honor`):** `https://www.youtube.com/watch?v=SN8RjXYjJe4&t=326s` (`[00:05:26]`) — Directional stance ("Art of Battle") readability vs. multiplayer reaction reality.
* **Netcode Rule (`Overwatch` GDC 2017, Law 13):** Isolate deterministic simulation state in an ECS/tick-state layer, enforce a **`150–200 ms` max lag-comp rewind clamp**, and grant **Defensive Escape Overrides** so clutch parries/deflects processed by the server before attacker hit confirmation favor the defender.

---

## 2. Sister-Game Postmortems & Concrete Quantitative Benchmarks

| Game / System | Core Mechanic Tested | Failure Mode / Live Meta Trap | Patch / Structural Fix & Concrete Numbers |
| :--- | :--- | :--- | :--- |
| ***For Honor*** (Ubisoft) | Directional Stance RPS + Environmental Ledges | **1. Reaction "Turtle Meta":** `500–600 ms` attacks were 100% reactable and parries dealt `40–50` dmg, turning duels into staring contests.<br>**2. "Ledge Meta":** Launch *Throw Distance* gear stats let Warlord/Raider convert one neutral Guard Break into a cross-room instant ledge kill. | **Aug 2020 Core Combat Update (CCU):** Hid the **first `100 ms`** of attack indicators/animations (forcing **read-based RPS**), standardized `500 ms` openers, cut damage ~`20–30%`.<br>**Ledge Nerf:** Deleted Throw Distance gear stats, nerfed neutral throw distance, and pushed hazards back so instant ring-outs require cornering/setup. |
| ***Omega Strikers*** (Odyssey Interactive) | 3v3 Knockback & Ring-Out Brawler | Traditional HP bars make ring-outs feel disconnected from chip damage; single-hit ring-outs feel cheap at center map. | Replaced lethal HP with a **`0–100%` Stagger Bar** (regenerates after **`2.5 s`** out of combat). Filling Stagger triggers **Staggered state** (multiplied knockback -> multi-zone/Ring-Out). **Evade (`25%` Energy)** grants brief knockback immunity; **Energy Burst (`100%` Energy)** provides a point-blank reversal. |
| ***Atlas Reactor*** (Trion) & **IDW *Pro-Bending Arena* Board Game** | Simultaneous-Reveal Turn Resolution (`WEGO`) | *Atlas Reactor*'s **`20 s` decision timer** + 4-phase resolution (`Prep -> Dash -> Blast -> Move`) produced **`~25 s` per single move** (`15–20 min` matches). Even a `4 s` card timer + `2 s` resolve = `24 s+` for 4 moves, killing a **10–20 s round** and stripping real-time martial-arts kinesthetics. | Keep *Atlas Reactor*'s **deterministic priority hierarchy** (`Brace/Prep -> Dash/Weave -> Strike/Blast`), but execute it **continuously in real time** over a discrete hex grid (eliminating menu pauses). |
| ***Mega Man Battle Network* / *One Step From Eden*** | Real-Time Split-Grid Action-RPG | Free-floating 3D movement blurs projectile hitboxes and zone boundaries under latency; pure turn-based kills flow. | **Partitioned team tile grid** (`3×3` per side) with instant **discrete tile-hop movement**, *AreaGrab* territory theft (= Pro-Bending Zone Advance), and regenerating **Mana/Breath** capping bursts to **2–4 deliberate casts per clash**. |
| ***Untitled Boxing Game*** (Roblox) | High-Latency Stance, Feint & Guard-Break RPS | On Roblox's **`80–150 ms` RTT** servers, twitchy sub-`150 ms` reaction parries desync; passive blocking stalls rounds. | **4-Part Read Triangle:** (1) Attacks chip **Block Health** (`0%` Block = **`~2 s` Block Break stun**); (2) **Perfect Dodge (PD)** phases through predictable swings; (3) **Counters** deal **`+25%+`** windup punish; (4) **Feints** bait PD fishers; (5) **`0%` Stamina** attempt = **`~2 s` Stamina Break**. |

---

## 3. Synthesis Rules for *BendingArenaGame* (Stage 4 Design Constraints)

1. **Never Use Menu-Paused WEGO for 10–20s Rounds:** Use **Real-Time Hex-Snap Stance Action** — discrete hex-to-hex hops (`0.20 s`) with continuous real-time execution, preserving *Battle Network* hitbox determinism and martial-arts flow.
2. **Anchor Stance RPS to Board Context (*Marvel Snap* + *Sirlin Yomi* Rule):** Place **Earth Disc Ports** and **Curved Water Grates** on specific hexes so players read *which* hex an opponent steps onto to predict their next element/bank angle.
3. **Gate Multi-Zone Knockback Behind a `0–100%` Balance (Posture) Bar (*Omega Strikers* + *For Honor* Rule):** Stable fighters (`0–69%`) take at most a 1-zone push on Heavy/Guard-Break; Staggered fighters (`70–100%`) suffer **2-Zone Launches** and **Zone 2 -> Water Ring-Outs**, preventing cheap 1-mistake neutral ledge deaths.
4. **Enforce a `4-Pip Breath (Chi)` Push-Forward Loop (Law 10 & Rosewater Lesson #13):** Cap burst chains to **2–4 moves** per clash, with **zero passive regen while backpedaling**; refill via risky **Center Breath (`0.75 s`)**, **Perfect Deflect (`+2 Pips`)**, or **Zone Advance (`+2 Pips`)**.
5. **Protect Reactive Defenses in Netcode (Law 13):** Server-authoritative hex grid, `180 ms` max rewind clamp, and **Defender Escape Override** for `BRACE/DEFLECT` and `WEAVE`.

---

## 4. "Rapido" Real-Time Skillshot & Camera Architecture (*Mario Strikers*, *Battlerite*, *League of Legends*, *Smite*)

### 4.1 Primary Vault & GDC Citations
* **Riot Games — *League of Legends* Class/Counterplay Framework & Live Balance:** `C:\Users\Mark\.gemini\config\skills\romaro\references\dossiers\league_of_legends.md`, *Balancing League of Legends for Every Player, from Bronze to Bengi* (`Source: https://www.youtube.com/watch?v=ii_Q4OCoHvU`), and *Data Informed Decisions with the Champions of League of Legends* (`Source: https://www.youtube.com/watch?v=iqk0I8tO5AI`) — ground-plane telegraph decals, cooldown exposure windows, and 4-bracket mastery auditing.
* ***Game Developer Magazine* (June/July 2008) — 3D Camera Discipline:** `Source: https://archive.org/details/GDM_JuneJuly_2008` — restricting camera pitch/rotation freedom prevents 3D disorientation during high-APM tactical input.
* **Stunlock Studios (*Battlerite*) Distributed Server & Arena Postmortem:** `Source: https://www.youtube.com/watch?v=4FKB4eKo7Z0&t=136s` (`[00:02:16]`) — decoupled `WASD` + mouse skillshot architecture.

### 4.2 Three Newly Audited "Rapido" Sister-Game Benchmarks
1. ***Mario Strikers: Battle League / Charged* (High-Octane Enclosed Court Physics):**
   * *Tap vs. Charge-Cancel Knockback:* Fast taps poke; holding `~0.45 s` charges an armored/high-impulse knockback lunge or shot (cancelable mid-charge via dodge/feint to bait reactions).
   * *Electric Fence Perimeter (= Pro-Bending 3-Rope Angled Side Walls):* Lateral knockbacks into the perimeter wall shock/stagger opponents rather than going out-of-bounds, keeping play nonstop inside the court while punishing wall-hugging.
   * *Perfect Dodge (`R`) + Anti-Spam Exhaustion:* Last-moment dodge (`~180 ms`) grants brief i-frames + speed/charge counter-surge; consecutive whiffed dodges trigger temporary exhaustion lockout.
   * *Charge-Pass Combo Momentum:* Rapid 2-touch team pass/combo chains escalate shot speed and knockback tier (Red -> Orange -> White-Hot), making team set-plays strictly stronger than solo hero-ball.
2. ***Battlerite* (`WASD` + 100% Ground-Plane Skillshots + Directional Counters):**
   * Decoupling `WASD` movement from Mouse/Reticle aiming eliminates MOBA click-pathing turn delay.
   * **Active Counters & Directional Shields (`0.35–0.60 s` windows):** Triggering an enemy Counter punishes blind spam with an instant riposte/redirect, while baiting/feinting a Counter leaves the defender exposed during recovery.
   * *Why Battlerite Rounds Took ~90–120s (and How to Hit 10–20s):* *Battlerite* used `210–250 HP` pools + healer sustain + no instant ring-out edge. Removing healers and replacing HP bars with **`0–100%` Balance + shallow 3-zone ring-out cliffs** compresses *Battlerite*'s micro-loop into **10–20s rounds**.
3. ***Smite* (3rd-Person Ground-Plane MOBA) vs. *League of Legends* (Isometric) Camera Postmortem:**
   * *Unified 2D Ground-Plane Simulation:* Both *Smite* and *League/Battlerite* resolve attacks on an identical **2D `(X, Z)` ground plane** (lines, cones, curved arcs, circles), meaning the authoritative server simulation is camera-agnostic.
   * *Smite's 3P Traps in a Ring-Out Arena:* Low shoulder pitch creates **(a) Rear Cliff Blindspots** (players backpedaling toward Pro-Bending's open `Zone 3` water drop cannot see the cliff, zone grate, or floor Disc Ports behind them), **(b) Ground-Targeter Depth Foreshortening** at `12–20 m`, and **(c) Body/VFX Occlusion** against wide angled rope-banks.
   * *League's Isometric Trap:* Fixed diagonal isometric views create **Red-vs-Blue HUD/screen-runway asymmetry**.
   * *Optimal Camera Synthesis:* **Client-Mirrored High-Angle Up-Court Cam (`38°–45°` pitch)** (every team renders at bottom pushing UP across the center green light—zero Red/Blue asymmetry, full visibility of rear `Zone 3` cliff + side ropes + enemy front, `WASD + Cursor` aim) OR **Broadcast Sideline Ortho Cam (*Mario Strikers*)**, with an optional **Elevated *Smite* Action-3P (`24°–28°` boom + under-foot rear-cliff danger ring)** testable via live camera toggle in greybox Crucible 1A.

---

## 5. Low-Angle Standoff Camera, Post-CCU Read-RPS, Tai Chi Center Stance & Anti-Camp Clock

### 5.1 Primary Vault & GDC Citations
* ***For Honor* (Ubisoft) — *Forging Honor* & Live Evolution:** `https://www.youtube.com/watch?v=SN8RjXYjJe4&t=326s` (`[00:05:26]`), `https://www.youtube.com/watch?v=EOJ1Y3xRpwc` (*From a Great Launch to a Challenging Live Period*). Aug 2020 Core Combat Update (CCU) shifted duels from reaction-parry turtling to read-based RPS (Light stuffs Guard-Break; Heavy + Feint baits Parry; Guard-Break shatters Parry/Dodge; whiffed Parry leaves `EXPOSED` frame disadvantage).
* ***Ghost of Tsushima* — *Honoring the Blade*:** `https://www.youtube.com/watch?v=dKS2kaI3aXE&t=491s` (`[00:08:11–00:08:23]`) & Valve's ***Deadlock*** (`deadlock.md`): telegraphed Heavy/Guard-Break windups vs. timed Parry windows.
* ***God of War (2018)* / *Hellblade* / *Gears of War* Low Over-the-Shoulder Camera:** `https://www.youtube.com/watch?v=lbyGzzcKg9U&t=3088s` (`[00:51:28]`). Right-shoulder low framing (`~4.3` studs height, `~6.5` studs back) maximizes avatar cosmetic presence and standoff tension, while chest-plane aim raycasting + under-foot Cliff Danger Rings prevent low-angle depth foreshortening and rear/side edge blindspots.

### 5.2 Tai Chi *Tiaoxi / Qi Chen Dantian* ("Breath Chi" Center Stance) & Anti-Camp Rules
1. **`Breath Chi` (4 Pips) & Instant `Q` Parry:** Standing still (`0.65 s`) enters **Center Stance** (*Qi Chen Dantian* — "Sinking the Chi" to root footing), refilling `Breath Chi` (`8/s`) and restoring `+18` Endurance/s once Chi is full. `Q` Parry costs `0` Chi upfront so rooted fighters can always parry out of stance, while whiffing a baited `Q` costs `-1` Breath Chi + `0.50 s EXPOSED` (`1.25x` damage taken).
2. **2-Zone Launch Team-Combo Gate:** Solo hits cap at **1-Zone Knockback**; **2-Zone Critical Launches** require a 2-player prime + detonation combo on a Staggered (`<= 35` Endurance) target (with a live debug switch for testing).
3. **Anti-Camp `1:00 / 2:00` Round Clock + Capped Stall Drain:**
   - At `0:00`, **Territory Advantage** wins the round; tied territory triggers a **`15 s` Center-Circle Sudden Death** (`8.0`-stud glowing ring — first knocked out loses).
   - After `8.0 s` without attacking/feinting/parrying outside Center Stance, **Passive Stall** drains `6` Endurance/s down to a **`25` Endurance floor** (never auto-KOs; clears on landing a hit, parry, or holding Center Stance).
