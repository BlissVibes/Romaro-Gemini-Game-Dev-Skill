# Live Asset & Turnaround Review Template (`2D Images + 3D GLB Models`)

Reusable zero-build review site for reviewing **Nano Banana concepts, turnarounds, Studio/Blender renders, and interactive `.glb`/`.gltf` 3D models** over localhost or Tailscale (Romaro Law 18).

## Run
```powershell
pip install psutil
python review_server.py --host 0.0.0.0 --port 8772
```
*(Loopback + Tailscale CGNAT are allowlisted by default; pass `--allow-lan` for non-Tailscale LAN devices.)*

## Add New Assets (Zero HTML Rebuild)
Save files to `review/gallery_assets/` and prepend an entry to `review/gallery_manifest.json` using `"src"` and a valid `"category"` ID, then hit **↻ Refresh Assets**.

## Port to Any New Game Project
1. Copy `review/` into the new project root.
2. Edit the `PROJECT CONFIG` block at the top of `turnaround_review.html` (`PROJECT_TITLE`, `STORAGE_KEY`, `CATEGORIES`, `EXTRA_LINKS`).
3. Run `python review_server.py --host 0.0.0.0 --port <free_port>`.
