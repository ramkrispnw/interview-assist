# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Run / setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then paste ANTHROPIC_API_KEY
python agent.py        # main CLI entry point
```

There is **no test suite, linter, or build step.** Phase 0 is a single-process CLI; verify behavior by running `agent.py` and exercising slash commands.

Local-model paths require Ollama running locally (`ollama serve`) plus `qwen2.5:7b-instruct` and `nomic-embed-text` pulled. Without Ollama, only cloud routes work; local routes fall back to Sonnet at runtime.

## Architecture

Three Python files do all the work — keep them that way:

- **`agent.py`** — CLI loop, classification dispatch, slash commands, Anthropic streaming, audit/refine/manifest features. Owns settings.
- **`local.py`** — Ollama embedding index, retrieval, local LLM streaming. Pure module — no CLI, no Anthropic imports.
- **`prompts.py`** — all system prompts. `SYSTEM_PROMPT` for cloud, `LOCAL_BEHAVIORAL_PROMPT`/`LOCAL_CONVERSATIONAL_PROMPT` for local, `BEHAVIORAL_STRICT_ADDENDUM` for cloud behavioral hallucination control, `CLASSIFY_PROMPT` for the classifier.

### Per-question-type model routing (the central abstraction)

Every user question is classified into one of 8 types (`classify`, `behavioral`, `conversational`, `case`, `estimation`, `metrics`, `product_sense`, `technical`). Each type maps independently to a model. The active mapping is computed by `agent.get_models()` as: **preset defaults** (`PRESETS[mode]`) **+ per-type overrides** (`settings.json["models"]`). Presets: `cloud_fast`, `claude_only`, `hybrid`, `local_only`. Overrides clear when `/mode <preset>` is reapplied. A model name starting with `claude-` routes to Anthropic; anything else routes through Ollama (`is_local_model()`).

When adding new behavior, ask: does this apply per-type, or globally? If per-type, plumb it through the routing table — don't hardcode behavior keyed on model strings.

### Cloud vs local answer paths diverge meaningfully

- **Cloud** (`answer_claude`): sends the **full corpus** as a system message with `cache_control: ephemeral` so subsequent calls hit the prompt cache. The behavioral strict addendum is appended **after** the cache marker so manifest changes don't invalidate the cache. No retrieval — the model sees everything.
- **Local** (`answer_local`): runs **embedding retrieval** via `local.retrieve()` with `kind_filter={"story"}` for behavioral questions. Falls back to unfiltered retrieval if filtered yields nothing. Local models can't hold the full corpus, so retrieval is load-bearing.

This means local and cloud have **different failure modes**: cloud hallucinates by inventing stories the corpus doesn't contain (mitigated by `BEHAVIORAL_STRICT_ADDENDUM` + `story_manifest.json`); local hallucinates by missing relevant chunks (mitigated by header-aware chunking + kind filtering + worked examples in the prompt).

### Corpus loading & chunk classification

`load_corpus()` (cloud) concatenates everything in `frameworks/`, `references/`, `prep/` wrapped in `<FRAMEWORK>`/`<REFERENCE>`/`<PREP>` tags by directory.

`local._gather_chunks()` (retrieval) classifies each chunk by `kind`:

- Files in `frameworks/` → `framework`
- Files in `references/` → `reference`
- Files in `prep/` → classified by **filename pattern** via `local._classify_source()`:
  - `story_*`, `resume_*`, `mock_interview*`, `interview_prep_*`, `*_brief.md`, `segmentation_framework` → **`story`**
  - `*question_bank*`, `*behavioral_patterns*` → **`question_bank`** (excluded from behavioral retrieval)
  - everything else → `reference`

**Filename conventions are load-bearing** — they drive the `kind` filter that prevents behavioral retrieval from surfacing question banks instead of stories. When adding new prep file types, add a pattern to `STORY_PATTERNS` or `QBANK_PATTERNS` in `local.py`, not to a separate registry.

### Story manifest (anti-hallucination for cloud behavioral)

`get_manifest()` builds `cache/story_manifest.json` by sending the entire prep corpus to Sonnet once, asking it to extract a deduped list of distinct stories with title/company/best-for/headline-metric/summary. The manifest is then injected into `BEHAVIORAL_STRICT_ADDENDUM` as an explicit allow-list. This prevents the model from inventing stories like "TechCorp's Q3 launch" — it must pick a title verbatim from the manifest.

Rebuild via `/manifest rebuild` whenever `prep/` changes meaningfully.

### Settings & cache layout

Everything mutable lives in `cache/` (gitignored):

- `cache/settings.json` — `{mode, models, local_llm}` — read/written by `_read_settings`/`_write_settings`
- `cache/embeddings.npz` — chunk text + embeddings, invalidated by exact text mismatch
- `cache/story_manifest.json` — built lazily, refreshed via `/manifest rebuild`
- `cache/job_context.json` — current `/job` context, prepended to every system prompt as a separate block
- `cache/audit_<ts>.md` — outputs of `/audit`

There is no migration story for these files. If schema changes, delete and rebuild.

### Streaming rendering

`render_stream()` in `agent.py` wraps any `Iterator[str]` in a `rich.live.Live` Markdown renderer and returns the full buffer. Both cloud and local paths feed through it, which is why outputs render identically. TTFT is captured by an `on_first_token` callback for telemetry.

## Conventions worth knowing

- **No artificial token caps** on cloud answers (`max_tokens=16000`); brevity for behavioral comes from the strict addendum's "STOP after R" rule, not from token limits. Don't add caps thinking it'll improve quality.
- **Job context** (`get_job_context()`) is prepended to system prompts in both paths. If you add a new path that builds its own system prompt, plumb it through too.
- **`refine` always routes through Sonnet** even if the original answer was local — local models lack full-corpus context for self-critique. Don't try to make refine model-agnostic.
- **`prep/` is gitignored.** Never write code that assumes prep content is committed or test-fixturable. The `examples/` folder holds public templates the user copies in.
- **Behavioral retrieval uses `kind_filter={"story"}` first, then falls back unfiltered.** This two-pass pattern handles the case where a behavioral question's wording happens to match a framework file better than any story.
