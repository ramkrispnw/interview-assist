# Phase 1 — Live audio capture + streaming STT

> **Phase 0.5 prerequisite — TUI ships first.**
> A Textual TUI replaces the `rich.Live` CLI before this plan begins. Phase 1 is no longer "rewrite the main loop to poll stdin + queue" — it's "wire a transcript queue into widgets that already exist." The TUI reserves four slots that Phase 1 fills:
>
> | Slot | Pre-audio (Phase 0.5) | Post-audio (Phase 1) |
> |---|---|---|
> | Status bar segment | `cloud_fast · session $0.04` | adds `🎙 0:42 · STT $0.003` |
> | Q-log sidebar entries | typed-only | adds 🎙 icon for spoken-source items |
> | Live transcript band (above input) | hidden | partial transcript renders here, replaces in place on finals |
> | Modal pickers | model selector, device selector | `/listen` device picker reuses the Textual `Select` modal pattern |
>
> Wherever this plan refers to "the main loop" or `input("> ")` edits, read it as "the Textual `App` event handlers in `tui.py`." Milestone 3 is updated below to reflect this.

## Final output — what it feels like to use

After Phase 1 ships, a session looks like this:

```
> /listen
🎙  listening — BlackHole 2ch · Deepgram nova-3 · 0m00s · $0.00
   "so tell me about a time when you had to..."     ← live partial, updates in place
─────────────────────────────────────────────────────────
[behavioral → HAIKU]   ← fires automatically after 300ms of speaker silence

**S** — At Cruise, post-IPO-pause...                ← existing pipeline streams the answer
...
─────────────────────────────────────────────────────────
🎙  listening · 1m12s · $0.005
   "ok and how would you have measured..."          ← next question, no typing
```

The user never types during the interview. They `/listen` once at the start and `/stop` at the end. Typed questions still work in parallel (e.g. they want to ask a clarifier the assist never heard). All existing slash commands, routing, retrieval, and refine still work — Phase 1 is purely an **input mode**, not a rewrite.

### Success criteria

- < 1.5s from interviewer finishing a sentence → answer streaming starts
- Captures interviewer audio only (no user-mic bleed, no need for diarization yet)
- Cost: ~$0.30/hour of Deepgram on top of existing per-question Claude cost
- Works on macOS 13+ with one driver install (BlackHole) and a known-good audio config
- Hard session cap (default 90min) to prevent runaway STT spend
- `/listen` and `/stop` documented; `audio.py` has zero coupling to `agent.py` internals beyond a transcript queue

---

## Architecture

```
┌─────────────────┐   PCM 16kHz    ┌──────────────────┐   final transcript   ┌──────────────┐
│  sounddevice    ├───────────────▶│  Deepgram WS     ├─────────────────────▶│  queue.Queue │
│  (BlackHole in) │                │  (interim+final) │                      │              │
└─────────────────┘                └──────────────────┘                      └──────┬───────┘
        ▲                                                                            │
        │                                                                            ▼
   capture thread                                                          ┌──────────────────┐
                                                                           │   main loop in   │
                                                                           │   agent.py:      │
                                                                           │   - polls queue  │
                                                                           │   - polls stdin  │
                                                                           │   - runs classify│
                                                                           │     →answer      │
                                                                           └──────────────────┘
```

### Key decisions

| Decision            | Choice                                                                                                   | Why                                                                                                                                  |
| ------------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Capture device      | **BlackHole 2ch** + Multi-Output Device                                                                  | Zero-code on macOS, captures whatever Zoom plays, mic stays untouched (so user's voice never gets STT'd). SCK swap is Phase 2's job. |
| STT                 | **Deepgram nova-3 streaming**                                                                            | ~150ms latency, mature SDK, has `endpointing` + `interim_results`, $0.0043/min.                                                      |
| Audio lib           | **sounddevice** (PortAudio)                                                                              | Already standard in Python audio; clean callback API; works with BlackHole as input.                                                 |
| Concurrency         | Capture thread + STT thread + main thread, talking via `queue.Queue`                                     | No asyncio rewrite of `agent.py`. Threads are fine — STT websocket I/O isn't CPU bound.                                              |
| Endpointing trigger | Deepgram `endpointing=300ms`, `utterance_end_ms=1000`                                                    | Fires the question after the speaker pauses ~1s. Tunable per user.                                                                   |
| Interrupt rule      | If user types while a transcript is mid-stream, the typed question wins; pending transcript is discarded | Trust user intent over the STT.                                                                                                      |
| Self-talk filter    | None needed in Phase 1                                                                                   | BlackHole only captures system output, not mic. User's own voice physically can't enter the pipeline.                                |

