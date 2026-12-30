# Arcade Bot Sports, Real-Time Action Deckbuilders & Component Attrition Dossier

> **Pipeline Stage:** Stage 2 (`Helium`) — Romaro Multi-Model Pipeline  
> **Scope:** Lossless cross-game reference dossier covering arcade combat sports, real-time action deckbuilders, *Balatro*-style hardware/modifier racks, mech component damage & repair economies, physics/feel engineering, and primary GDC/SIGGRAPH/Vault postmortem citations.

---

## 1. Primary GDC / Vault Talks & Technical References (Verbatim Citations)

### 1.1 *Classic Game Postmortem: NBA Jam* — Mark J. Turmell, Sal DiVita, Tim Kitzrow
- **Source:** https://www.youtube.com/watch?v=Dp3Os2kk6V4
- `[00:25:59]`–`[00:27:45]` — **Momentum-preserving pass catching + wall glance:** Catch transitions preserve incoming carrier/ball momentum instead of dead-stopping movement; edge collisions glance off walls/boundaries smoothly rather than sticking.
- `[00:28:07]`–`[00:29:33]` — **Fixed-tick `Leap At` homing missile solver:** Drives dunk leaps and *NFL Blitz* tackles via deterministic fixed-tick target tracking rather than loose manual physics collisions.
- `[00:31:05]`–`[00:32:16]` — **3-streak *On Fire* rule-bending state:** Scoring 3 consecutive uncontested baskets triggers a temporary rule-bending power state (visual/audio spectacle + stat overrides).
- `[00:33:01]`–`[00:38:08]` — **CMOS telemetry & rubber-banding table:** Arcade coin-op CMOS logs revealed a ±10 pt Period 1 quit cliff; resolved with a ~40-check rubber-banding table to keep matches competitive through the final quarter, plus a tournament disable code for competitive fairness.
- `[00:41:55]`–`[00:42:28]` — **"Bozo boxes" & AI restraint:** Explicit design guardrails preventing AI from playing optimally or exploiting frustrating edge cases against human players.

### 1.2 *It IS Rocket Science! The Physics of Rocket League Detailed* — Jared Cohn (GDC 2018)
- **Source:** https://www.youtube.com/watch?v=ueEmiDM94IE
- `[00:05:21]`–`[00:08:42]` — **120 Hz fixed Bullet tick:** Simulation runs on a deterministic 120 Hz fixed physics timestep in Bullet.
- `[00:11:29]`–`[00:18:00]` — **Arcade vehicle physics overrides:**
  - Fake transmission (tuned arcade torque/acceleration curve rather than realistic shifting gears).
  - Ignore-mass forces (consistent impulse response regardless of car mass differences).
  - Center-of-mass lateral friction curve: `sideSpeed / (sideSpeed + forwardSpeed)` scaling from `1.0` -> `0.2`, preventing roll/tip-over during sharp high-speed turns.
- `[00:19:44]`–`[00:20:21]` — **Standardized hitbox presets decoupled from meshes:** Visual chassis meshes do not drive collision geometry directly; cars map to standardized hitbox archetypes.
- `[00:21:09]`–`[00:22:30]` — **Roll-only auto-righting:** Recovery torque operates only on roll to keep landings predictable and controllable.
- `[00:25:02]`–`[00:52:11]` — **Netcode architecture:** Full-scene client prediction, ~150 ms input decay buffer, and upstream time-dilation recommendation.
- **Related *Rocket League* References:**
  - **Noclip Part 2:** https://www.youtube.com/watch?v=Bb_NBiJ0ilk&t=337s — `[00:05:37]` physics/feel tuning context; `[00:02:55]` 45° arena corners preventing dead ball traps.
  - **Dave Hagewood:** https://www.youtube.com/watch?v=zjA9IGJvB_E — `[00:41:31]` zero ball-magnetism (pure deterministic hit/physics agency).
  - **Mike Ault (Audio):** https://www.youtube.com/watch?v=YW_LH4JGt4g — `[00:04:49]` audio design; `[00:10:50]` pre-blast suck-in audio telegraph before goal explosion impact.

