"""4-Layer Hybrid RAG (FTS5 + Local Vectors + RRF + Cross-Encoder Reranker + Parent Expansion) & Multi-Provider Chat Engine."""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import requests

from query_romaro import _extract_citation, _has_source_url_column
from yoink_common import FTS_DB_PATH, INDEX_DIR, atomic_write_json, file_lock

VEC_PATH = INDEX_DIR / "romaro_vectors.fp16.npy"
VEC_IDS_PATH = INDEX_DIR / "romaro_vector_ids.npy"
VEC_META_PATH = INDEX_DIR / "romaro_vectors_meta.json"

DEFAULT_EMBED_MODEL = "BAAI/bge-large-en-v1.5"
DEFAULT_RERANK_MODEL = "BAAI/bge-reranker-v2-m3"
DEFAULT_OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")

_EMBED_CACHE: Dict[str, Any] = {}
_RERANK_CACHE: Dict[str, Any] = {}
_VEC_INDEX_CACHE: Dict[str, Any] = {}

ROMARO_SYSTEM_PROMPT = """You are Romaro, a senior game-design & multiplayer systems architect grounded in the local Romaro Game Design Vault.
Rules:
1. Answer strictly using the retrieved Vault Passages below plus Romaro's 13 Universal Laws (roles/counter-play, anti-snowball economy, anti-item-creep, spatial topology, swarm scalability, readability, netcode/feel).
2. Cite sources inline using [1], [2], etc., and include the exact clickable URL / YouTube timestamp (&t=<s>s) or Page/Slide locator provided in the passage metadata.
3. Never invent quotes, numbers, talk titles, URLs, or timestamps that are not in the retrieved passages. If the retrieved passages don't cover a detail, say so clearly and suggest a narrower search query."""


def _detect_torch_device() -> str:
    try:
        import torch

        if torch.cuda.is_available():
            return "cuda"
    except Exception:
        pass
    return "cpu"


def _get_embedder(model_name: str = DEFAULT_EMBED_MODEL):
    if model_name in _EMBED_CACHE:
        return _EMBED_CACHE[model_name]
    from sentence_transformers import SentenceTransformer

    dev = _detect_torch_device()
    try:
        kwargs = {"device": dev}
        if dev == "cuda":
            import torch

            kwargs["model_kwargs"] = {"torch_dtype": torch.float16}
        model = SentenceTransformer(model_name, **kwargs)
    except Exception:
        model = SentenceTransformer(model_name, device="cpu")
    _EMBED_CACHE[model_name] = model
    return model


def _get_reranker(model_name: str = DEFAULT_RERANK_MODEL):
    if model_name in _RERANK_CACHE:
        return _RERANK_CACHE[model_name]
    from sentence_transformers import CrossEncoder

    dev = _detect_torch_device()
    try:
        model = CrossEncoder(model_name, device=dev)
    except Exception:
        model = CrossEncoder(model_name, device="cpu")
    _RERANK_CACHE[model_name] = model
    return model


def vector_status() -> Dict[str, Any]:
    if VEC_PATH.exists() and VEC_IDS_PATH.exists() and VEC_META_PATH.exists():
        try:
            meta = json.loads(VEC_META_PATH.read_text(encoding="utf-8", errors="replace"))
            return {"ready": True, "bytes": VEC_PATH.stat().st_size, **meta}
        except Exception:
            pass
    return {"ready": False, "model": DEFAULT_EMBED_MODEL, "chunk_count": 0, "dim": 0, "bytes": 0}


