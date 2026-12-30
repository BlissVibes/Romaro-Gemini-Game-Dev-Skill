# Romaro Standard: Live Tailscale Asset & Turnaround Review Board (2D Images + 3D GLB Models)

Every game project that produces **Nano Banana concepts, 4-view orthographic turnarounds, Studio/Blender verify renders, or interactive `.glb`/`.gltf` 3D models** MUST deploy a zero-build, Tailscale-first **Live Asset & Turnaround Review Board** (`review/`) backed by `C:\Users\Mark\.gemini\config\skills\romaro\templates\review_site\`.

---

## Law 18 — Live Tailscale Asset & Turnaround Review Board Standard

### 1. Core Architecture Principles
1. **Zero HTML Rebuilds (Dynamic Manifest):** `turnaround_review.html` is a static single-page UI that fetches its asset catalog live from `GET /api/assets` (`gallery_manifest.json`). Adding new renders or turnarounds only requires dropping image/model files into `review/gallery_assets/` and prepending a JSON entry to `review/gallery_manifest.json` using `"src"` and a valid `"category"` ID, then hitting **↻ Refresh Assets**.
2. **Triple-Redundant, Non-Destructive Persistence:** Every status change, note, or pin submitted to `POST /api/reviews` is thread-safe merged (never blindly overwritten) and atomically persisted to:
   - Primary JSON (`<project>/review_notes.json`) via `.tmp` + `os.replace`
   - Backup JSON (`<project>/docs/review_backups/review_notes_backup.json`) via `shutil.copy2`
   - Human-readable Markdown audit log (`<project>/REVIEW_FEEDBACK_LOG.md`)
   - Plus browser `localStorage` with automatic startup rescue-merge (`hydrateFromDisk()`) so feedback made while the server was offline is never lost.
3. **Live Hardware & Render-Queue Telemetry:** Polls `GET /api/telemetry` every `2000ms` (with a `1.8s` server-side cache, while reading `review/render_queue.json` fresh every poll) to display:
   - NVIDIA GPU utilization, VRAM used/total, GPU temperature, and power draw (`nvidia-smi`)
   - CPU utilization & RAM (`psutil`) + non-blocking async Windows CIM/WMI CPU temperature
   - Color-coded thermal badges (`< 70°C` green, `70–81°C` amber, `>= 82°C` red)
   - Headless-only active process filter (only flags Blender `--background` / `-b` / `--python` or active 3D/image Python jobs; never flags idle Blender GUI windows or MCP helpers)
   - Expandable `#renderQueueList` showing `▶ ACTIVE`, `⏳ QUEUED`, and the last 3 `✓ DONE` jobs.
4. **Tailscale-First Single-Process Hosting & Port Hygiene:**
   - `review_server.py` uses Python's `ThreadingHTTPServer` allowlisting loopback (`127.0.0.1` / `::1`) + Tailscale CGNAT (`100.64.0.0/10`, `fd7a:115c:a1e0::/48`), with optional `--allow-lan`.
   - Always bind each concurrent project to its own free port (`8765`, `8766`, `8770`, `8772`, ...) so multiple active review boards never collide.
5. **Case-Insensitive Matching Everywhere:**
   - All URL routes, file extensions, category/status filters, and version-grouping regexes MUST use `.lower()` / `.toLowerCase()` / `/i`.

---

### 2. Master Template & Endpoints

Copy `C:\Users\Mark\.gemini\config\skills\romaro\templates\review_site\` into `<project>/review/` and customize only the `PROJECT CONFIG` block at the top of `turnaround_review.html` (`PROJECT_TITLE`, `STORAGE_KEY`, `CATEGORIES`, optional `EXTRA_LINKS`).

| Method & Path | Source / Action | Response / Behavior |
| :--- | :--- | :--- |
| `GET /` | Redirects/serves `turnaround_review.html` | Single-file Tailwind + `<model-viewer>` 4.0.0 UI. |
| `GET /api/assets` | Reads `review/gallery_manifest.json` | JSON array of asset cards (`[]` if missing). |
| `GET /api/reviews` | Reads `review_notes.json`, falls back to backup | `{ [assetId]: { status, userNote, pins, updatedAt } }`. |
| `POST /api/reviews` | Merges `{ [assetId]: { status?, userNote?, pins? } }` | Atomic `.tmp` write + backup copy + `REVIEW_FEEDBACK_LOG.md` regen. |
| `GET /api/telemetry` | Cached `1.8s`, fresh `render_queue.json` | `{ cpu, gpu, activeProcs, queue, ts }`. |
| `GET /balance_map.html` | Optional passthrough to `tools/*balance_map*.html` or `docs/*balance_map*.html` | Links directly from the review header when a balance map exists. |

---

### 3. Required UI Capabilities (`turnaround_review.html`)
- **Dynamic Manifest Schema (`gallery_manifest.json`):** Never use `"file"` instead of `"src"`, and always match one of the UI's `CATEGORIES` IDs:
  - **2D Image / Render:** `{ "id": "<slug>-v1", "title": "...", "category": "<cat>", "tag": "...", "defaultStatus": "pending", "src": "gallery_assets/<file.png>", "notes": "..." }`
  - **Interactive 3D `.glb` Model:** Include `"type": "model"` with `"src": "gallery_assets/<model.glb>"`.
  - **Textured Animation Playblast (`.mp4`):** Include `"type": "video"` with `"src": "gallery_assets/<playblast.mp4>"`.
- **2D Spatial Pins, 3D Surface Hotspots & Inline Playblast Videos:**
  - Click any 2D image to drop numbered `(x%, y%)` pins, or orbit and click any `.glb`/`.gltf` model in `<model-viewer>` to drop 3D surface hotspots (`pos3d`, `norm3d`).
  - Support `"type": "video"` manifest entries rendering inline looping `<video autoplay loop muted playsinline controls>` cards for fast textured EEVEE animation playblasts (`.mp4`).
- **Default Viewport Scale & Framing Standard (Never Zoomed-In):**
  - Use **`max-w-7xl`** for the main container and **`grid-cols-1 sm:grid-cols-2 lg:grid-cols-3`** for the gallery grid (avoid oversized `max-w-[1600px]` cards that make the site feel zoomed in).
  - Pull back `<model-viewer>` default framing (`camera-orbit="35deg 75deg 150%"`, `field-of-view="38deg"`) so tall mechs/characters sit comfortably in frame with breathing room.
- **Per-Object Version Grouping (`Group Versions`, default ON):** Automatically collapses `-v1`, `-v2`, `_v3` assets into one card with a `Version (N)` dropdown while keeping each version's status/notes/pins isolated by `asset.id`.
- **3-Tier Clipboard Image Copy:** Async `ClipboardItem` -> `execCommand('copy')` fallback -> automatic download fallback on plain HTTP Tailscale/LAN.
- **Single-Asset & Global Feedback Export:** One-click `Feedback` per card/lightbox and `Copy Feedback` header modal producing paste-ready `[STATUS] Title (id)` + notes + pin coordinates.