### 1.3 *Slay the Spire: Metrics Driven Design and Balance* — Anthony Giovannetti & Casey Yano
- **Anthony Giovannetti Source:** https://www.youtube.com/watch?v=7rqfbvnO_H0 (`Cite:` `&t=638s` `[00:10:38]`)
  - `[00:03:05]` — **Build-around vs. glue staples:** Cards split cleanly into archetype-defining build-arounds and universally draftable glue staples.
  - `[00:09:05]` — **Survivorship bias (*Madness*):** Raw win-rate metrics mislead when situational cards are only picked by decks already winning or already enabled (e.g., *Madness*).
  - `[00:15:58]` — **20 Ascension brackets:** Granular difficulty stratification allowing telemetry segmentation across skill/difficulty tiers.
  - `[00:23:28]` — **Killing slow sustain grind loops:** Eliminating degenerate stalling strategies that maximize survival through tedious, non-interactive repetition.
  - `[00:25:07]`–`[00:28:50]` — **Full-hand discard + explicit Enemy Intent telegraphs:** End-of-turn full-hand discard forces forward turn planning; explicit Enemy Intent icons convert guesswork into tactical puzzle-solving.
- **Casey Yano Source:** https://www.youtube.com/watch?v=bce2ZORd-EU&t=595s (`[00:09:55]`), `&t=2179s` (`[00:36:19]`)
  - Offered-vs-picked selection matrix for evaluating card balance beyond raw win rate.
  - Starter cards and curses function explicitly as **5-draw taxes** (diluting draw equity and rewarding deck thinning / removal).

### 1.4 *Building Games That Can Be Understood at a Glance* — Zach Gage
- **Source:** https://www.youtube.com/watch?v=YISKcRDcDJg
- `[00:04:49]`–`[00:12:03]` — **"Three Reads" hierarchy:**
  - Read 1 & Read 2 must carry active combat buffs, debuffs, and critical state changes directly on the playfield/actors.
  - Do **not** bury active combat modifiers inside tiny Read 3 UI icons.

### 1.5 *How I Coded the Perks in my Roguelike* & *How I Made Word Play* — Mark Brown
- **Perks Source:** https://www.youtube.com/watch?v=n1cd1FhVAWY&t=58s (`[00:00:58]`)
  - `[00:04:27]`–`[00:11:17]` — Abstract `ModifierClass` lifecycle hooks evaluated deterministically in **player-slot order**.
- **Balatro Jokers / Boss Blinds Source:** https://www.youtube.com/watch?v=uuXrwA9nzM8&t=66s (`[00:01:06]`)
  - *Balatro* Jokers as ordered modifier slots paired with Boss Blind special round constraints.
- **Word Play / Bounded Math Source:** https://www.youtube.com/watch?v=MHKRWmfcMBw&t=580s (`[00:09:40]`)
  - Bounded tabletop math keeping scaling readable and human-parseable.

### 1.6 *GDC Plays MechWarrior 5: Mercenaries* & *MechWarrior 4 GDD* — Russ Bullock
- **MW5 Source:** https://www.youtube.com/watch?v=O7H0we_XDes&t=1683s (`[00:28:03]`)
  - `[00:16:41]`–`[00:20:38]` — **20–30 component visual damage states:** Diegetic damage ladder progressing `scuffed armor -> internal skeleton swap -> sparking stump`.
  - `[00:28:33]`–`[00:30:01]` — **Warzone vs. hub repair cost/time economy:** Field/warzone repairs carry cost/time premiums compared to hub maintenance, driving attrition risk-reward.
- **MW4 Design Document Source:** https://archive.org/details/mw-4-design-document-1-27
  - `[Page 9]`, `[Page 15]`, `[Page 21]` — Rear torso weakpoint, 80 KPH leg-loss skid/topple physics, smoking stumps, and weapon hardpoint loss.