def build_vector_index(
    model_name: str = DEFAULT_EMBED_MODEL,
    batch_size: int = 128,
    db_path: Path = FTS_DB_PATH,
) -> Dict[str, Any]:
    """Embed all chunks in romaro_fts.db on GPU (float16) with CPU fallback and atomic save."""
    if not db_path.exists():
        raise FileNotFoundError(f"FTS5 index not found: {db_path}. Run build_romaro_index.py first.")

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    with file_lock(INDEX_DIR / "vec_build.lock", timeout=2.0, stale_sec=1800.0):
        conn = sqlite3.connect(str(db_path))
        rows = conn.execute(
            """
            SELECT c.id, d.title, c.content
            FROM chunks c
            JOIN docs d ON d.id = c.doc_id
            ORDER BY c.id ASC
            """
        ).fetchall()
        conn.close()

        if not rows:
            raise RuntimeError("No chunks found in romaro_fts.db")

        chunk_ids = np.array([int(r[0]) for r in rows], dtype=np.int64)
        texts = [f"{r[1]}\n{r[2]}" for r in rows]

        model = _get_embedder(model_name)
        print(f"[vec] Embedding {len(texts)} chunks with {model_name} (batch_size={batch_size})...")
        t0 = time.perf_counter()
        vecs = model.encode(
            texts,
            batch_size=batch_size,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        ).astype(np.float16)
        elapsed = round(time.perf_counter() - t0, 2)

        tmp_vec = VEC_PATH.with_name(f"{VEC_PATH.name}.{os.getpid()}.tmp.npy")
        tmp_ids = VEC_IDS_PATH.with_name(f"{VEC_IDS_PATH.name}.{os.getpid()}.tmp.npy")
        np.save(str(tmp_vec), vecs)
        np.save(str(tmp_ids), chunk_ids)
        os.replace(tmp_vec, VEC_PATH)
        os.replace(tmp_ids, VEC_IDS_PATH)

        meta = {
            "model": model_name,
            "dim": int(vecs.shape[1]),
            "chunk_count": int(vecs.shape[0]),
            "elapsed_sec": elapsed,
            "built_at": _dt.datetime.now(_dt.timezone.utc).isoformat(),
        }
        atomic_write_json(VEC_META_PATH, meta)
        _VEC_INDEX_CACHE.clear()
        print(f"[vec] Built {VEC_PATH} ({VEC_PATH.stat().st_size / (1024*1024):.1f} MB) in {elapsed}s")
        return meta


def _stitch_chunks(
    ctx_rows: List[sqlite3.Row],
    center_idx: int,
    neighbor_chars: int = 500,
    full_neighbors: bool = False,
) -> str:
    """Stitch [center-1, center, center+1] without repeating CHUNK_OVERLAP text.

    Always preserves 100% of center_idx. Trims prev/next non-overlapping wings to
    neighbor_chars (snapped to word/newline boundary) unless full_neighbors=True.
    """
    if not ctx_rows:
        return ""
    rows = [(int(r["chunk_idx"]), r["content"]) for r in ctx_rows]
    # Locate center chunk
    center_pos = next((i for i, (ci, _) in enumerate(rows) if ci == center_idx), 0)
    center_text = rows[center_pos][1]

    parts: List[str] = []

    if center_pos > 0:
        prev_text = rows[center_pos - 1][1]
        # Strip trailing overlap already present at start of center_text
        ov = 0
        max_ov = min(260, len(prev_text), len(center_text))
        for k in range(max_ov, 39, -1):
            if prev_text.endswith(center_text[:k]):
                ov = k
                break
        prev_wing = prev_text[:-ov] if ov else prev_text
        if not full_neighbors and len(prev_wing) > neighbor_chars:
            cut = prev_wing[-neighbor_chars:]
            # Snap forward to clean newline/space boundary when feasible
            nl = cut.find("\n")
            if 0 <= nl < 120:
                cut = cut[nl + 1 :]
            else:
                sp = cut.find(" ")
                if 0 <= sp < 60:
                    cut = cut[sp + 1 :]
            prev_wing = "…" + cut
        if prev_wing.strip():
            parts.append(prev_wing.rstrip("\n"))

    parts.append(center_text)

    if center_pos + 1 < len(rows):
        next_text = rows[center_pos + 1][1]
        # Strip leading overlap already present at end of center_text
        ov = 0
        max_ov = min(260, len(center_text), len(next_text))
        for k in range(max_ov, 39, -1):
            if center_text.endswith(next_text[:k]):
                ov = k
                break
        next_wing = next_text[ov:] if ov else next_text
        if not full_neighbors and len(next_wing) > neighbor_chars:
            cut = next_wing[:neighbor_chars]
            nl = cut.rfind("\n")
            if nl >= neighbor_chars - 120:
                cut = cut[:nl]
            else:
                sp = cut.rfind(" ")
                if sp >= neighbor_chars - 60:
                    cut = cut[:sp]
            next_wing = cut + "…"
        if next_wing.strip():
            parts.append(next_wing.lstrip("\n"))

    return "\n".join(parts)


