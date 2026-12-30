# Research Dossier: John Romero & Landmark Single-Player Combat/Level Design Canon (Romaro Skill Foundation)

> **Purpose:** Authoritative design dossier synthesizing foundational single-player level architecture, enemy differentiation, micro-combat pacing, AI fairness systems, and silent environmental onboarding from John Romero (*DOOM*, *DOOM II*, *Quake*), modern id Software (*DOOM 2016*, *DOOM Eternal*), Bungie (*Halo*), FromSoftware (*Sekiro*, *Armored Core VI*), Capcom (*Devil May Cry* / *Bayonetta*), Valve (*Half-Life 2*), and Nintendo (*Kishōtenketsu*)—highlighting how these micro-combat rules directly underpin great multiplayer systems.

---

## 1. John Romero: Classic Level Architecture & Spatial Psychology (*DOOM* 1993, *DOOM II*, *Quake*)

### 1.1 Romero's 8 Explicit DOOM Level Design Rules
Detailed in Romero's post-release documentation, Double Fine *Devs Play* commentary on *DOOM* E1M1 (*Hangar*), and GDC classic postmortems (with Tom Hall for *DOOM* at GDC 2011 and *Quake: The End of the Original Id* at GDC 2021):

1. **Change floor height whenever changing floor textures:** Eliminates flat visual/spatial monotony; physical material shifts (metal, stone, slime) correspond to elevation shifts, giving players tactile navigation cues and height-based tactical reads.
2. **Use border textures between different wall segments and doorways:** Frames architectural transitions cleanly, prevents texture bleeding, and makes interactive portals (doors, thresholds, alcoves) pop visually under high movement speeds.
3. **Strict texture alignment:** Respects grid geometry and preserves the 3D spatial illusion; sloppy alignment breaks spatial readability.
4. **Contrast between light/dark areas and cramped/open areas:** Spatial and lighting contrast acts as the pacing heartbeat of a level—forcing players from tight, low-ceilinged dark corridors into bright, towering arenas resets adrenaline and heightens tension.
5. **If the player can see outside, they can somehow get there:** Exterior courtyards, windows, and vistas are never mere skybox decoration; layout loops reward curiosity by letting players reach what they spotted from afar.
6. **Include multiple secret areas per level:** Rewards spatial curiosity, wall/switch observation, and risk-reward exploration with weapon/resource power spikes.
7. **Design flow so players revisit areas to understand 3D space:** Avoid strict linear A-to-B corridors; interconnectivity and loops bring players back across previously cleared spaces (often from a new angle or elevation), cementing their mental map.
8. **Create easily recognizable landmarks:** Distinct structural centerpieces, statues, or lighting/color signatures keep players oriented at high speed without needing intrusive HUD waypoints.

### 1.2 Signature Layout & Flow Techniques
- **The "Horseshoe" Layout (*DOOM* E1M1: *Hangar*):** Upon entering a space, the player immediately sees a goal, exit, or key across the room (e.g., through a window or across a chasm), but must traverse a curved/perimeter detour to reach it.
  - *Psychological effect:* Forces a 360-degree visual sweep of the arena rather than forward tunnel vision, reveals flanking threats early, and creates an immediate sense of earned spatial progression ("I saw it, routed around, and arrived").
- **Controlled Sightline Previews:** Using windows, sector steps, and height differences within 2.5D (*DOOM*) and true 3D (*Quake* E1M1 *The Slipgate Complex*, originally mapped on paper as `jrbase1`) lets players preview upcoming threats, destination geometry, or previously visited rooms—building anticipation and making compact maps feel vast and interconnected.
- **High Player Momentum & Verticality Onboarding:** In *Quake* E1M1, Romero deliberately paced ambient lighting cues, vertical drops, and secret-hunting to onboard players into true 3D movement, 60fps pacing, and mouse-look before escalating into gothic-horror combat density.
- **Reactive Architecture & Secret/Risk-Reward Routing:** Monster closets, collapsing/shifting sector triggers, lockdown arenas, jump pads/launchers, and traversal hooks dynamically alter space as players advance. In modern *DOOM* evolutions, classic secret-wall hunting translates into high-velocity 3D parkour routing (dashes, double-jumps, meat-hooks) to claim scarce upgrade/resource caches mid-flow.