### 1.7 *Animation Bootcamp: Overwatch* — Matt Boehm
- **Source:** https://www.youtube.com/watch?v=7t0hLZd_8Z4
- `[00:17:04]` — Decoupled viewmodel FOV (prevents camera-distortion artifacts on held weapons/props).
- `[00:20:09]` — Spring aim lag weight (conveys mass and responsiveness during rapid snaps).
- `[00:26:51]` — 1st-frame stretch & off-reticle reload (snappy anticipation frames + keeping the center crosshair unobstructed during reloads).

### 1.8 *Game AI Pro 1, Chapter 42* — Nic Melder
- **Source:** http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter42_A_Rubber-Banding_System_for_Gameplay_and_Race_Management.pdf
- `[Page 4–5]` — **AI decision quality scaling before raw speed multipliers:** Prefer modulating AI mistake frequency, reaction windows, and tactical selection quality before applying overt stat/speed cheating.

---

## 2. Arcade Combat Sports & Attrition Reference Table

| Game | Format & Rules | Core Mechanics / Numbers / States | Attrition / Comeback / Economy | Documented Failure Modes & Fixes |
| :--- | :--- | :--- | :--- | :--- |
| **Cyberball 2072** | 7v7; no downs/punts | Overheating 350-lb ball: `Play 1 Cool -> Play 2–3 Warm -> Play 4 Hot -> Play 5 Critical`. At Critical, ball **explodes carrier + forces turnover** unless defused by crossing the 50-yd line, scoring a TD, or turnover. | Robot health states: `Healthy -> Smoking -> Flaming -> Explodes on next hard hit` (forces fumble). Chassis tiers: Plastic `~$45k` vs Titanium `~$130k`; bank cap `$999,999`. **Repairing a smoking bot << replacing an exploded bot.** | High-risk attrition loop rewards managing/benching smoking bots before catastrophic detonation costs a full chassis replacement + fumble. |
| **NFL Blitz (1997–2000)** | 7v7; 4 downs for 30 yds; 2-min quarters; zero penalties / late hits allowed | 3-streak **On Fire**: infinite turbo + max stats. Includes notorious **"On Fire pass interception trap"** (risky deep passes while On Fire remain turnover-prone). | Late hits inflict free post-whistle punishment; aggressive comeback pressure tied to arcade clock and turnovers. | **1.** Off-screen *Da Bomb* + pre-throw receiver murder at LoS (no Pass Interference).<br>**2.** Punt is strictly dominated at `4th & 40` (go-for-it or turnover dominates).<br>**3.** Sideline QB scramble breaks AI pursuit angles. |
| **Mutant Football League** | 7v7; 16–17 man roster (`5 QBs`, `4` on Killadelphia) | **Permanent death** -> Forfeit (**"Massacre"**) if team drops below Offense Min (`1 QB + 1 OL + 1 Receiver`) or Defense Min (`1 Blitzer + 1 DL`). **6 Dirty Tricks/half** (`2 Off + 2 Def + 2 Global`, no carry-over). | **Bribe Ref** (`1/half`) countered by **Ref Attack** (unlimited, `15-yd` Refslaughter penalty). Halftime **Resurrection** acts as a circuit-breaker. | **QB-assassination forfeit meta:** Targeting all enemy QBs forces an immediate Massacre forfeit win regardless of score. |
| **NBA Street Vol. 2** | Streetball to `21 pts` | **Gamebreaker 1 (GB1):** `+1/-1` dunk (`2-pt` swing), `+2/-1` long (`3-pt` swing), **blockable**. Pocketed -> **Gamebreaker 2 (GB2):** `+2/-3` dunk (`5-pt` swing), `+2/-4` long (`6-pt` swing), **unblockable**. | **Cancel** (`D-Pad Down`): burns own active meter to erase enemy's pocketed GB. | **Risk-free hoarding:** Players hoard pocketed GB1->GB2 for unblockable `6-pt` late-game nukes. |
| **Backyard Baseball** | 9v9 | `24` visible points map to `37` hidden `1–100` stats. **Pablo Sanchez:** Bat Power `100`, React `100`, Aggro `86`, Speed `81`, Stamina `54`, plus **short hitbox**. | Stamina drain: `2–3` Fire Balls, `3–7` dive, `4–11` throw; exhausted penalty `-5` speed tiers. | ***110% Juice* pitcher-swap exploit:** Manipulating pitcher fatigue/swaps to reset/abuse juice bonus. |
| **Mario Strikers Charged / Battle League** | Arcade combat soccer | **Mega Strikes:** `3–6` balls (White Ball pass-charge). **Hyper Strikes:** `2 pts` via Strike Orb. | High-variance multi-point comeback hooks anchored to charge/orb control. | **1.** Boo / Dry Bones goalie-phase deke bypasses.<br>**2.** NK-Bug.<br>**3.** *Battle League* launch **"Death Lob"** exploit (**fixed in Patch v1.1.1**). |
| **Omega Strikers** | 3v3 (`2 Forwards`, `1 Goalie`); first to `5`, win by `2`; between-set **Awakenings** | **Stagger:** `0 -> 1,300–1,600+` (regens after `2.5s`). **Energy:** `200` max (`100` Evade i-frame, `200` Core Flip). **KO respawn:** `8s -> 7s` (`11s` in OT). | Between-set Awakenings draft adapts builds to match state. | **Brawler KO meta:** Early KO dominance fixed via `+100` base stagger, unstaggered knockback (KB) resistance, and universal **Evade** (`100` Energy). |
| **Pyre** | 3v3 ritual sports | `100` base Pyre HP (`~30` heavy slam vs fast low-damage dunk). **Aura Cast** banishment removes defenders temporarily. | Campaign **Liberation** permanently retires top star players after ascending, enforcing roster turnover and underdog tension. | High-speed carriers trade lower per-goal damage for volume pressure vs heavy bruisers trading tempo for `~30`-dmg slams. |