---

## Implementation milestones

### Milestone 1 — capture & echo (½ day)

- Add `sounddevice`, `numpy` to `requirements.txt`
- New `audio.py` with `class AudioCapture` — picks an input device by name (default "BlackHole 2ch", overridable via `INTERVIEW_AUDIO_DEVICE` env var), runs a callback at 16kHz mono, pushes PCM frames to a `queue.Queue`
- CLI: `python -m audio --probe` lists available input devices and shows live RMS levels for 5s. Lets the user verify BlackHole is wired right before they trust it for an interview.

### Milestone 2 — Deepgram streaming (½ day)

- Add `deepgram-sdk` to `requirements.txt`; `DEEPGRAM_API_KEY` to `.env.example`
- New `class DeepgramStream` in `audio.py` — opens a websocket, accepts PCM frames, emits two event types: `partial(text)` and `final(text, confidence, started_at, ended_at)`
- Standalone test: `python -m audio --transcribe` listens for 30s, prints partials inline (overwriting line) and finals on new lines

### Milestone 3 — TUI integration (½ day, down from 1 day)

The TUI from Phase 0.5 already owns an async event loop, a status bar, a q-log, and a `Select` modal pattern. Phase 1 plugs into those rather than rewriting the input path.

- Add to `tui.py`:
  - `/listen [device_name]` slash command — starts the `AudioCapture` + `DeepgramStream` threads from `audio.py`, mounts the live-transcript band widget below the main pane, lights the `🎙 listening` segment in the status bar
  - `/stop` — stops capture cleanly, hides transcript band, freezes the listening segment
  - Final-transcript handler: a Textual `Message` posted from the STT thread; the handler appends a 🎙-icon entry to the q-log and dispatches through `classify`→`answer_*` exactly as if typed
  - Reactive `listening_seconds` + `cumulative_stt_cost` attributes on the `App`; the status bar binds to them so the cost meter ticks live
  - No `select.select` on stdin needed — Textual's event loop handles concurrent input + queue events natively

### Milestone 4 — guardrails & polish (½ day)

- Hard session cap: stops capture and warns when cumulative listen time hits configurable limit (default 90min); cap stored in `cache/settings.json` under `audio.session_cap_min`
- Transcript filtering before dispatch:
  - Drop finals with `confidence < 0.5`
  - Drop finals with < 3 words OR < 6 chars (filters "yeah", "uh huh", system dings)
  - Optional: log dropped finals to `cache/audio_session_<ts>.jsonl` for review