### 1.3 *DOOM II*: Orthogonal Unit Differentiation (OUD)
Formalized in **Harvey Smith's GDC 2003** talk on *Orthogonal Unit Differentiation* (citing *DOOM*/*DOOM II* as the textbook exemplar), **OUD** dictates that units must occupy **independent functional/behavioral axes** rather than "parallel differentiation" (merely scaling HP or DPS). Every enemy in *DOOM II* imposes a distinct **spatial or target-priority verb**:

| Archetype | Orthogonal Functional Axis | Forced Player Verb / Tactical Check |
| :--- | :--- | :--- |
| **Imp / Baron of Hell** | Linear/ballistic projectile pressure | Continuous strafe-dodging; punishes stationary play in open lanes. |
| **Zombieman / Shotgun Guy / Chaingunner** | Instant **hitscan** line-of-sight tax | Cannot be reaction-dodged mid-flight; enforces cover usage, corner peeking, and LoS breaks. |
| **Pinky (Demon)** | High-speed melee space invader | Closes distance aggressively, shrinks safe maneuvering room, and forces backpedaling or vertical/chokepoint escapes. |
| **Mancubus** | Alternating wide-angle area denial | Dual fireball spreads blanket corridors and wide arcs, locking down lanes and demanding wide lateral dodging or hard cover. |
| **Revenant** | Homing vs. dumb missile tracker + melee check | Homing rockets curve around simple side-steps, forcing players to break tracking behind pillars/corners (or intercept rockets) while respecting its fast close-range punch. |
| **Pain Elemental** | Exponential spawner threat | Continuously spawns Lost Souls, turning a static room clear into an urgent target-priority crisis before the arena saturates. |
| **Arch-Vile** | **Line-of-sight timer burst + corpse resurrection** | Breaks the standard kill-loop: resurrects fallen demons and locks onto the player with an inescapable LoS fire-blast that launches them airborne. Forces instant cover-breaking, stun-locking, or all-in priority focus over every other enemy on the board. |

*Multiplayer Bridge:* Hero shooters, extraction/arena PvP, and class-based tactical games succeed when roles are *orthogonal* (area denial vs. LoS sniper tax vs. flank disruptor vs. support/rez priority) rather than stat-scaled mirrors.

---

## 2. Hugo Martin & Marty Stratton (id Software GDC — *DOOM 2016* & *DOOM Eternal*)

### 2.1 "Push-Forward Combat" & "The Doom Dance"
- **Push-Forward Combat:** Engineered to cure player "hoarder syndrome" and eliminate passive cover-camping/health-regen peeking. Survival resources are coupled directly to **offensive verbs**:
  - **Glory Kill -> Health** (requires closing distance into danger on staggered foes)
  - **Chainsaw -> Ammo** (turns low-ammo panic into an aggressive execution loop)
  - **Flame Belch (*DOOM Eternal*) -> Armor** (rewards crowding and setting groups ablaze before burst clearing)
- **The "Doom Dance":** Combat arenas are paced and budgeted like high-speed chess rather than chaotic brawls. Players must constantly move, swap weapons on the fly, manage cooldowns, and read enemy silhouettes as a continuous rhythmic loop.

### 2.2 Weak-Point Destruction ("Destructible Demons")
Unlike *DOOM 2016* (where generic high-DPS weapons could brute-force targets), *DOOM Eternal* uses precision weak-point stripping to dynamically downgrade enemy capabilities and reward surgical weapon choice (Precision Bolt, Sticky Bombs):
- **Arachnotron:** Destroying its top-mounted plasma turret strips its ranged suppression, neutralizing its primary lane control.
- **Mancubus:** Destroying both arm cannons disables heavy fireball volleys and flamethrowers, reducing it to weak close-range attacks.
- **Revenant:** Destroying both shoulder-mounted launchers strips both its homing rocket pressure and jetpack mobility, grounding it.

### 2.3 AI Attack Tokens, Aggro Slotting & Off-Screen Fairness
To make 20–30+ demon swarms feel relentless without causing unfair off-screen insta-deaths:
- **AI Attack Token Pool:** Enemies cannot all execute primary attacks simultaneously. A shared encounter budget of **attack tokens** governs aggression—demons must request and hold a token to fire/lunge, then return it on completion. Token-starved enemies circle, reposition, flank, or taunt. Difficulty tiers scale the token pool size and token cooldowns.
- **Off-Screen Restraint & Camera Throttling:** Enemies outside the player's camera viewport have aggression heavily throttled and are restricted from claiming attack tokens until entering the player's field of view.
- **Velocity-Aware Accuracy Curves:** AI accuracy scales dynamically against player movement velocity—players sprinting, dashing, and executing the "Doom Dance" correctly trigger deliberate miss margins, ensuring hits feel earned/avoidable rather than algorithmic cheap shots.