---

## 3. Real-Time Action Deckbuilders Reference Table

| Game | Deck / Resource / Draw Rules | Timing & Resolution Loop | Anti-Degeneracy / Counter-Valves | Documented Failure Modes & Exploits |
| :--- | :--- | :--- | :--- | :--- |
| **Kingdom Hearts: Chain of Memories** | `275` base CP (`+25/lvl`, `99-card` cap). Values `0–9`; **Sleights** sum `0–27` (consumes 1st card until Elixir). Reload counter escalates `1 -> 2 -> 3`. | Real-time **Card Break:** `0-Card` breaks **any** active card/Sleight reactively, but **loses to `1–9` proactively**. | Sleight first-card burn creates diminishing deck loops unless paid for with limited Elixirs. | **1.** *Lethal Frame* (`3.5x` ×4 + `5.0x`) & *Sonic Blade* stunlock loops.<br>**2.** Back-of-deck `0`-card shortcut spam for instant reactive breaks.<br>**3.** ***Jafar* enemy card** (`20` unbreakable actions) + Elixir infinite loop. |
| **Mega Man Battle Network (MMBN)** | `30`-chip folder; `5`-chip draw per window. Letter Codes `A–Z` + `*` wildcard; **Program Advances** (combo fusions). MMBN3+ caps: `5 Mega / 1 Giga`. MMBN6 MB copy caps: `0–19MB: 5`, `20–29MB: 4`, `30–39MB: 3`, `40–49MB: 2`, `50+: 1`. | **Custom Gauge** `~8–10s` (`~4–5s` FastGauge) pauses action between cycles to open Chip Select screen. | **DarkChip** permanent `-1 Max HP` tax; strict Mega/Giga and MB copy caps constrain deck density. | Code-soup reduction via `*` wildcards and FastGauge turbo-cycling enables near-continuous Program Advance chains if caps are loose. |
| **One Step From Eden (OSFE)** | Real-time Mana regeneration (no turn pause). | Shuffle penalty: `2.5s + 0.15s/shuffle` up to `3.0s` cap, **plus `-40%` Shield penalty** during shuffle. Anti-thin-deck scaling: `+0.1 Mana Regen` per `5` spells, up to **`+0.3`** at `15` spells. | Escalating shuffle duration + Shield bleed punish spam-cycling; deck-size Mana Regen bonus rewards fat decks over pure thin loops. | **Low-Max-Mana Jam auto-eject exploit:** Running ultra-low Max Mana forces/abuses Jam ejection mechanics to bypass expected cast costs. |
| **Friends vs Friends** | `25+` card point-capped deck; `Bo5` rounds; `6`-card hand; **`0` mana**. | **No reshuffle** — cards drawn/used are permanently depleted for the rest of the match. Rule-mutating FPS cards (*Big Head*, *No Jump*, *Vampire Bullets*). | Hard match-long depletion prevents looping broken staples across rounds; players must budget power cards across `Bo5` rounds. | Front-loading high-impact rule mutators trades immediate round win probability against late-series hand starvation. |

