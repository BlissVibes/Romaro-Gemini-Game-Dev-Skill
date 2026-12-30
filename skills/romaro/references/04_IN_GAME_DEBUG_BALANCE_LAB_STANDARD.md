# Romaro Standard: In-Game Live Debug & Balance Lab (Sectioned Multi-Tab Architecture)

Every playable prototype built under the Romaro methodology MUST ship with a **sectioned, multi-tab In-Game Debug & Balance Lab** (`F2` hotkey + non-intrusive top-bar toggle pill) so the designer can tune movement speeds, attack damages, per-attack floating damage numbers, cooldown/recharge timers, enemy/AI Director parameters, and camera/feel presets **live between or during matches without returning to the editor**.

---

## 1. Non-Negotiable Architecture Rules

1. **Single Authoritative Config (`BalanceConfig`):**
   - All gameplay numbers (walk/sprint/dash speeds, attack damages, multipliers, fire rates, cooldown/recharge timers, HP/shield caps, reload durations, enemy stats, camera offsets) live in one shared config module—**never** scattered as local constants inside server/client scripts.
   - Server/client combat, movement, AI, and camera loops MUST read from the live config (or reactive attributes synced from it) on every tick/cast so edits take effect immediately without restarting the match.
2. **Typed Tunable Catalog (`TUNABLE_CATALOG`):**
   - Every exposed numeric parameter defines `{ Group, Key, Label, Min, Max, Step, Unit, Default }`.
   - Every tunable MUST clamp cleanly to `[Min, Max]` on both client input and server authority.
   - All key/preset/role/command comparisons MUST be **case-insensitive** (`string.lower(...)`).
3. **Wire Replication (`BalanceState` Attributes + `DebugLabRemote`):**
   - Replicate active numeric tunables and toggle flags to clients via lightweight Instance attributes (e.g., `ReplicatedStorage.BalanceState` with `Group__Key` attributes) so HUDs, camera rigs, and client feel update instantaneously.
   - Mutations go client → `DebugLabRemote` → server `ConfigLiveSync` → clamp & apply → `SyncToInstance()`.
4. **Zero-Friction Griesemer Adjustment Controls:**
   - Every numeric row in the Debug Lab provides:
     - **`[-10%]` / `[+10%]` macro steppers** (following Jaime Griesemer's rule: *halve, double, or nudge 10% until it feels wrong, then back off*)
     - **`[-]` / `[+]` fine steppers** (`Step`)
     - **Direct numeric `TextBox`** (commit on focus lost / Enter)
     - **Per-section `[Reset Section]`** and **global `[Reset All Defaults]`** buttons.

---

## 2. Mandatory Sectioned Tab Layout (Minimum 6 Tabs)

| Tab # | Tab Name | Required Live Controls |
| :---: | :--- | :--- |
| **1** | **Design Forks & Presets** | A/B/C/D architectural fork switches (e.g. reload model, AI token budget, parry/camera presets) + quick macro presets (e.g., *Arcade Fast*, *Canon Brutal*, *Solo Test*). |
| **2** | **Player & Movement** | Walk speed, sprint speed/mult, dash speed, dash duration, **dash recharge timer**, max dash charges, coyote time, buffer window, max HP, shield caps, **shield regen delay & rate**, crouch/vault speed. |
| **3** | **Weapons & Damage** | Per-weapon / per-attack base damage, weakpoint/crit multiplier, fire rate / RPS, **per-attack cooldown / recharge timers**, heat/ammo capacity, **cooling / reload duration**, **Floating Damage Numbers toggle**, **Attack-Name tag toggle**, **5s Rolling DPS Meter toggle**, **Infinite Ammo / Instant Cooldowns** toggles. |
| **4** | **Vehicles / Mechs / Specials** | Mech/vehicle hull HP, move/turn/strafe speeds, primary/secondary attack damages, **ability recharge timers**, barrel overheat/cooldown rates, **mini-game / reload timings** (safe/gold/eject/auto-reload), hijack/special durations. |
| **5** | **Enemies & AI Director** | Per-archetype HP, move/dive speeds, attack damage, attack cooldowns, **Director wave budget & spawn interval**, **max active swarm cap**, friendly AI/bot count, instant spawn buttons, and **Refill All HP & Cooldowns**. |
| **6** | **Camera, Roles & Match** | Camera preset switcher, **live FOV / Boom X / Boom Y / Boom Z deltas**, live **Role / Class / Loadout swapper**, **God Mode**, match phase / timer controls, and quick teleport / arena reset. |

---

## 3. Per-Attack Floating Damage Numbers & Live DPS Telemetry

To validate balance changes empirically during playtests, every prototype MUST include a toggleable **Floating World-to-Screen Damage Telemetry** layer:

- **Server Emission (`DamageNumberRemote`):** Whenever any damage event resolves, the server emits `{ WorldPos, Amount, AttackName, Kind, TargetName, IsWeakpoint }` (only when `ShowFloatingDamageNumbers` is enabled).
- **Color Coding by Damage Kind:**
  - `Normal` → Crisp White (`#F5F7FA`)
  - `Weakpoint` / `Crit` → Gold (`#FFD147`, larger scale + `!`)
  - `Heavy` / `APU` / `Explosive` → Amber-Orange (`#FF7A2F`)
  - `Shield` / `Mitigated` → Cyan (`#52D6FF`)
  - `Hazard` / `Incoming` / `Self` → Crimson (`#FF4757`)
- **Attack Label Tag:** When `ShowAttackNameOnDamage` is on, render `[Attack Name]` next to or beneath the number (e.g., `142! [Pulse Rifle Weakpoint]`, `88 [APU Autocannon]`, `250 [Dash Impact]`) so the player immediately sees *which* attack produced *which* damage number.
- **Rolling 5s DPS Meter:** Client tracks recent outgoing damage timestamps in a 5-second sliding window and displays current **DPS** + **Last Hit Attack** in a compact HUD pill.

---

## 4. Isolation & Production Safety

- Keep all Debug Lab mutations behind a single server handler (`ConfigLiveSync`) with an explicit `DebugLabEnabled` gate (default `true` in prototypes/Studio; cleanly disableable or admin-gated for live production).
- Never block standard combat inputs when the `F2` Debug Lab is closed; when open, unlock mouse cursor / focus cleanly and restore combat lock on close.