*Multiplayer Bridge:* Push-forward resource loops (health/shield siphon on kills, ammo drops on takedowns) eliminate stalemate camping in arena shooters; weak-point/limb-break mechanics create counter-play micro-objectives in boss raids and mech/vehicle PvP.

---

## 3. Jaime Griesemer & Chris Butcher (Bungie GDC — *Halo: Combat Evolved* / *Halo 3*)

### 3.1 "30 Seconds of Fun" & The Golden Triangle
- **"30 Seconds of Fun":** Griesemer's core loop doctrine—if you perfect a tight 30-second pocket of combat (engage squad -> strip shields -> throw grenade -> finish with melee/precision shot -> clean up stragglers), you can scale and remix it endlessly across an entire campaign.
- **The Golden Triangle (Golden Tripod):** **Guns + Grenades + Melee** mapped simultaneously to instant inputs with zero inventory cycling. Each leg covers distinct ranges, timings, and counter-roles like rock-paper-scissors. (Griesemer noted *Halo 2* dual-wielding temporarily broke this tripod by sacrificing grenades/melee access, which *Halo 3* corrected.)

### 3.2 Micro-Cadence Tuning (*"Changing the Time Between Shots for the Sniper Rifle from 0.5 to 0.7 Seconds"*)
- Griesemer's landmark GDC case study demonstrates how tiny micro-cadence shifts (adjusting *Halo 3* Sniper Rifle shot interval from `0.5s` to `0.7s`) cascade across weapon rhythm, counter-play windows, reload/peek tempo, and competitive multiplayer meta. Micro-timing defines feel, TTK (time-to-kill) readability, and counter-window fairness.

### 3.3 Regenerating Shield vs. Hard Health (Skirmish Acts & Chip Damage)
- *Halo: CE* paired a **regenerating energy shield** atop a **non-regenerating hard health bar**.
- **Separating Chip Damage from Permanent Lethality:** Minor stray fire or plasma pot-shots chip the shield without permanently taxing the player's long-term survivability. However, overextending or lingering out of cover breaks the shield and bleeds into lethal permanent health damage.
- **Natural Skirmish Pacing:** This creates a self-regulating three-act micro-loop: (1) Aggressive push & shield stripping -> (2) Lethality threshold spike when shields break -> (3) Tactical retreat to cover to reset shields and re-engage.

### 3.4 Squad Morale & Leadership Hierarchies (*"The Illusion of Intelligence"*, GDC 2002)
- Presented by **Chris Butcher and Jaime Griesemer**: Covenant squads use simple personality traits and explicit leadership dependencies.
- **Grunt Panic on Elite Death:** Grunts possess low morale and depend on Elite squad leaders; killing the Elite triggers immediate Grunt panic and fleeing (accompanied by loud audio barks like *"Leader dead, run away!"*). Even when players don't consciously parse the state machine rule, the battlefield reads as organic, reactive intelligence—and strategically rewards decapitation strikes in both PvE and squad-based PvP/extraction modes.

*Multiplayer Bridge:* The Golden Triangle + regenerating shield/health split + micro-cadence (`0.5s` vs `0.7s`) directly forged modern console/PC arena FPS multiplayer standards (peek battles, melee-trade finishers, grenade flush-outs, and shield-break callouts).

---

## 4. Cross-Studio Masterclasses: FromSoftware, Capcom, Valve & Nintendo

### 4.1 FromSoftware (*Sekiro* & *Armored Core VI*): Posture / ACS Stagger & Build Tradeoffs
- **Posture (*Sekiro*) & ACS (Armored Core Strain) Stagger (*Armored Core VI*):**
  - Instead of treating HP as a purely linear attritional bar, sustained offensive pressure and high-impact hits/deflections fill a secondary **Posture / ACS Stability** gauge.
  - Maxing the gauge triggers a **Stagger / Armor Break** state—halting enemy momentum and opening a brief, high-reward burst-damage vulnerability window (Deathblow in *Sekiro*; massive direct-hit melee/shoulder-cannon punish in *AC6*).
  - *Design impact:* Prevents passive hit-and-run attrition; rewards staying in the pocket and trading aggressively.
