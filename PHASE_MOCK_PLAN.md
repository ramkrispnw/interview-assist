# Phase Mock — Spoken interview practice

> AI flips role: it asks questions, the user **speaks** their answer (Deepgram STT), AI grades the transcript and reveals what the assist would have said. Typed mock was considered and rejected — it's a weaker simulation. Mock therefore depends on Phase 1 (audio capture).

## Final output — what each phase unlocks

| | v1 — spoken mock | v2 — timer pressure | v3 — review tools |
|---|---|---|---|
| **What it feels like** | "/mock start" → 5 questions, you speak each answer aloud, Deepgram transcribes, AI grades and shows the ideal answer, end-of-session rollup | adds visible countdown per question; soft pressure but no force-advance | "/mock review apollo" replays a past mock Q-by-Q; "/mock progress" shows score-over-time across sessions |
| **Latency cap** | < 1.5s grade after end-of-utterance | unchanged | instant (offline) |
| **Cost cap** | ~$0.32 per 5-Q mock (incl. STT) | unchanged | $0 |
| **Effort** | ½ day, **after Phase 1 ships** | ½ day | ½ day |

> **Note on effort.** The bulk of the mock work is already in this codebase, dormant until Phase 1's transcript event lands: `mock.py`, three `MOCK_*` prompt templates, the full `/mock start/skip/end/review/progress` slash command tree, status bar mock segment with timer, session save/load with `mode: "mock"` metadata. v1 is just ~30 lines of glue between Phase 1's STT-final handler and the existing `_mock_submit_answer` entry point.

---

## Cross-phase architecture

```
                              ┌─────────────────────────────────────────┐
                              │  App.mock: MockState                    │
                              │  ─────────────────────────              │
                              │  active: bool                           │
                              │  questions: list[str]                   │
                              │  answers: list[Answer]                  │
                              │  current_index: int                     │
                              │  per_q_seconds: int | None  ← v2        │
                              │  mode: "spoken"                         │
                              └─────────────────────────────────────────┘
                                            │
              ┌─────────────────────────────┼─────────────────────────────┐
              │                             │                             │
              ▼                             ▼                             ▼
   ┌──────────────────┐         ┌──────────────────────┐      ┌──────────────────┐
   │ generate_qs()    │         │ grade_answer()       │      │ rollup()         │
   │ Sonnet · 1 call  │         │ Sonnet · per Q       │      │ Sonnet · 1 call  │
   │ → list[str]      │         │ → {score, fb}        │      │ → markdown       │
   └──────────────────┘         └──────────────────────┘      └──────────────────┘
            ▲                             ▲                             ▲
            │                             │                             │
   /mock start            STT final-transcript event            /mock end (or N reached)
                                    ▲
                                    │
                          Phase 1's audio.py
                          (BlackHole → Deepgram WS → final)
```

---

## v1 — Spoken mock (½ day, after Phase 1)

### M1.1 — Wire Deepgram final-transcript to mock dispatch

When `/mock start` is run AND `/listen` is active:
- set `mock.mode = "spoken"`
- Phase 1's transcript-final handler checks `app.mock.active`:
  - **active and not done** → call `_mock_submit_answer(transcript)` — the same handler the typed path would have used; everything downstream (grading, ideal reveal, advance, rollup) already works
  - **otherwise** → existing Phase 1 behavior (dispatch as a question)
- Q stays pinned in the main pane; transcript band shows live partial below the input
- Filler words and minor mishearings preserved verbatim in `Answer.user_answer`

### M1.2 — Grading-prompt branch

`MOCK_GRADE_PROMPT` (already in `prompts.py`) has the conditional:
- *"This is a Deepgram STT transcript — be lenient on minor mishearing and filler words ('um','uh','so'). Score pacing if relevant."*

v1 just turns it on by setting `mode="spoken"` when `/listen` is active.

### M1.3 — End-of-utterance trigger tuning

- Phase 1 default for typed-question dispatch: `endpointing=300ms`, `utterance_end_ms=1000`
- Mock answers are longer thoughts; while `mock.active` and `mock.mode == "spoken"`, bump to `utterance_end_ms=1500` so single sentences with brief pauses don't auto-fire
- Restore default when mock ends

### M1.4 — Mic-off between questions

- `audio.py.AudioCapture` exposes `pause()`/`resume()` (built in Phase 1)
- Mock pauses capture during grading and ideal-streaming, resumes when the next Q renders
- STT cost only accrues during answers — meaningful for 30-min sessions
- Cost meter in status bar (already from Phase 1) reflects actual spend

### M1.5 — `/narrate` self-eval loop ✅ shipped with M3

After a Q is graded and the ideal answer is revealed, the user can drill **delivery** separately from content:

```
/narrate          # narrate the most recent question
/narrate 3        # narrate question 3 (any past Q in this mock)
/narrate end      # exit narration mode
```

When in narrate mode, the next STT final from `/listen` is graded against the ideal target rather than the original question. Three sub-scores plus a holistic:

| Dimension | What it measures |
|---|---|
| **Coverage** | Did the narration hit the key beats — story title, metrics, S/T/A/R structure for behavioral, framework moves for case? Missing a key metric drops 2pts. |
| **Pacing** | Within ±20% of target time (target ≈ ideal_length / 17 chars-per-sec spoken)? |
| **Polish** | Filler-word rate (um/uh/so/like), restarts, mid-sentence corrections |

Multiple narration attempts are saved per Answer (`Answer.narrations: list[NarrationAttempt]`), so users can iterate on a single story across attempts and watch coverage/pacing/polish climb. Saved with the rest of the mock session — `/session load` restores narration history.