class HybridRetriever:
    """4-Layer Hybrid Retriever: FTS5 + Dense Vectors + RRF + Cross-Encoder Reranker + Parent ±1 Context."""

    def __init__(self, db_path: Path = FTS_DB_PATH) -> None:
        self.db_path = db_path

    def _load_vectors(self) -> Optional[Tuple[np.ndarray, np.ndarray, str]]:
        if not (VEC_PATH.exists() and VEC_IDS_PATH.exists()):
            return None
        mtime = VEC_PATH.stat().st_mtime
        cached = _VEC_INDEX_CACHE.get("data")
        if cached and cached["mtime"] == mtime:
            return cached["vecs"], cached["ids"], cached["model"]

        vecs = np.load(str(VEC_PATH), mmap_mode="r")
        ids = np.load(str(VEC_IDS_PATH))
        model_name = DEFAULT_EMBED_MODEL
        if VEC_META_PATH.exists():
            try:
                model_name = json.loads(VEC_META_PATH.read_text(encoding="utf-8")).get("model", DEFAULT_EMBED_MODEL)
            except Exception:
                pass
        _VEC_INDEX_CACHE["data"] = {"mtime": mtime, "vecs": vecs, "ids": ids, "model": model_name}
        return vecs, ids, model_name

    @staticmethod
    def _sanitize_fts_query(query: str) -> str:
        tokens = re.findall(r"[A-Za-z0-9_]+", query)
        return " OR ".join(f'"{t}"' for t in tokens[:16]) if tokens else ""

    def _fts_candidates(
        self,
        conn: sqlite3.Connection,
        query: str,
        bucket: str = "",
        game: str = "",
        limit: int = 40,
    ) -> List[int]:
        fts_q = self._sanitize_fts_query(query)
        if not fts_q:
            return []
        sql = """
            SELECT c.id
            FROM chunks_fts
            JOIN chunks c ON c.id = chunks_fts.rowid
            JOIN docs d ON d.id = c.doc_id
            WHERE chunks_fts MATCH ?
        """
        params: list[Any] = [fts_q]
        if bucket.strip():
            sql += " AND LOWER(d.bucket) LIKE ?"
            params.append(f"%{bucket.strip().lower()}%")
        if game.strip():
            g_low = game.strip().lower()
            g_slug = "".join(ch if ch.isalnum() else "_" for ch in g_low).strip("_")
            sql += " AND d.id IN (SELECT doc_id FROM doc_games WHERE LOWER(game_name) LIKE ? OR LOWER(game_slug) LIKE ?)"
            params.extend([f"%{g_low}%", f"%{g_slug}%"])
        sql += " ORDER BY bm25(chunks_fts) ASC LIMIT ?"
        params.append(limit)
        try:
            return [int(r[0]) for r in conn.execute(sql, params).fetchall()]
        except sqlite3.OperationalError:
            return []

    def _vector_candidates(
        self,
        conn: sqlite3.Connection,
        query: str,
        bucket: str = "",
        game: str = "",
        limit: int = 40,
    ) -> List[Tuple[int, float]]:
        loaded = self._load_vectors()
        if loaded is None:
            return []
        vecs, ids, model_name = loaded
        model = _get_embedder(model_name)
        q_vec = model.encode([query], normalize_embeddings=True, convert_to_numpy=True)[0].astype(np.float32)

        try:
            import torch

            if torch.cuda.is_available():
                v_t = torch.from_numpy(np.asarray(vecs, dtype=np.float16)).to("cuda")
                q_t = torch.from_numpy(q_vec.astype(np.float16)).to("cuda")
                scores = torch.mv(v_t, q_t).float().cpu().numpy()
            else:
                scores = np.asarray(vecs, dtype=np.float32) @ q_vec
        except Exception:
            scores = np.asarray(vecs, dtype=np.float32) @ q_vec

        pool_k = min(len(scores), limit * 4 if (bucket.strip() or game.strip()) else limit)
        top_idx = np.argpartition(-scores, pool_k - 1)[:pool_k]
        top_idx = top_idx[np.argsort(-scores[top_idx])]

        cand_ids = [int(ids[i]) for i in top_idx]
        score_map = {int(ids[i]): float(scores[i]) for i in top_idx}

        if bucket.strip() or game.strip():
            placeholders = ",".join("?" for _ in cand_ids)
            sql = f"SELECT c.id FROM chunks c JOIN docs d ON d.id = c.doc_id WHERE c.id IN ({placeholders})"
            params: list[Any] = list(cand_ids)
            if bucket.strip():
                sql += " AND LOWER(d.bucket) LIKE ?"
                params.append(f"%{bucket.strip().lower()}%")
            if game.strip():
                g_low = game.strip().lower()
                g_slug = "".join(ch if ch.isalnum() else "_" for ch in g_low).strip("_")
                sql += " AND d.id IN (SELECT doc_id FROM doc_games WHERE LOWER(game_name) LIKE ? OR LOWER(game_slug) LIKE ?)"
                params.extend([f"%{g_low}%", f"%{g_slug}%"])
            allowed = {int(r[0]) for r in conn.execute(sql, params).fetchall()}
            cand_ids = [cid for cid in cand_ids if cid in allowed]

        return [(cid, score_map[cid]) for cid in cand_ids[:limit]]

    def search(
        self,
        query: str,
        top_k: int = 8,
        bucket: str = "",
        game: str = "",
        expand_context: bool = True,
        use_reranker: bool = True,
        full_neighbors: bool = False,
    ) -> Dict[str, Any]:
        t0 = time.perf_counter()
        if not self.db_path.exists():
            raise FileNotFoundError(f"FTS5 index not found: {self.db_path}")

        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        src_col = "COALESCE(d.source_url, '') AS source_url" if _has_source_url_column(conn) else "'' AS source_url"

        fts_ids = self._fts_candidates(conn, query, bucket=bucket, game=game, limit=40)
        vec_hits = self._vector_candidates(conn, query, bucket=bucket, game=game, limit=40)
        vec_scores = {cid: sc for cid, sc in vec_hits}

        rrf: Dict[int, float] = {}
        for rank, cid in enumerate(fts_ids, start=1):
            rrf[cid] = rrf.get(cid, 0.0) + 1.0 / (60.0 + rank)
        for rank, (cid, _) in enumerate(vec_hits, start=1):
            rrf[cid] = rrf.get(cid, 0.0) + 1.0 / (60.0 + rank)

        fused_ids = [cid for cid, _ in sorted(rrf.items(), key=lambda kv: -kv[1])[:30]]
        if not fused_ids:
            conn.close()
            return {
                "query": query,
                "elapsed_ms": round((time.perf_counter() - t0) * 1000, 1),
                "vectors_used": bool(vec_hits),
                "reranker_used": False,
                "hits": [],
            }

        placeholders = ",".join("?" for _ in fused_ids)
        rows = conn.execute(
            f"""
            SELECT c.id AS chunk_id, c.doc_id, c.chunk_idx, c.content,
                   d.bucket, d.title, d.path, {src_col}
            FROM chunks c
            JOIN docs d ON d.id = c.doc_id
            WHERE c.id IN ({placeholders})
            """,
            fused_ids,
        ).fetchall()
        row_map = {int(r["chunk_id"]): dict(r) for r in rows}
        ordered = [row_map[cid] for cid in fused_ids if cid in row_map]

        reranked = False
        if use_reranker and len(ordered) > 1:
            try:
                reranker = _get_reranker()
                pairs = [(query, f"{r['title']}\n{r['content']}") for r in ordered]
                scores = reranker.predict(pairs)
                for r, sc in zip(ordered, scores):
                    r["rerank_score"] = float(sc)
                ordered.sort(key=lambda x: -x["rerank_score"])
                reranked = True
            except Exception:
                pass

        final_hits: List[Dict[str, Any]] = []
        tokens = [t.lower() for t in re.findall(r"[A-Za-z0-9_]+", query)]
        seen_doc_chunks: Dict[int, set[int]] = {}
        selected: List[Dict[str, Any]] = []
        skipped: List[Dict[str, Any]] = []
        for r in ordered:
            if len(selected) >= top_k:
                break
            doc_id = int(r["doc_id"])
            c_idx = int(r["chunk_idx"])
            existing = seen_doc_chunks.get(doc_id)
            if expand_context and existing and any(abs(ex - c_idx) <= 1 for ex in existing):
                skipped.append(r)
                continue
            selected.append(r)
            seen_doc_chunks.setdefault(doc_id, set()).add(c_idx)
        # Fallback if deduping left fewer than top_k (e.g. single-document filtered search)
        if len(selected) < top_k and skipped:
            selected.extend(skipped[: top_k - len(selected)])

        for r in selected:
            content = r["content"]
            low = content.lower()
            pos = -1
            for tok in tokens:
                idx = low.find(tok)
                if idx != -1:
                    pos = idx
                    break
            cite = _extract_citation(r.get("source_url", ""), content, pos)

            expanded_text = content
            if expand_context:
                ctx_rows = conn.execute(
                    "SELECT chunk_idx, content FROM chunks WHERE doc_id = ? AND chunk_idx BETWEEN ? AND ? ORDER BY chunk_idx ASC",
                    (r["doc_id"], max(0, int(r["chunk_idx"]) - 1), int(r["chunk_idx"]) + 1),
                ).fetchall()
                if ctx_rows:
                    expanded_text = _stitch_chunks(
                        ctx_rows,
                        center_idx=int(r["chunk_idx"]),
                        neighbor_chars=500,
                        full_neighbors=full_neighbors,
                    )

            final_hits.append(
                {
                    "chunk_id": r["chunk_id"],
                    "doc_id": r["doc_id"],
                    "chunk_idx": r["chunk_idx"],
                    "bucket": r["bucket"],
                    "title": r["title"],
                    "path": r["path"],
                    "cite_url": cite["cite_url"],
                    "locator": cite["locator"],
                    "source_url": cite["source_url"],
                    "rrf_score": round(rrf.get(r["chunk_id"], 0.0), 5),
                    "vec_score": round(vec_scores.get(r["chunk_id"], 0.0), 4),
                    "rerank_score": round(r.get("rerank_score", 0.0), 4),
                    "snippet": content[:320].replace("\n", " "),
                    "context": expanded_text,
                }
            )

        conn.close()
        return {
            "query": query,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000, 1),
            "vectors_used": bool(vec_hits),
            "reranker_used": reranked,
            "hits": final_hits,
        }


