# Mech Rodeo, Blind-Spot Constriction, Arm-Puppeteering & Multi-Teammate Peel Dossier

> **Dossier Slug:** `mech_rodeo_and_constriction_pins.md`  
> **Games Analyzed:** *Titanfall 1* (2014) · *Titanfall 2* (2016) · *Left 4 Dead 2* (2009) · *Natural Selection 2* (2012) · *Halo 4 & Halo 5* (*Mantis*) · Vehicle Possession / Mind-Control `2×` Swing Theory  
> **Applicable Romaro Laws:** **Law 1** (Unmasked Weaknesses), **Law 3** (Dual-Scale Geometry & Blind Spots), **Law 5** (Contested Vulnerability & Agency), **Law 10** (Orthogonal Verbs), **Law 12** (Co-op Interdependence), **Law 13** (Defensive Escape Overrides)

---

## 1. Comparative Sister-Game Matrix

| Game | Attacker / Mech Pair | Core Mechanic | What Worked | What Broke / Failure Mode |
| :--- | :--- | :--- | :--- | :--- |
| ***Titanfall 1*** (2014) | Pilot vs. Atlas/Stryder/Ogre Titan | **Direct-Fire Rodeo:** Rip dorsal hatch open and dump LMG/primary rounds directly into Titan hull | High-stakes David-vs-Goliath vertical ambush; rewarded **friendly Titan peeling** (punching/shooting rider off) | **Solo infinite-damage spiral:** Titans lacking *Electric Smoke* had to disembark (risking instant Titan loss) or die helplessly to 1 persistent Pilot |
| ***Titanfall 2*** (2016) | Pilot vs. 7 Specialized Titans | **Scripted Battery Rodeo:** Fixed-duration Battery pull (or grenade drop), countered by universal **Electric Smoke** | Eliminated solo infinite chassis shred; created glowing **Battery carry/heal** team logistics | **Erased infantry/friendly-Titan peel gunplay:** Universal *Electric Smoke* gave Titans a solo cleanse button, and predictable backward launch let Titans 180° melee-swat riders cleanly |
| ***Left 4 Dead 2*** (2009) | Hunter / Charger vs. Survivors | **2-Tier Pin Architecture:** Parabolic *Hunter* (`1–25` impact + `10 DPS` pin, shovable in 1 hit) vs. *Charger* (un-shovable line-breaker requiring focus fire) | Clear distinction between **1-hit quick-peel** pins and **multi-ally focus-fire** pins; 100% Co-op-to-Versus parity | Single-target hard pins still require crisp pre-latch counterplay (*dead-stop shove/melee*) or they feel cheap |
| ***Natural Selection 2*** (2012) | Skulk vs. Exosuit + Welder Escort | **Blind-Spot Harassment:** Low-profile wall/ceiling Skulk hugs Exosuit legs/back outside slow torso turn-rate | Forces **Exosuit + Escort interdependence**; Exosuit cannot self-sustain or effortlessly solo-cleanse its own back | Tunnel-visioned Welder escorts get picked first if they fail to swap to Shotgun/Rifle peel |
| ***Halo 4 & Halo 5*** (2012 / 2015) | Spartan vs. *Mantis* Bipedal Mech | **Binary 1-Button Boarding Hijack:** Press board in melee range to lock pilot in scripted grenade-kill animation | Rewarded sneaky close-range geometry flanking against dominant long-range *Halo 4* Mantises | **Zero dynamic counterplay (*Halo 5*):** Once pressed, boarding was a binary death sentence with no teammate peel window, turning the Mantis into an unplayable liability |
| ***L4D2* Jockey & `2×` Swing Theory** | Jockey vs. Survivor / Vehicle Mind-Control | **Movement Hijack + Counter-Steering:** Attacker steers victim toward hazards while victim resists | Victim **counter-steering resistance** + **spinning** preserves agency while teammates shove/peel the rider | Without ledge-clamps and finite duration caps, hijacks cause cheap 1-second cliff instakills and catastrophic **`2×` team power swings** (`-1` ally + `+1` enemy) |

---

## 2. Synthesized Design Law: Multi-Teammate Mech Constriction Pins

When designing a **small agile predator** capable of latching onto and taking down an **armored mech** without giving the mech a cheap solo cleanse button:

1. **Ban Solo "Electric Smoke" Self-Cleanse Buttons:** If a mech can press one key to kill or eject a latched predator on its own, infantry escorts and sibling-mech peel become optional. Keep the mech **structurally dependent on allies** for rear/dorsal unwrap.
2. **Pre-Latch Agency + 2-Stage Escalation (Never Instant Hard-Lock):**
   - **Pre-Latch Counterplay:** Frontal leaps against dedicated shields bounce off; mid-air leaps can be dead-stopped by CQB melee/whips or dodged via timed mech dashes (**Law 13 Defensive Escape Override**).
   - **Stage 1 — Hydraulic Constriction (`0.0s–3.0s`):** Clamps mech speed (`-75%`) and turn rate (`35°/s`), jams secondary fire (`-50%` RoF), and lets the pilot hold/tap **Hydraulic Over-Pressure Thrash** (`+1.2s` delay) to buy teammates reaction time while still firing forward.
   - **Stage 2 — Cockpit Cage Breach (`3.0s+` / `4.2s+`):** Drops the mech to its knees (weapons offline) and shreds hull/pilot HP until peeled.
3. **Require Multi-Gunner Resonance OR Sibling Mech Intervention (Two-Tier Threshold):**
   - **Why `1` Solo Light Gunner Must Stall, Not Instantly Peel:** If a single `1-Slot` infantry gun breaks the latch in `<1.5s`, the predator never threatens escorted mechs. Instead, give the latch a **`1,000-pt` Conductive Grip Threshold** with **`60%` Embedded Ballistic Occlusion** (bullets mostly hit mech armor):
     - **`1×` Solo `1-Slot` Beam:** `130 Grip/s` (`~7.7s` — too slow to beat Stage 2 solo) + applies *Electromagnetic Spasm* (`-35%` rip DPS) to buy time.
     - **`≥2` Beams (**Multi-Arc Resonance `2.5×`**) OR `1` Overcharged Beam + Ally Whip:** `550–700 Grip/s` (**`1.4s–1.8s` clean pry-off** + `1.2s` predator stun).
     - **Sibling Friendly Mech:** Heavy melee / point-blank canister = **`1,000` instant Grip-Break (`<0.5s`)**; generalist autocannons / Tesla flak = **`1.0s–1.5s` focused peel**.
4. **Push-Forward Peel Reward (*DOOM Eternal* / *SWBF II* Rule):** Award **`100%/100%` assist parity** to every peeler and drop an instant **Capacitor Cell** (`+35%` Shield / barrel cool) on unwrap so rescuing an allied mech is both heroic and highest-EV.

---

## 3. Synthesized Design Law: Temporary Mech Arm-Puppeteering (`2×` Swing Control)

Allowing an upgraded predator to **wrap a mech's arms and body to fire its own weapons at its allies** creates a massive **`2×` swing** (`-1` friendly mech + `+1` enemy heavy weapon platform). To make it thrilling without repeating *Halo 5*'s Mantis collapse or *L4D2* Jockey ledge griefing, enforce four hard gates:

1. **Economy Gate (Law 8):** Lock the puppeteer upgrade behind an elite pool purchase (**`1 Standard Milestone Voucher`** + Community Pool + **`10%` active-elite accrual throttle** + **`60s` post-death cooldown**) so it is a high-stakes tactical play, never spammed by 4 players at once.
2. **Proactive Splice Wind-Up (`2.5s`, extendable to `3.5s` via Pilot Thrash):** Never allow instant 1-frame friendly fire. The predator must physically snake splice-tendrils around both gun arms during an audible, strobing crimson wind-up—giving allies a clean window to peel *before* a single shot is fired.
3. **Finite Duration (`6.5s`) + Loaded-Drum Ammo Coupling:** The hijacker fires strictly from the victim mech's **currently loaded Ammo Drum** (`0` drums = `0` bullets; hijacking a freshly Overdriven `3-Drum` mech is a high-skill punish). When `6.5s` expires, a hydraulic backfire ejects the predator so the `2×` swing is strictly time-bounded.
4. **Anti-Chasm Ledge-Clamp & Zero-Friendly-Fire Rescue Routing:**
   - Hijacker controls **upper-torso aim & weapon triggers** while legs clamp to `20%` stagger-walk (`≤1.2 m/s`) with a **Hard Chasm Ledge-Clamp** (cannot walk the mech off bridges into instant-death drops).
   - The strapped-in Pilot retains **Leg Counter-Braking & `±15%` Aim-Jolt Resistance** (*L4D2 Jockey* agency).
   - Friendly rescue fire deals **`0` friendly-fire hull damage** to the trapped mech, routing `100%` into the puppeteer's **`1,250-pt` Upgraded Conductive Grip Gauge**.
