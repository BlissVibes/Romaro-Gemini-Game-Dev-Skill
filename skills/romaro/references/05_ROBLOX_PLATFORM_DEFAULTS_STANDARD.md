# Romaro Standard: Roblox Platform Defaults (Autopublish, PS5 Touch Controls & Standard Avatar Presets)

Every Roblox prototype or game built under the Romaro methodology ships with three platform defaults—unless the user explicitly opts out or the game style does not fit.

---

## Law 15 — Roblox Open Cloud Autopublish Pipeline (Default for All Roblox Projects)

Every Roblox project MUST include one-command and watch-mode publishing backed by the global Open Cloud engine so verified edits can be pushed live to the user's Private Experience without manual Studio clicks on every iteration.

### 1. Required Project & Global Files
- **Global Engine:** `C:\Users\Mark\.gemini\config\skills\romaro\scripts\roblox_autopublish.py` (stdlib Python 3, case-insensitive env/URL/extension matching, zero secrets printed).
- **Global Secret Store:** `C:\Users\Mark\.gemini\secrets\roblox_open_cloud.json` (`default_api_key` + per-`universeId` / per-`projectName` `keys` map).
- **Per-Project Wrapper:** `scripts/publish.ps1` (Windows PowerShell 5.1 compatible wrapper forwarding `-Init`, `-Watch`, `-Draft`, `-DryRun`, `-Status`, `-PlaceId`, `-UniverseId`, `-Url`, `-File`, `-SetGlobalKey`, `-SetProjectKey`).
- **Per-Project Manifest:** `.roblox-publish.json` at project root (`projectName`, `universeId`, `placeId`, `projectFile`, `buildOutput: "dist/<ProjectName>.rbxl"`, `buildWithRojo: true`, `versionType: "Published"`, `watchPaths`).
- **Per-Project `.gitignore`:** Must ignore `.env*`, `*.rbxl.lock`, `*.rbxlx.lock`, `dist/`, and `*.local.json`.

### 2. Lifecycle & Endpoint Rules
1. **One-Time Studio Mint:** Roblox Open Cloud cannot create a brand-new Experience from scratch. After the first playable build, the user presses `Alt + P` in Roblox Studio once to create the Private Experience and obtain its `placeId` / `universeId`.
2. **Initialize Once:** Run `.\scripts\publish.ps1 -Init -Url "<game_or_creator_url>"` (auto-resolves `universeId` via `GET https://apis.roblox.com/universes/v1/places/{placeId}/universe`) and `-SetGlobalKey` (or `-SetProjectKey`).
3. **Creator Hub Key Scope:** Instruct the user to create an API key with `universe-places:write` scope and add their IP CIDR (`0.0.0.0/0` for dev convenience or `<home_ip>/32`).
4. **Autopublish After Verified Edits:** Once `universeId`, `placeId`, and API key are configured, run `.\scripts\publish.ps1` automatically after every verified Rojo build/edit (unless the user opts out or requests `-Draft`).
5. **Lock Avoidance & Studio-Only Assets:** Always build Rojo output to `dist/<ProjectName>.rbxl` so it never collides with an open Studio `.rbxlx.lock`. If a game relies on Studio-only terrain/assets not built by Rojo, save the `.rbxlx`/`.rbxl` in Studio and pass `-File <path>`.
6. **Open Cloud Endpoint:**
   - `POST https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions?versionType=Published` (or `Saved` for `-Draft`)
   - Headers: `x-api-key: <KEY>`, `Content-Type: application/xml` for `.rbxlx` or `application/octet-stream` for `.rbxl`.

---

## Law 16 — PS5 Remote Play-Style Mobile Touch Controls (Smart Default)

### 1. Default & Genre-Fit Decision Rule
- **Default ON** for real-time 3D movement + action Roblox games (arena fighters, combat, shooters, action RPGs, adventure, platformers, 3D sports) **unless** the user says otherwise.
- **Skip / Replace** when the genre doesn't fit dual-stick action controls (e.g., card battlers, hex/board turn-based strategy, pure clickers/tycoons, visual novels, top-down tap-to-move games).
- **Mandatory Prompt:** Whenever the genre is hybrid/ambiguous **or** the user states they are developing for mobile, explicitly ask early in game creation whether they want the PS5 Remote Play floating-stick + DualSense button overlay or a genre-native touch layout.

### 2. Proven IAS Pattern 10a/10b Implementation Spec
1. **Screen & Safe Insets:** Set `StarterGui.ScreenOrientation = Enum.ScreenOrientation.LandscapeSensor` and `hud.ScreenInsets = Enum.ScreenInsets.DeviceSafeInsets` so notch/home-bar safe areas are respected.
2. **Bottom-Left Hidden Floating Analog Stick:**
   - Wide left capture zone (`LeftStickZone`) with a hidden stick ring (`BackgroundTransparency = 0.94` idle, `0.72` active) that snaps to the touch origin on `InputBegan`.
   - Wire to IAS `Move` (`Direction2D`) via a `Scriptable` `InputBinding` (`TouchMoveStick`), inverting screen Y (`-delta.Y / STICK_RADIUS`) so dragging up moves forward (`+Y`).
3. **Independent Right-Half Touch Look Drag:**
   - Track `activeLookTouch` separately from `activeStickTouch` in `RightLookZone` so moving and aiming camera work simultaneously with two thumbs.