---

## 4. *Balatro* Hardware Rack / Ordered Modifier Equation & Counter-Valves

### 4.1 Deterministic Left-to-Right Scoring Equation
```text
Score = (BaseChips + SumChips) * [ (BaseMult + SumAddMult) * Prod(xMult) ]
```
- **Evaluation order:** Strictly **left-to-right** across slots (matching Mark Brown's deterministic `ModifierClass` player-slot evaluation pattern).
- **Loadout limits:** `5` Joker slots + `2` Consumable slots, `8`-card hand, `4` hands / `3` discards per round.
- **Ante 1–8 scaling:** Base blind target scales `300 -> 100,000`; Final Boss *Violet Vessel* reaches **`300,000`**.

### 4.2 Known Exponential Breakage Combos
- **Baron + Mime** (multiplicative held-in-hand King retriggers).
- **PhotoChad** (*Photograph* + *Hanging Chad* multiplicative face-card retriggers).
- **Perkeo + Cryptid** (negative consumable duplication scaling to **`naneinf`** at floating-point overflow **`1.80e308`**).

### 4.3 Targeted Counter-Valves & Stake Modifiers
- **Targeted Boss Blinds (build-specific disruption):**
  - *The Plant* (debuffs face cards)
  - *The Flint* (halves base Chips & Mult)
  - *The Eye* (forbids repeat hand types)
  - *The Mouth* (locks to one hand type)
  - *The Ox* (sets money to `$0` on most-played hand)
  - *The Needle* (`1` hand only)
  - *Verdant Leaf* (debuffs all cards until a Joker is sold)
- **Orange / Gold Stake Joker Modifiers:**
  - **Perishable:** Debuffed after `5` rounds.
  - **Rental:** Costs `$3`/round upkeep.
  - **Eternal:** Cannot be sold or destroyed (locks slot permanently).

---

## 5. Mech Component Damage, Stagger & Repair Economy Matrix

*Cross-referenced from Front Mission, BattleTech, Armored Core VI (AC6), and MechWarrior 3–5.*

| Subsystem / Mechanic | Functional Penalty / State | Visual / Diegetic Read | Cross-Game Benchmarks & Counter-Valves |
| :--- | :--- | :--- | :--- |
| **Legs / Mobility** | `50%` speed cap + **dash disabled** (1 leg lost) vs. **2-leg KO** (full immobilization / topple). | MW4: `80 KPH` leg-loss skid/topple; smoking leg stump. | MW5 `[00:16:41]`–`[00:20:38]`: `20–30` component states (`scuffed armor -> internal skeleton swap -> sparking stump`). |
| **Arms / Manipulators** | Weapon, pass, catch, or stiff-arm mount **disabled**. | Sparking/severed arm hardpoint; dropped weapon feedback. | Losing primary arm forces fallback to secondary/off-hand mounts or torso tools rather than instant defeat. |
| **Head / Sensors** | `+spread`, reticle jitter, or **card-preview scramble** (**avoid instant sports death**). | Glitching optics / cracked visor overlay / degraded HUD preview. | Preserves playable tension in sports/deckbuilder hybrids without sudden un-fun one-shot eliminations. |
| **Torso / Core** | **Chassis KO** -> explosion / fumble -> bench or pit rebuild. | Escalating core glow / smoke / flame culminating in detonation. | Mirrors *Cyberball 2072* `Flaming -> Explodes on next hard hit` and MW4 rear-torso weakpoint punishment. |
| **ACS Stagger (*Armored Core VI*)** | **`1.5–2s+` overload** stun window; **Direct Hit** bonus multiplier **`130–205%`**. | High-visibility stagger bar + alarm / overload flash. | **Meta exploits & nerfs:** *Zimmerman* / *Viento* stagger-burst nerfs. **Circuit-breaker:** *Pulse Armor* / *Terminal Armor* (`1`-AP fatal-hit save). |
| **Repair Bays (*MW3 / MW5*)** | Fast armor & ammo top-off **only**. | Active bay field beam/audio feedback. | **Hard constraint:** Cannot rebuild blown internal structure or severed limbs without limited rebuild resources. Warzone vs. hub repair cost/time economy penalizes taking avoidable internal damage (`MW5` `[00:28:33]`–`[00:30:01]`). |


---

## 6. *SSX Tricky* (2001) — Adrenaline, `T-R-I-C-K-Y` Letter Ladder & Adaptive Audio Architecture

* **Dual-Purpose Adrenaline Meter:**
  * Serves simultaneously as the **Speed Boost reservoir** (boosting drains the meter) and **Trick Progression gauge** (chaining grabs, flips, and spins fills it).
  * Filling the meter to **100%** turns the indicator red and spins it, unlocking **Uber Tricks**.
* **6-Letter `T-R-I-C-K-Y` Ladder & Permanent Super State:**
  * Landing an **Uber Trick** lights up **1 letter** of `T-R-I-C-K-Y` (landing multiple Ubers on one massive air can light multiple letters).
  * Lighting all **6 letters** triggers **Super Tricky** for the remainder of the heat: **unlimited speed boost duration** + unrestricted **Signature Character Ubers**, which cannot be lost even after crashing.
* **Built-In Risk & Anti-Spam Valves:**
  * **Animation Commitment Risk:** Physics-defying detached-board Uber animations require significantly longer airtime than normal grabs; attempting an Uber on a short jump guarantees a full wipeout crash on landing.
  * **Duplicate Trick Penalty:** Repeating the same trick consecutively cuts score and Adrenaline meter gain, forcing players to cycle button combinations and trick variety.
  * **Rival Knockdown Spike:** Physically knocking down an opponent dumps a large instant charge into your Adrenaline meter, rewarding aggressive contact alongside technical stunts.
* **Adaptive Soundtrack Layering:**
  * Per *Game Developer Magazine* March 2005 (`Cite:` https://archive.org/details/GDM_March_2005), *SSX Tricky* dynamically remixes and layers licensed pop/breakbeat audio stems in real time in response to trick chains and Adrenaline/Tricky state.
* **PvP Exploit Warning ("Front-Loading Infinite Boost"):**
  * Competitive *SSX Tricky* racers optimize by lighting all 6 letters on the very first major jumps of a track to lock in permanent, un-loseable max speed for the entire race.
  * **Team-Sports Adaptation Rule:** In PvP sports, never grant permanent match-long infinite boost. Bound the `SUPER` state to **1 Active Drive / Possession Window (`≤ 3` snaps)** and pair every Signature Uber with a **dual-channel telegraph** and **active defender shutdown ("Buzzkill") counterplay** (Romaro Law 5).