**Why this matters:** the basic mock loop measures whether you picked the right story and structured it well. Narration measures whether you can *deliver* even the ideal answer at interview pace. They're different skills, and the second is often the bottleneck for senior candidates whose content is already solid.

---

## v2 — Timer pressure (½ day)

### M2.1 — Time accounting + status segment

- `MockState.per_q_seconds: int | None` — `/mock start ... time=120` sets it; absence = no timer
- `App.mock_time_remaining: reactive[float]` — already wired; decremented by `set_interval(1.0, ...)` while a question is active
- Status bar `🧠 mock 3/5 · ⏱ 1:42` segment — already wired with color thresholds (yellow at 30s, red at 10s)
- `Answer.seconds_taken` populated regardless of timer (telemetry)

### M2.2 — Soft pressure rules

- **Do not auto-advance** at zero. Display "**TIME**" next to countdown, keep capture open. The user opted into pressure; finishing the thought is fine.
- The grader is told the time spent and the budget — pacing note already in `MOCK_GRADE_PROMPT`: *"Factor pacing in (don't dock more than 1pt for overrun)."*
- Default per-qtype budgets in `mock.DEFAULT_TIME_BUDGETS`: behavioral/intro = 120s, case = 480s, others = 240s.

---

## v3 — Review tools (½ day)

### M3.1 — `/mock review` (¼ day) — **already shipped, dormant**

- `/mock review` lists saved mocks
- `/mock review <name>` walks Q-by-Q in read-only mode. Empty Enter advances; `/mock end` exits
- Reuses main-pane rendering — no new API calls; ideal is saved in the session JSON

### M3.2 — `/mock progress` (¼ day) — **already shipped, dormant**

- Scans `cache/sessions/mock-*.json`, optionally filtered by job slug
- Shows score-over-time table + trend arrow
- Top-weakness column uses keyword frequency in feedback bullets across answers

---

## What's already built (front-loaded in this branch)

| Component | File | Status |
|---|---|---|
| `MockState` + `Answer` data model | `mock.py` | ✅ ready |
| `generate_questions(job_text, mix, n, avoid)` | `mock.py` | ✅ ready |
| `grade(...)` with spoken-mode branch | `mock.py` | ✅ ready |
| `rollup(...)` synthesis | `mock.py` | ✅ ready |
| `MOCK_QGEN_PROMPT`, `MOCK_GRADE_PROMPT`, `MOCK_ROLLUP_PROMPT` | `prompts.py` | ✅ ready |
| `/mock start \| skip \| end \| review \| progress` slash commands | `tui.py` | ✅ ready |
| Status bar mock segment with timer reactive | `tui.py` | ✅ ready |
| Session save/load with `mode: "mock"` metadata | `tui.py` | ✅ ready |
| `_mock_submit_answer()` — graded-answer entry point | `tui.py` | ✅ ready (awaiting STT caller) |
| `_listen_is_available()` gate on `/mock start` | `tui.py` | ✅ ready (currently always False) |
| Time-budget defaults per qtype | `mock.py` | ✅ ready |
| **STT final-transcript → mock dispatch wiring** | `audio.py` (Phase 1) | ⏳ pending Phase 1 |
| **Pause/resume on mic between Qs** | `audio.py` (Phase 1) | ⏳ pending Phase 1 |

When Phase 1 lands, the entire integration is: in Phase 1's transcript-final handler, branch on `app.mock.active` and call `app._mock_submit_answer(transcript)` instead of dispatching as a fresh question.

---

## Risks

| Risk | Mitigation |
|---|---|
| Question generator produces near-duplicates across runs | `_recent_mock_questions()` already passes last 20 mock Qs as an avoid-list to the generator |
| Grader is too easy / too harsh | Log all `(qtype, score)` pairs; user can recalibrate later if scores drift uniformly |
| Spoken mock conflates "slow speaker" with "thinking" | Don't fail long pauses; surface them in feedback as "you paused 8s before the metric — practice that anchor" |
| User's own mic getting transcribed as the interviewer's question | Phase 1 captures BlackHole only (system audio), not the user's mic — this is **architecturally impossible** |
| Mocking with very thin corpus produces meaningless ideal answers | `/mock start` refuses if `find_story_files()` < 3 — points user to `/audit` first |

---

## Cost rollup (5-Q spoken mock)

| Item | Calls | $ |
|---|---|---|
| Question generation | 1 (Sonnet) | $0.025 |
| Grading | 5 (Sonnet) | $0.10 |
| Ideal answer | 5 (existing pipeline; mostly Haiku) | $0.05 |
| Rollup | 1 (Sonnet) | $0.025 |
| Deepgram STT (~5 min audible across 5 answers) | — | ~$0.022 |
| **Total** | **12 LLM + STT** | **~$0.22** |

A user running 1 mock per day for 30 days: ~$6.50. Cheaper than one in-person coaching session.

---

## Open decisions

1. **Reveal-ideal default** — show after grading by default, hide behind a key press, or never show? Default in current code: show.
2. **Mock entries in q-log sidebar** — currently appear with `mock: True` flag (no icon yet). Add a 🧠 icon parallel to 🎙 for spoken-source typed-time entries from Phase 1? Default: yes, when Phase 1 ships.
3. **Strict mode** — locks main pane between Q and submit so user can't peek at scrollback. Default: off; revisit if cheating becomes a concern.
4. **Multi-question rounds vs single-Q on demand** — currently `/mock start [n]` runs N questions. Keep, or also expose `/mock-q` for one-off practice? Default: N-question rounds only; one-offs are just regular `/` typed questions in non-mock mode.