4. **Right-Side DualSense Action Cluster:**
   - Translucent circular buttons (`STRIKE`, `SKILL`, `PARRY`, `BREAK`, `DODGE` or game equivalents) bound directly to IAS `InputAction`s via `InputBinding.Type = Automatic` with `UIButton = btn`.
5. **Compact Mobile Utility Pills & Auto-Collapse:**
   - Add compact top-right pills (`LAB`, `CAM`, etc.) and auto-collapse Debug Lab / bot drawers when `UserInputService.PreferredInput == Enum.PreferredInput.Touch`.
   - Expose a 3-state Debug Lab preview toggle (`AUTO (PreferredInput)` -> `FORCE ON` -> `FORCE OFF`) so mobile layout can be verified on desktop.
6. **Mandatory Pitfall Guard (`isPointerOverPanels`):**
   - Never return `true` from `isPointerOverPanels()` just because `isTouchModeActive()` is `true`! On actual touch devices (`UserInputService.PreferredInput == Enum.PreferredInput.Touch`), `isPointerOverPanels()` MUST return `false` (or check only non-touch mouse hits), otherwise IAS `UIButton` taps on `STRIKE`/`SKILL` get silently dropped.

---

## Law 17 — Roblox Standard Avatar Presets, Proportions & Cosmetics Carryover (Mandatory Default)

- **Hard Default:** Never hand-roll blocky `Instance.new("Part")` stick-figure or box-man characters/bots for humanoid players, teammates, heroes, or enemies in Roblox. Always default to standard Roblox **R15 `Humanoid`** character rigs using native player avatars or `Players:GetHumanoidDescriptionFromUserIdAsync(userId)` + `Players:CreateHumanoidModelFromDescriptionAsync(desc, Enum.HumanoidRigType.R15)`.
- **Classic Square Blocky Roblox Proportions & Distance-Readable Ability Hardware:**
  - Keep character bodies in **classic square blocky Roblox R15 default proportions** (flat rectangular brick torso, square blocky arms/legs, classic cylindrical Roblox head) rather than sculpted/curved custom body meshes (which would force full avatar replacement and break UGC/cosmetic layering).
  - Convey each hero's role and signature abilities from **60+ studs away** (Law 11 `< 0.5s` silhouette readability under Broadcast/OTS cameras) via **oversized, modular, welded silhouette hardware** (e.g., towering twin Tesla back coils, giant front bull-plow + smokestacks, over-shoulder railgun cannon + radar dish, overhead gantry welding crane, swept neon phase-wing blades) rather than subtle chest decals or tiny limb trims.
- **Three Mandatory Reasons:**
  1. **Native Roblox Proportions & Scale Calibration:** Standard R15 proportions (`~5.5` studs tall, `HipHeight ~2.0`, standard limb reach) guarantee arenas, cameras, doorways, and hitboxes feel right immediately.
  2. **Automatic Player Cosmetics & UGC Carryover:** Human players' hats, hair, faces, layered clothing, accessories, and bundles carry over automatically onto their active character/slot. Never wipe or cover a player's face/head cosmetics when applying team/role styling; layer subtle welded `Accessory`/gear attachments or under-rings cleanly instead.
  3. **Role/Hero Silhouette Scaling via Official `HumanoidDescription`:** Differentiate tank/agile/support silhouettes via official `HumanoidDescription` scale properties (`WidthScale`, `DepthScale`, `HeightScale`, `BodyTypeScale`, `ProportionScale`, `HeadScale`) + body/kit tinting (for AI presets) + welded class gear (`WeldConstraint` to `UpperTorso`, `RightLowerArm`, `LeftLowerLeg`, etc.).
- **Exception & Fallback Rules:**
  - Custom non-humanoid models are ONLY permitted for explicitly non-humanoid entities (vehicles, quad-legged creatures, hovering drones/orbs, static turrets) or when the user explicitly requests non-avatar custom rigs.
  - Offline / negative `UserId` local-test fallback MUST still call `Players:CreateHumanoidModelFromDescriptionAsync(presetDesc, Enum.HumanoidRigType.R15)` so bots stay standard R15 `Humanoid`s (only falling back to minimal parts if the API itself throws).
- **Custom Rigged Mech / Vehicle Import & `SurfaceAppearance` PBR Standard:**
  - **1:1 R15 Cockpit Harness Scale:** Build piloted mechs/vehicles around standard R15 proportions (`~5.5` studs tall) with an **empty cockpit harness** (no baked pilot mesh) so the live player R15 avatar and cosmetics mount cleanly inside.
  - **Deform-Only FBX + Rigid Bone Grouping:** Export custom skeletal rigs from Blender as **deform-only FBX** (`use_armature_deform_only=True`, animations baked from `CTRL_*` IK rigs) with rigid mechanical parts merged per deform bone (`Part_<BoneName>`) rather than hundreds of loose parts.
  - **UV-Locked `SurfaceAppearance` Textures (Zero Texture Sliding):** Never rely on Blender procedural shaders (`Object` coordinates swim under skeletal deformation). Bake a **2048×2048 UV-locked PBR atlas** (`ColorMap.png`, `RoughnessMap.png`, using Cycles `EMIT` pass for metallic Base Color so metals don't bake black) and apply via Roblox `SurfaceAppearance` so textures stay locked to every moving limb in-engine.
  - **Multi-Session Studio Hygiene:** Before calling Roblox Studio MCP tools, check active Studio instances and **never** modify an unrelated open place.