- If a final arrives while the previous answer is still streaming: queue it, dispatch when the answer completes (don't interrupt the rich Live render)
- Cost meter in the live panel: `f"${minutes * 0.0043:.3f}"`

### Milestone 5 — README + .env update (½ day)

- Add `DEEPGRAM_API_KEY=` to `.env.example` ✅ done
- Update `## Roadmap` to mark Phase 1 done
- **New README section: "Phase 1: live listening" — content drafted below, needs to land in README.md:**

#### The BlackHole-is-silent gotcha

If you set system output to BlackHole 2ch directly, the interviewer's audio goes ONLY into BlackHole and nothing reaches your speakers/headphones. You'd be deaf to the interviewer while the app transcribes them. **The fix is a Multi-Output Device** — a macOS feature that mirrors audio to two destinations simultaneously. You set system output to this virtual device, and macOS sends every sample to BOTH BlackHole *and* your real headphones. The app captures from BlackHole; you hear via headphones.

#### Setup (one-time, ~2 minutes)

1. Open **Audio MIDI Setup** (Applications → Utilities, or `open -a "Audio MIDI Setup"`)
2. Bottom-left **+** button → **Create Multi-Output Device**
3. Right pane: tick **both** BlackHole 2ch and your real output (AirPods Pro / built-in speakers / external speakers)
4. Tick **Drift Correction** on your real output (NOT on BlackHole) — keeps streams sample-accurate
5. Optional: right-click the new device → "Use This Device For Sound Output", or set it in System Settings → Sound → Output when starting the interview

```
┌─ Multi-Output Device ────────────────┐
│  ☑ AirPods Pro       [Drift ☑]       │  ← you hear this
│  ☑ BlackHole 2ch     [Drift ☐]       │  ← app captures from here (master)
└──────────────────────────────────────┘
```

#### During a live interview

- System output → Multi-Output Device
- Zoom/Meet plays interviewer's voice → multi-out splits to both BlackHole + AirPods
- App `/listen "BlackHole 2ch"` captures the interviewer
- You hear them in AirPods normally
- Your mic stays untouched — Zoom uses it for outgoing audio but it never enters the app's pipeline

#### After the interview

Switch system output back to AirPods directly. The Multi-Output Device persists for next time.

#### Sanity check

Set system output to Multi-Output, play a YouTube video, override the default device to BlackHole, run probe:

```bash
INTERVIEW_AUDIO_DEVICE="BlackHole 2ch" .venv/bin/python -m audio --probe
```

You should hear the YouTube video AND see the RMS bar move. If the bar moves but you don't hear audio, you forgot to tick your real output in the Multi-Output config. If you hear audio but RMS is 0, you forgot to tick BlackHole.

#### Troubleshooting

- **`coreaudiod` doesn't see BlackHole after install** → `sudo killall coreaudiod` (auto-respawns and re-scans `/Library/Audio/Plug-Ins/HAL/`). No reboot needed.
- **macOS Sequoia silently blocks the driver** → System Settings → Privacy & Security → scroll for "System Extension Blocked" or "Allow software from … was blocked"
- **System default input is wrong device** → System Settings → Sound → Input, or set `INTERVIEW_AUDIO_DEVICE="…"` env var to override at the app level

#### Mock vs live-assist defaults

- **Mock practice** (you speak answers): default input device = whatever you have selected in System Settings → Sound → Input. Usually a mic (AirPods, USB mic, etc.). `/listen` picks this up automatically — no env var needed.
- **Live-assist during a real Zoom interview** (the interviewer speaks): you want BlackHole. Either `/listen "BlackHole 2ch"` explicitly, or `INTERVIEW_AUDIO_DEVICE="BlackHole 2ch" python tui.py` for the session.

### Milestone 6 — real-world dry run (½ day, hard to plan exactly)

- 30-min mock with someone over Zoom — measure end-to-end latency, false-positive rate, transcript accuracy on PMM jargon (acronyms, company names from corpus)
- If accuracy is bad on proper nouns: add Deepgram's `keywords` parameter populated from your corpus's company/product mentions (FeedHub, Cruise, ZS, etc.)

**Total: ~3.5 days of focused work.**

---

## Risks and mitigations

| Risk                                                                                           | Mitigation                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Deepgram websocket dies mid-interview                                                          | Auto-reconnect with last 2s of audio replayed; on second failure, fall back to "manual mode" and tell the user to type                                                            |
| BlackHole misconfigured (user hears no audio because they routed output only to BlackHole)     | `/listen` first runs a 2s level check; if RMS is zero on BlackHole, refuse to start and link to the Multi-Output Device docs                                                      |
| User's Zoom is set to "original sound off" → compressed audio hurts STT accuracy on rare words | Document "turn on Original Sound" in setup; populate `keywords` from corpus to bias decoding                                                                                      |
| False positives from podcast/Slack notification dings during interview                         | Confidence + word-count filter (Milestone 4); user can `/stop` and `/listen` to recover                                                                                           |
| Latency creep from running classify+retrieve+answer serially                                   | Already fast (Haiku ~400ms TTFT); no change needed in Phase 1. If it bites, classify can run on the *partial* transcript while the final is still settling — but defer to Phase 2 |
| User's own mic getting transcribed                                                             | Architecturally impossible with BlackHole-only capture; document this clearly so user doesn't try to "improve" by adding mic input                                                |

---

## Out of scope for Phase 1 (explicitly Phase 2+)

- Per-speaker diarization (interviewer vs panel members) — needs SCK or a separate mic-input channel and Deepgram diarization
- Auto question detection beyond endpointing (e.g., "is this actually a question or just the interviewer thinking out loud") — Phase 2 with a Haiku gating call
- Floating overlay UI / hide-from-screenshare — Phase 3
- ScreenCaptureKit per-app capture — Phase 2 when diarization makes the pain worth the engineering

---

## Open questions before coding starts

1. **STT provider**: stick with Deepgram, or do you have an AssemblyAI/Speechmatics preference?
2. **Hotkey to "force send"**: do you want a `Cmd+Enter`-style global hotkey to force-fire the current partial transcript even before endpointing triggers? Useful when the interviewer's pause is short. Adds ~200 lines (pyobjc global hotkeys) — yes/no/later?
3. **Listening default**: should `/listen` auto-engage on startup if `--listen` is passed as a CLI flag, or always require a manual command in-session?
