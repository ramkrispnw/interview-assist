# interview-assist

A live CLI assistant for senior-IC interviews (PMM, PM, engineering leadership, consulting cases). Type a question, get a glanceable STAR or framework-formatted assist drawn from your own prep docs. Built to handle behavioral, case study, estimation, metrics diagnosis, product sense, system design, and conversational questions with per-type model routing.

**Status:** Phase 0 (typed CLI), Phase 0.5 (Textual TUI), Phase 1 (audio + streaming STT), and Phase Mock (spoken mock interviews) are all code-complete. Pending: real-world dry run on live Zoom to validate end-to-end latency and PMM-jargon STT accuracy.

---

## What it does

- **8 question types** auto-classified — `behavioral`, `case`, `estimation`, `metrics`, `product_sense`, `technical`, `conversational`, plus internal `classify`
- **Per-type model routing** — Haiku 4.5 for fast story retrieval, Sonnet 4.6 for case reasoning, Opus 4.7 for hardest reasoning, or local Ollama models for $0 practice
- **Anti-hallucination prompt** with worked examples and explicit "no inventing facts" rules
- **Embedding-based retrieval** over your prep corpus (header-aware chunking, story-kind filtering)
- **Live markdown rendering** with tables, MECE hypothesis trees, STAR scorecards via `rich`
- **`/audit`** command — runs your most-recent resume as ground truth and finds metric drift, missing STAR fields, vague claims, and stale dates across your prep docs
- **`/refine`** command — critiques and regenerates the last response for tighter logical flow
- **Settings persistence** — preset routing, per-type overrides, dropdown picker for model selection
- **Local + cloud hybrid** — Ollama (Phi-4, Qwen, Llama) for $0 offline, Claude API for live interviews

---

## Quick start

### 1. Clone and install

