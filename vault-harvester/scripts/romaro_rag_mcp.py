"""Option A: Local MCP Server exposing the 4-Layer Hybrid Romaro RAG to Antigravity, Claude, and Cursor."""

from __future__ import annotations

import json
import sqlite3

from query_romaro import list_games, query_by_game
from romaro_rag import HybridRetriever, vector_status
from yoink_common import FTS_DB_PATH

try:
    from mcp.server.mcpserver import MCPServer
    mcp = MCPServer("romaro-rag")
except ImportError:
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("romaro-rag")
_RETRIEVER = HybridRetriever()


@mcp.tool()
def romaro_hybrid_search(
    query: str,
    top_k: int = 8,
    bucket: str = "",
    game: str = "",
    expand_context: bool = True,
    use_reranker: bool = True,
    full_neighbors: bool = False,
) -> str:
    """Search the Romaro Game Design Vault using 4-layer Hybrid RAG (FTS5 + Dense Vectors + RRF + Cross-Encoder Reranker + smart-stitched Parent ±1 Context). Returns distinct passages with exact clickable YouTube timestamp (&t=<s>s) and PDF Page/Slide citations."""
    res = _RETRIEVER.search(
        query=query,
        top_k=max(1, min(20, top_k)),
        bucket=bucket,
        game=game,
        expand_context=expand_context,
        use_reranker=use_reranker,
        full_neighbors=full_neighbors,
    )
    if not res["hits"]:
        return f"No matches found for '{query}'."

    lines = [
        f"Query: '{query}' | {res['elapsed_ms']} ms | vec={res['vectors_used']} | rerank={res['reranker_used']}"
    ]
    for i, h in enumerate(res["hits"], start=1):
        loc = f" ({h['locator']})" if h["locator"] else ""
        cite = h["cite_url"] or h["path"]
        lines.append(
            f"[{i}] [{h['bucket']}] {h['title']}{loc} | rrf={h['rrf_score']} vec={h['vec_score']} rerank={h['rerank_score']}\n"
            f"Cite: {cite}\n"
            f"{h['context']}\n---"
        )
    return "\n".join(lines)


@mcp.tool()
def romaro_game_catalog(game: str = "", limit: int = 25) -> str:
    """List indexed educational talks, postmortems, and papers for a specific game/franchise (or list top covered games when game is empty)."""
    if not game.strip():
        return json.dumps(list_games(limit=limit), indent=2, ensure_ascii=False)
    rows = query_by_game(game=game, limit=limit)
    return json.dumps(rows, indent=2, ensure_ascii=False)


@mcp.tool()
def romaro_vault_stats() -> str:
    """Return current Romaro Vault FTS5 document/chunk counts and semantic vector index readiness."""
    stats = {"fts_ready": FTS_DB_PATH.exists(), "docs": 0, "chunks": 0, "games": 0, "vectors": vector_status()}
    if FTS_DB_PATH.exists():
        conn = sqlite3.connect(str(FTS_DB_PATH))
        stats["docs"] = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
        stats["chunks"] = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        stats["games"] = conn.execute("SELECT COUNT(DISTINCT game_slug) FROM doc_games").fetchone()[0]
        conn.close()
    return json.dumps(stats, indent=2)


if __name__ == "__main__":
    mcp.run()