class RomaroChatEngine:
    """Multi-provider RAG chatbot: Ollama (local Qwen/Llama) + Gemini API + Retrieval-Only."""

    def __init__(self, db_path: Path = FTS_DB_PATH) -> None:
        self.retriever = HybridRetriever(db_path=db_path)

    @staticmethod
    def list_providers() -> Dict[str, Any]:
        ollama_models: List[str] = []
        ollama_online = False
        try:
            r = requests.get(f"{DEFAULT_OLLAMA_HOST}/api/tags", timeout=2.0)
            if r.ok:
                ollama_online = True
                ollama_models = [m.get("name", "") for m in r.json().get("models", []) if m.get("name")]
        except Exception:
            pass

        gemini_ready = bool(os.environ.get("GEMINI_API_KEY", "").strip())
        return {
            "ollama": {"online": ollama_online, "host": DEFAULT_OLLAMA_HOST, "models": ollama_models},
            "gemini": {"configured": gemini_ready, "default_model": "gemini-2.5-flash"},
            "retrieval": {"ready": True},
            "vectors": vector_status(),
        }

    def chat(
        self,
        message: str,
        history: Optional[List[Dict[str, str]]] = None,
        provider: str = "auto",
        model: str = "",
        top_k: int = 8,
        bucket: str = "",
        game: str = "",
        expand_context: bool = True,
        use_reranker: bool = True,
    ) -> Dict[str, Any]:
        rag = self.retriever.search(
            query=message,
            top_k=top_k,
            bucket=bucket,
            game=game,
            expand_context=expand_context,
            use_reranker=use_reranker,
        )
        hits = rag["hits"]

        context_blocks: List[str] = []
        for idx, h in enumerate(hits, start=1):
            loc_str = f" ({h['locator']})" if h["locator"] else ""
            src_str = h["cite_url"] or h["path"]
            context_blocks.append(
                f"[{idx}] [{h['bucket']}] {h['title']}{loc_str}\nSource: {src_str}\nPassage:\n{h['context'][:3000]}"
            )
        context_text = "\n\n---\n\n".join(context_blocks) if context_blocks else "No matching vault passages found."

        prov = (provider or "auto").strip().lower()
        info = self.list_providers()
        if prov == "auto":
            if info["ollama"]["models"]:
                prov = "ollama"
            elif info["gemini"]["configured"]:
                prov = "gemini"
            else:
                prov = "retrieval"

        if prov == "ollama":
            chosen_model = model.strip() or (info["ollama"]["models"][0] if info["ollama"]["models"] else "qwen2.5:14b")
            messages = [{"role": "system", "content": f"{ROMARO_SYSTEM_PROMPT}\n\n### Retrieved Vault Passages\n{context_text}"}]
            for turn in (history or [])[-8:]:
                if turn.get("role") in ("user", "assistant") and turn.get("content"):
                    messages.append({"role": turn["role"], "content": turn["content"]})
            messages.append({"role": "user", "content": message})
            resp = requests.post(
                f"{DEFAULT_OLLAMA_HOST}/api/chat",
                json={"model": chosen_model, "messages": messages, "stream": False},
                timeout=120,
            )
            resp.raise_for_status()
            answer = resp.json().get("message", {}).get("content", "")
            return {"answer": answer, "provider": "ollama", "model": chosen_model, "rag": rag}

        if prov == "gemini":
            api_key = os.environ.get("GEMINI_API_KEY", "").strip()
            if not api_key:
                raise RuntimeError("GEMINI_API_KEY is not set in environment.")
            chosen_model = model.strip() or "gemini-2.5-flash"
            prompt = f"{ROMARO_SYSTEM_PROMPT}\n\n### Retrieved Vault Passages\n{context_text}\n\n### User Question\n{message}"
            resp = requests.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/{chosen_model}:generateContent",
                params={"key": api_key},
                json={"contents": [{"parts": [{"text": prompt}]}]},
                timeout=60,
            )
            resp.raise_for_status()
            cands = resp.json().get("candidates", [])
            answer = cands[0]["content"]["parts"][0]["text"] if cands else ""
            return {"answer": answer, "provider": "gemini", "model": chosen_model, "rag": rag}

        # Retrieval-only fallback (zero LLM needed)
        if not hits:
            summary = "No matching passages found in the Romaro Vault."
        else:
            lines = [f"**Top {len(hits)} Hybrid Vault Matches** (elapsed `{rag['elapsed_ms']} ms`, vectors=`{rag['vectors_used']}`, reranked=`{rag['reranker_used']}`):\n"]
            for idx, h in enumerate(hits, start=1):
                loc = f" ({h['locator']})" if h["locator"] else ""
                cite = h["cite_url"] or h["path"]
                lines.append(f"**[{idx}] [{h['bucket']}] {h['title']}**{loc}\n- Source: {cite}\n- Excerpt: {h['snippet']}...\n")
            summary = "\n".join(lines)
        return {"answer": summary, "provider": "retrieval", "model": "hybrid-fts5-vectors", "rag": rag}