```bash
git clone <repo-url>
cd interview-assist
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Add your Anthropic API key

The TUI prompts for a key on first run and saves it to `.env` for you. If you'd rather set it manually:

```bash
cp .env.example .env
# Edit .env — paste your key from console.anthropic.com/settings/keys
```

To replace the key later, run `/key` inside the TUI.

### 3. Add your prep data

The `prep/` folder is gitignored — your stuff stays on your machine. Start from the templates:

```bash
mkdir -p prep
cp examples/story_template.md       prep/story_<topic>.md
cp examples/resume_template.md      prep/resume_<role>.md
cp examples/interview_prep_template.md prep/interview_prep.md
```

Edit each file with your **real** stories, real metrics, real companies. Hallucination protection is strong but it can't invent good stories for you — the corpus IS the agent's memory.

### 4. (Optional) Set up local models for $0 practice

```bash
brew install ollama
ollama serve &
ollama pull qwen2.5:7b-instruct      # ~4.5 GB, fast on Apple Silicon
ollama pull nomic-embed-text          # 274 MB, for embeddings
# Or larger for better reasoning:
# ollama pull phi4                    # ~9 GB, MIT licensed
# ollama pull qwen2.5:14b-instruct    # ~8.5 GB
```

### 5. Run

```bash
python tui.py     # multi-pane TUI (recommended) — status bar, main pane, q-log sidebar
# or
python agent.py   # legacy single-stream CLI (pipe-friendly; for scripting and audit reruns)
```

Type a question, type `/help` for commands, `quit` to exit.

For spoken use (mock interviews + live-assist during real interviews), see `audio.py` and `PHASE_1_PLAN.md`. Quick setup:
- `brew install blackhole-2ch` (for capturing system audio in live interviews)
- Add `DEEPGRAM_API_KEY=` to `.env` (free tier: console.deepgram.com)
- `python -m audio --probe` to verify capture, then `python -m audio --transcribe` for end-to-end STT smoke test

---

## Slash commands

| Command | Effect |
|---|---|
| `/mode <name>` | apply preset: `cloud_fast` (Haiku+Sonnet), `claude_only`, `hybrid` (local+cloud), `local_only` |
| `/route` | show the full routing table |
| `/route <type>` | open a dropdown to pick the model for one question type |
| `/route <type> <model>` | set directly: e.g. `/route case claude-opus-4-7` |
| `/route all <model>` | set every type to one model |
| `/configure` | walk through all 8 types interactively |
| `/audit` | audit your prep stories against the most-recent resume (~$0.50, ~60s) |
| `/refine` | critique and regenerate the last response |
| `/listen [device]` | start STT capture (default: BlackHole 2ch). Spoken finals dispatch to mock or live-assist |
| `/stop` | stop STT capture |
| `/mock start [mix\|behavioral\|case\|intro] [n=5] [time=120]` | spoken mock interview round; needs `/listen` active |
| `/mock skip` / `/mock end` / `/mock review [name]` / `/mock progress [job]` | mock subcommands |
| `/narrate [N\|end]` | during mock: read the assist's ideal answer aloud, get a delivery score (coverage/pacing/polish) |
| `/session save [name]` / `/session load <name>` / `/session list` | save and replay practice sessions |
| `/key` | set or replace your Anthropic API key |
| `/status` | mode + routing table + corpus + index size |
| `/help` | list commands |

---

## File naming conventions (matters for retrieval)

The retrieval system uses filename patterns to classify chunks. Use these prefixes so the right files surface for the right questions:

| Filename pattern | Classified as | Used for |
|---|---|---|
| `story_*.md`, `resume_*.md`, `interview_prep_*.md`, `*_brief.md`, `*_mock_interview*.md` | **story** | Behavioral retrieval (filtered to story-kind only) |
| `*_question_bank.md`, `*_behavioral_patterns.md` | question_bank | Reference only — excluded from behavioral retrieval |
| `*_framework*.md`, `*_playbook*.md` | framework | General reference |
| Everything else in `prep/` | reference | Available to all retrieval |

---

## Project structure

```
interview-assist/
├─ tui.py                # Textual multi-pane TUI (recommended entry point)
├─ agent.py              # routing, slash commands, classify/answer pipeline, audit/refine
├─ audio.py              # AudioCapture (PortAudio) + DeepgramStream (Phase 1)
├─ mock.py               # MockState, generate_questions, grade, rollup, grade_narration
├─ local.py              # Ollama integration, embedding index, retrieval
├─ prompts.py            # system prompts per question type, mock prompts
├─ requirements.txt
├─ .env.example          # template; real .env is gitignored
├─ .gitignore            # blocks prep/, cache/, .env
├─ frameworks/           # generic frameworks (STAR, GTM, market sizing, etc.)
├─ references/           # curated PMM/PM interview intel (question banks, AI/dev
│                        # platform playbooks, pricing, company intel)
├─ examples/             # templates a new user copies into prep/
├─ prep/                 # YOUR data. gitignored. never published.
├─ cache/                # embedding cache, settings, sessions, audit reports. gitignored.
├─ PHASE_1_PLAN.md       # audio capture + streaming STT design doc
├─ PHASE_MOCK_PLAN.md    # spoken mock interview design doc
└─ README.md
```

---

## Privacy

- `prep/` is gitignored. Your stories, resumes, real metrics never leave your machine.
- API key in `.env` is gitignored.
- Embeddings cached locally in `cache/embeddings.npz` — never sent anywhere except Ollama (which runs on your machine).
- Claude API calls send your question + retrieved chunks (or full corpus when caching) to Anthropic's API per their privacy policy.

---

## Cost estimate

Prices in $/MTok (million tokens) as of 2026: Haiku 4.5 — $1 in / $5 out / $0.10 cache hit · Sonnet 4.6 — $3 / $15 / $0.30 · Opus 4.7 — $5 / $25 / $0.50 (note: Opus 4.7 uses a new tokenizer that can consume ~35% more tokens for the same text).

- Behavioral via Haiku 4.5 with prompt caching: ~$0.001 per question
- Case via Sonnet 4.6 with caching: ~$0.025 per question
- Hardest reasoning via Opus 4.7 with caching: ~$0.05–$0.08 per question (Opus 4.7 was repriced to ~2× Sonnet, down from ~5× — `/route case claude-opus-4-7` is now affordable)
- `/audit` (full corpus, Sonnet): ~$0.50 per audit
- Local via Ollama: $0
- A 60-min mock interview practice session in `cloud_fast` mode: typically <$1; routing the harder types to Opus 4.7 lifts that to ~$2–$3

---

## Roadmap

- [x] **Phase 0** — typed-input CLI, per-type routing, retrieval, audit, refine
- [x] **Phase 0.5** — Textual TUI (status bar, q-log sidebar, model/job/round modals, transcript band)
- [x] **Phase 1** — audio capture (BlackHole) + Deepgram streaming STT, `/listen`/`/stop`, live transcript band, cost meter (pending live-Zoom dry run)
- [x] **Phase Mock** — spoken mock interviews with Sonnet grading, `/narrate` self-eval (coverage/pacing/polish), `/mock review`/`progress`
- [ ] **Phase 2** — auto question detection (silence + diarization triggers)
- [ ] **Phase 3** — floating overlay UI (Tauri or SwiftUI)
- [ ] **Phase 4** — hotkeys, hide-from-screenshare, conversation history scrollback

---

## Ethics note

Designed for **practice, prep, and post-interview review** — not for live deception. Recording interviews without consent is illegal in many jurisdictions (CA, FL, WA, etc. require two-party consent). Use this tool to make yourself more prepared, not to fake competence. Many companies consider live in-interview AI assistance a violation of their interview process; how you use this is on you.

---

## License

MIT — see LICENSE file. Use it, fork it, share it.

---

## Contributing

PRs welcome — especially for:
- Phase 1 audio capture (BlackHole / ScreenCaptureKit / Deepgram integration)
- Better local-model prompts (Phi-4, Llama 3.3, smaller distilled reasoning models)
- Additional frameworks in `frameworks/` (engineering leadership, consulting cases, founder interviews)
- New `examples/` templates for non-PM/PMM tracks

Just don't commit `prep/` content — that's your private data, by design.
