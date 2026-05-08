"""Local model + embedding-based retrieval via Ollama.

- Chunks every doc in prep/ + frameworks/ into ~800-char paragraphs
- Embeds each chunk with nomic-embed-text (cached to cache/embeddings.npz)
- On query: embeds the question, returns top-k by cosine similarity
- Streams answers from Qwen 2.5 7B Instruct
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Iterator

import numpy as np
import ollama

CHUNK_SIZE = 600
MAX_CHUNK = 1500
EMBED_MODEL = os.environ.get("OLLAMA_EMBED_MODEL", "nomic-embed-text")
DEFAULT_LOCAL_LLM = "qwen2.5:7b-instruct"

ROOT = Path(__file__).parent
CACHE = ROOT / "cache" / "embeddings.npz"
SETTINGS = ROOT / "cache" / "settings.json"


def get_local_llm() -> str:
    if SETTINGS.exists():
        try:
            v = json.loads(SETTINGS.read_text()).get("local_llm")
            if v:
                return v
        except Exception:
            pass
    return os.environ.get("OLLAMA_LLM", DEFAULT_LOCAL_LLM)


def _split_long(text: str) -> list[str]:
    if len(text) <= MAX_CHUNK:
        return [text]
    sents = re.split(r"(?<=[.!?])\s+", text)
    out: list[str] = []
    buf = ""
    for s in sents:
        if len(s) > MAX_CHUNK:
            if buf:
                out.append(buf)
                buf = ""
            for i in range(0, len(s), MAX_CHUNK):
                out.append(s[i : i + MAX_CHUNK])
        elif len(buf) + len(s) + 1 > MAX_CHUNK and buf:
            out.append(buf)
            buf = s
        else:
            buf = (buf + " " + s) if buf else s
    if buf:
        out.append(buf)
    return out


STORY_PATTERNS = (
    "story_", "resume_", "mock_interview", "interview_prep_",
    "_brief.md", "segmentation_framework",
)
QBANK_PATTERNS = ("question_bank", "behavioral_patterns")


def _classify_source(filename: str) -> str:
    name = filename.lower()
    if any(p in name for p in QBANK_PATTERNS):
        return "question_bank"
    if any(p in name for p in STORY_PATTERNS):
        return "story"
    if filename.startswith("frameworks/") or "framework" in name or "playbook" in name:
        return "framework"
    return "reference"


HEADER_RE = re.compile(r"(?m)^(#{1,3} .+|STORY \d+[^\n]*)$")


def _split_section(content: str) -> list[str]:
    paras = [p.strip() for p in content.split("\n\n") if p.strip()]
    expanded: list[str] = []
    for p in paras:
        expanded.extend(_split_long(p))
    out: list[str] = []
    buf = ""
    for p in expanded:
        test = (buf + "\n\n" + p) if buf else p
        if len(test) > CHUNK_SIZE and buf:
            out.append(buf)
            buf = p
        else:
            buf = test
    if buf:
        out.append(buf)
    return out


def _chunk(text: str, source: str, kind: str) -> list[dict]:
    parts = HEADER_RE.split(text)
    sections: list[tuple[str, str]] = []
    if parts[0].strip():
        sections.append(("", parts[0].strip()))
    i = 1
    while i < len(parts):
        header = parts[i].strip()
        content = parts[i + 1].strip() if i + 1 < len(parts) else ""
        sections.append((header, content))
        i += 2

    chunks: list[dict] = []
    for header, content in sections:
        full = (header + "\n\n" + content).strip() if header else content
        if not full:
            continue
        if len(full) <= MAX_CHUNK:
            chunks.append({"source": source, "kind": kind, "text": full})
            continue
        for piece in _split_section(content):
            text = (header + "\n\n" + piece) if header else piece
            chunks.append({"source": source, "kind": kind, "text": text})
    return chunks


def _gather_chunks() -> list[dict]:
    chunks: list[dict] = []
    for d, default_kind in [
        (ROOT / "frameworks", "framework"),
        (ROOT / "references", "reference"),
        (ROOT / "prep", None),
    ]:
        if not d.exists():
            continue
        for f in sorted(list(d.glob("**/*.md")) + list(d.glob("**/*.txt"))):
            kind = default_kind or _classify_source(f.name)
            chunks.extend(_chunk(f.read_text(), f.name, kind))
    return chunks


def build_index(force: bool = False) -> tuple[list[dict], np.ndarray]:
    chunks = _gather_chunks()
    if CACHE.exists() and not force:
        loaded = np.load(CACHE, allow_pickle=True)
        cached_chunks = loaded["chunks"].tolist()
        if len(cached_chunks) == len(chunks) and all(
            cached_chunks[i]["text"] == chunks[i]["text"] for i in range(len(chunks))
        ):
            return cached_chunks, loaded["embeddings"]

    valid_chunks: list[dict] = []
    embeddings: list = []
    for c in chunks:
        if len(c["text"].strip()) < 20:
            continue
        r = ollama.embed(model=EMBED_MODEL, input=c["text"])
        emb = np.array(r["embeddings"][0], dtype=np.float32)
        norm = np.linalg.norm(emb)
        if not np.all(np.isfinite(emb)) or norm < 1e-6:
            continue
        valid_chunks.append(c)
        embeddings.append(emb / norm)
    arr = np.array(embeddings, dtype=np.float32)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    np.savez(CACHE, chunks=np.array(valid_chunks, dtype=object), embeddings=arr)
    return valid_chunks, arr


def retrieve(
    question: str,
    chunks: list[dict],
    embeddings: np.ndarray,
    k: int = 8,
    kind_filter: set[str] | None = None,
) -> list[dict]:
    qe = np.array(
        ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0],
        dtype=np.float32,
    )
    qn = np.linalg.norm(qe)
    if qn < 1e-6:
        return []
    qe = qe / qn
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        sims = embeddings @ qe
    sims = np.nan_to_num(sims, nan=-1.0, posinf=-1.0, neginf=-1.0)
    if kind_filter:
        mask = np.array([c.get("kind") in kind_filter for c in chunks])
        sims = np.where(mask, sims, -1e9)
    top = np.argsort(sims)[-k:][::-1]
    return [{**chunks[i], "score": float(sims[i])} for i in top if sims[i] > -1e8]


def format_context(retrieved: list[dict]) -> str:
    blocks = []
    for r in retrieved:
        blocks.append(f'<chunk source="{r["source"]}" score="{r["score"]:.2f}">\n{r["text"]}\n</chunk>')
    return "\n\n".join(blocks)


def stream_local(
    system_prompt: str,
    user_msg: str,
    max_tokens: int = 600,
    model: str | None = None,
) -> Iterator[str]:
    for chunk in ollama.chat(
        model=model or get_local_llm(),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_msg},
        ],
        stream=True,
        options={"temperature": 0.3, "num_predict": max_tokens},
    ):
        msg = chunk.get("message", {})
        if "content" in msg:
            yield msg["content"]