- **Weight, EN Load & EN Supply Efficiency (*Armored Core VI*):**
  - **EN Load vs. EN Output:** Generator EN Output caps total part consumption (weapons, boosters, FCS, frame); exceeding it causes an **EN Shortfall** (cannot sortie).
  - **EN Supply Efficiency:** Leaving unspent headroom *below* max EN Output directly boosts energy recharge speed—creating a razor-sharp tradeoff between equipping heavy energy weaponry vs. maintaining snappy Quick Boost / hover recovery.
  - **Weight & Attitude Recovery:** Leg load limits govern base/boost speed, while total weight directly affects **Attitude Recovery** (how rapidly an AC recovers from stagger), forcing lightweight speed/recovery builds to trade against heavy firepower/armor.

### 4.2 Capcom (*Devil May Cry 3–5*) & PlatinumGames (*Bayonetta*): Camera-Aware Off-Screen AI Lockouts
- In high-speed character-action crowds, enemies positioned outside the player's **camera frustum** are strictly forbidden from *initiating* active attack animations.
- **Off-Screen Behavior:** Off-screen enemies are limited to passive positioning/closing distance until they enter the camera frame. (Rare exceptions only occur if an attack wind-up began *while visible* before leaving frame, or via heavily telegraphed special enemies/cues.)
- *Why it matters:* Eliminates blindside cheap shots during complex multi-target combos, keeping camera control and spatial awareness fair without shrinking enemy encounter counts.

### 4.3 Valve (*Half-Life 2*) & Nintendo (*Kishōtenketsu*): Silent Environmental Teaching
- **Nintendo's 4-Step *Kishōtenketsu* (*Super Mario Galaxy*, *Super Mario 3D World*):**
  - Adapted from classical four-act East Asian structure without forced initial conflict:
    1. **Ki (Introduction):** Introduce a single mechanic in a safe, low-stakes space where failure is harmless.
    2. **Shō (Development):** Escalate the mechanic through mild challenge or spatial variation.
    3. **Ten (Twist):** Subvert expectations—combine the mechanic with a surprise obstacle, moving geometry, or inversion.
    4. **Ketsu (Climax / Resolution):** Synthesize mastery in a satisfying payoff / wind-down before moving to the next concept.
- **Valve's Silent Teaching (*Half-Life 2* — Ravenholm):**
  - Zero text walls or modal popups. **Lighting** (neon signs, streetlamps, strategically placed fires) draws the eye away from dark dead ends toward viable rooftop/path routes.
  - **Geometry & Framing** (tilted ladders, broken catwalks, saw blades placed directly in front of incoming zombies and Gravity Gun sightlines) teach environmental trap use and vertical traversal silently before testing the player under lethal pressure.

---

## 5. Synthesis Matrix: How Single-Player Micro-Combat Rules Power Great Multiplayer

| Single-Player Canon Principle | Core Micro-Combat Mechanism | Multiplayer System Translation |
| :--- | :--- | :--- |
| **Romero Horseshoe & Sightlines** | Preview objective across chasm/window; loop perimeter to reach it; high/low & light/dark contrast. | Sightline control in PvP arenas: exposing contested power-weapon/objective pads early, rewarding flanking loops, and preventing flat corridor stalemates. |
| **DOOM II OUD** | Non-overlapping unit verbs (hitscan LoS tax, homing vs. linear, spawner/rez priority). | Asymmetric hero/class/loadout kits where every pick forces a distinct counter-verb rather than DPS bloat. |
| **Push-Forward Resource Loops** | Offense generates survival (Glory Kill/Chainsaw/Flame Belch; Posture/ACS stagger). | Anti-camp PvP incentives: shield/HP siphon on eliminations, objective capture refills, stagger/armor-break burst windows. |
| **Halo Golden Triangle & Shield Gate** | Instant Guns/Grenades/Melee + regenerating shield over hard health + `0.5s`/`0.7s` cadence tuning. | Competitive skirmish readability: shield-crack audio/visual callouts, grenade area flush, melee finishers, and tuned peek-duel intervals. |
| **AI Attack Tokens & Camera Lockouts** | Shared aggro token budgets; off-screen AI attack lockouts; velocity-scaled accuracy. | PvPvE / raid / horde co-op fairness: 30+ AI combatants stay intense and readable without blindside RNG wipes. |
| **Kishōtenketsu & Silent Teaching** | Safe intro -> develop -> twist -> climax via geometry and lighting. | Zero-friction multiplayer map & mode onboarding: environmental framing teaches jump-pads, choke traps, and objective mechanics on first playthrough. |