def main() -> None:
    parser = argparse.ArgumentParser(description="Romaro 4-Layer Hybrid RAG & Chatbot CLI")
    parser.add_argument("--build-vectors", action="store_true", help="Build fp16 semantic vector index from romaro_fts.db")
    parser.add_argument("--model", default=DEFAULT_EMBED_MODEL, help="Embedding model for --build-vectors")
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--query", default="", help="Run hybrid search query")
    parser.add_argument("--chat", default="", help="Run RAG chat turn")
    parser.add_argument("--provider", default="auto", choices=["auto", "ollama", "gemini", "retrieval"])
    parser.add_argument("--bucket", default="")
    parser.add_argument("--game", default="")
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument("--no-reranker", action="store_true")
    args = parser.parse_args()

    if args.build_vectors:
        meta = build_vector_index(model_name=args.model, batch_size=args.batch_size)
        print(json.dumps(meta, indent=2))
        return

    if args.query:
        res = HybridRetriever().search(
            args.query,
            top_k=args.top_k,
            bucket=args.bucket,
            game=args.game,
            use_reranker=not args.no_reranker,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return

    if args.chat:
        res = RomaroChatEngine().chat(
            args.chat,
            provider=args.provider,
            top_k=args.top_k,
            bucket=args.bucket,
            game=args.game,
            use_reranker=not args.no_reranker,
        )
        print(res["answer"])
        return

    print(json.dumps(RomaroChatEngine.list_providers(), indent=2))


if __name__ == "__main__":
    main()
