# Romaro — Gemini / Antigravity Game Design Skill, Hybrid RAG & Game Dev Chatbot

**Romaro** (honoring John Romero) is a turnkey game-design architecture skill, **4-Layer Hybrid RAG engine**, **local MCP server**, and **web chatbot** for **Google Antigravity / Gemini / Claude / Cursor** or **100% offline local LLMs (Ollama / Qwen)**.

It combines:
- **13 Universal Laws**, **6 Synthesis Volumes**, **14 Game/Domain Dossiers**, and a **SIGGRAPH & GDC Master Catalog** (~194 indexed talks/papers)
- **Yoink Offline Corpus Harvesters** (Valve, Bungie, *Game AI Pro* Vols 1–3, GDC Vault `/free`, GDC & dev YouTube transcripts with `[HH:MM:SS]` + `faster-whisper` audio fallback, *Game Developer* Magazine, netcode/studio blogs, and swarm/XPBD physics papers)
- **4-Layer Hybrid RAG (`romaro_rag.py`):** SQLite **FTS5** + **`BAAI/bge-large-en-v1.5`** float16 dense vectors + **Reciprocal Rank Fusion** + **`BAAI/bge-reranker-v2-m3`** Cross-Encoder reranker + **Parent ±1 context expansion** with exact clickable YouTube `&t=<s>s` and PDF `Page N` citations.

---

## Quickstart (Turnkey Install)

### Antigravity Plugin (Local or Cloud)
```bash
agy plugin install https://github.com/BlissVibes/Romaro-Gemini-Game-Dev-Skill
```

### Windows (PowerShell)
```powershell
git clone https://github.com/BlissVibes/Romaro-Gemini-Game-Dev-Skill.git
cd Romaro-Gemini-Game-Dev-Skill
.\setup.ps1
```

### macOS / Linux
```bash
git clone https://github.com/BlissVibes/Romaro-Gemini-Game-Dev-Skill.git
cd Romaro-Gemini-Game-Dev-Skill
chmod +x setup.sh && ./setup.sh
```

By default, the vault stores data inside `vault-harvester/`. To store the downloaded corpus on another drive/folder, set `ROMARO_VAULT_DIR`:
```powershell
$env:ROMARO_VAULT_DIR = "D:\RomaroVault"
```

---

## Build Your Local Hybrid RAG Knowledge Base

```powershell
cd vault-harvester\scripts
..\..\.venv\Scripts\python.exe run_full_harvest.py --mode full
..\..\.venv\Scripts\python.exe build_romaro_index.py
..\..\.venv\Scripts\python.exe romaro_rag.py --build-vectors
```

---

## Option A — Connect as a Local MCP Server (Best for Antigravity / Claude / Cursor)

Add `romaro-rag` to your `mcp_config.json` (adjust paths to your clone):
```json
{
  "mcpServers": {
    "romaro-rag": {
      "command": "/ABS/PATH/TO/Romaro-Gemini-Game-Dev-Skill/.venv/Scripts/python.exe",
      "args": ["/ABS/PATH/TO/Romaro-Gemini-Game-Dev-Skill/vault-harvester/scripts/romaro_rag_mcp.py"],
      "env": {
        "ROMARO_VAULT_DIR": "/ABS/PATH/TO/YOUR/VAULT"
      }
    }
  }
}
```
Exposes `romaro_hybrid_search`, `romaro_game_catalog`, and `romaro_vault_stats`.

---

## Option B — Local & Tailscale Game Dev Chatbot UI (`Ollama` / `Gemini` / `Retrieval-Only`)

Start the local web server (serves both the Live Harvest Monitor at `/` and the Hybrid RAG Chatbot at `/chat`):
```powershell
..\..\.venv\Scripts\python.exe romaro_monitor_server.py --host 127.0.0.1 --port 8770
```
- **100% Offline Local LLM (Ollama + Qwen):** Install [Ollama](https://ollama.com/), pull a model (`ollama pull qwen2.5:14b`), and open `http://127.0.0.1:8770/chat`.
- **Gemini API:** Set `GEMINI_API_KEY` before launching the server and pick **Gemini API** in `/chat`.
- **Retrieval-Only Mode:** Instant cited search with zero LLM required.
- **Remote Access Over Tailscale:**
  ```powershell
  tailscale serve --bg --yes --tcp=8770 tcp://127.0.0.1:8770
  ```
  Access `/` and `/chat` securely from any of your Tailscale devices (`http://<your-machine>.tail*.ts.net:8770/chat`).
