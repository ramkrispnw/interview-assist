"""Textual TUI for interview-assist (Phase 0.5).

Multi-pane app wrapping agent.py's pipeline:
  ┌─ status bar ───────────────────────────────────────────────────┐
  │ main answer pane                          │ q-log sidebar      │
  │                                            │ ─── job ────       │
  │                                            │ ─── routes ───     │
  │ transcript band (hidden until Phase 1)                          │
  │ input ──────────────────────────────────────────────────────────┘

Run: python tui.py    (or python agent.py for the legacy CLI)
"""
from __future__ import annotations

import json
import os
import re
import time
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator, Optional

from textual import work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.reactive import reactive
from textual.screen import ModalScreen
from textual.widgets import (
    Collapsible,
    Footer,
    Input,
    Label,
    ListItem,
    ListView,
    Markdown,
    Select,
    Static,
)

import agent
import local as local_mod
import mock as mock_mod
import audio as audio_mod


# ─── helpers ────────────────────────────────────────────────────────────

AUTOSAVE_NAME = "_autosave"


def _sessions_dir() -> Path:
    return agent.ROOT / "cache" / "sessions"


def _session_path(name: str) -> Path:
    return _sessions_dir() / f"{name}.json"


def _slug(s: str) -> str:
    """Filesystem-safe session name from a job label or arbitrary input."""
    s = re.sub(r"[^\w\s-]", "", s.lower())
    s = re.sub(r"[\s_-]+", "-", s).strip("-")
    return s[:50] or "session"


def short_model(model: str) -> str:
    if "haiku" in model:
        return "Haiku"
    if "sonnet" in model:
        return "Sonnet"
    if "opus" in model:
        return "Opus"
    return model.split(":")[0][:10]


def fmt_money(x: float) -> str:
    if x < 0.01:
        return f"${x:.4f}"
    return f"${x:.3f}"


def estimate_cost(qtype: str, model: str, output_tokens: int = 800) -> float:
    """Rough per-question cost estimate. Cache reads dominate; this is a heuristic
    only — the status bar shows it as 'session ~$' to convey the approximation."""
    if agent.is_local_model(model):
        return 0.0
    # Rough tokens for this app: ~50K cached corpus + small output
    cached_in = 50_000
    if "haiku" in model:
        cache_read_per_m = 0.10
        out_per_m = 5.0
    elif "opus" in model:
        cache_read_per_m = 0.50
        out_per_m = 25.0
    else:  # sonnet / default
        cache_read_per_m = 0.30
        out_per_m = 15.0
    return (cached_in / 1_000_000) * cache_read_per_m + (output_tokens / 1_000_000) * out_per_m


# ─── widgets ────────────────────────────────────────────────────────────

class StatusBar(Static):
    """Top status bar: mode, route summary, last ttft, session cost, listening segment.

    The listening segment is hidden until Phase 1 mounts /listen. We keep it as a
    reactive attribute now so the bar's render path doesn't change later."""

    mode: reactive[str] = reactive("cloud_fast")
    route_summary: reactive[str] = reactive("")
    last_ttft: reactive[float | None] = reactive(None)
    session_cost: reactive[float] = reactive(0.0)
    listening: reactive[str] = reactive("")  # filled by Phase 1
    streaming_label: reactive[str] = reactive("")
    mock_progress: reactive[str] = reactive("")  # e.g. "3/5"
    mock_time_remaining: reactive[float | None] = reactive(None)  # v2: countdown

    def render(self) -> str:
        bits = [f"[b]{self.mode}[/b]"]
        if self.route_summary:
            bits.append(self.route_summary)
        if self.streaming_label:
            bits.append(f"[yellow]{self.streaming_label}[/yellow]")
        elif self.last_ttft is not None:
            bits.append(f"ttft {self.last_ttft:.2f}s")
        bits.append(f"session ~{fmt_money(self.session_cost)}")
        if self.mock_progress:
            seg = f"🧠 mock {self.mock_progress}"
            if self.mock_time_remaining is not None:
                t = max(0, int(self.mock_time_remaining))
                clock = f"{t // 60}:{t % 60:02d}"
                color = "red" if t <= 10 else ("yellow" if t <= 30 else "white")
                seg += f" · ⏱ [{color}]{clock}[/{color}]"
            bits.append(seg)
        if self.listening:
            bits.append(f"[green]🎙 {self.listening}[/green]")
        return " · ".join(bits)


class QLogSidebar(Vertical):
    """Recent questions, click any entry to reload its answer into the main pane."""

    def compose(self) -> ComposeResult:
        yield Label("[b]RECENT[/b]", id="qlog-title")
        yield ListView(id="qlog-list")


class JobPanel(Vertical):
    """Current /job context. Read-only; toggle expansion with `j`."""

    expanded: reactive[bool] = reactive(False)

    def compose(self) -> ComposeResult:
        yield Label("[b]JOB[/b]", id="job-title")
        yield Static("(no job context — /job set)", id="job-body")

    def refresh_from_disk(self) -> None:
        body = self.query_one("#job-body", Static)
        job = agent.get_job_context()
        if not job:
            body.update("[dim](no job context — /job set)[/dim]")
            return
        rounds_payload = agent.get_job_rounds()
        n_rounds = len(rounds_payload.get("rounds", [])) if rounds_payload else 0
        rounds_line = (
            f"\n[green]✓ {n_rounds} rounds[/green]"
            if n_rounds
            else "\n[dim](no rounds — /rounds research)[/dim]"
        )
        if self.expanded:
            body.update(f"[b]{job['label']}[/b]{rounds_line}\n\n{job['text'][:2000]}")
        else:
            snippet = job["text"][:200].replace("\n", " ")
            body.update(
                f"[b]{job['label']}[/b]{rounds_line}\n"
                f"[dim]{snippet}…[/dim] [dim](press j)[/dim]"
            )


class RoutesPanel(Vertical):
    """Current routing table. Reflects get_models() — refreshed on every change."""

    def compose(self) -> ComposeResult:
        yield Label("[b]ROUTES[/b]", id="routes-title")
        yield Static("", id="routes-body")

    def refresh_from_disk(self) -> None:
        body = self.query_one("#routes-body", Static)
        models = agent.get_models()
        lines = []
        for t in agent.QUESTION_TYPES:
            m = models[t]
            tag = "yellow" if agent.is_local_model(m) else "cyan"
            lines.append(f"[dim]{t:<14}[/dim] [{tag}]{short_model(m)}[/{tag}]")
        body.update("\n".join(lines))


class TranscriptBand(Static):
    """Live STT transcript band. Visible whenever /listen is active.

    Two states:
      - idle (no current partial): shows '🎙 LIVE — speak when ready' so the user
        knows the mic is hot before any audio arrives
      - speaking (partial set): shows the live transcript as Deepgram emits it"""

    partial: reactive[str] = reactive("")

    def render(self) -> str:
        if self.partial:
            return f"[bold green]🎙[/bold green] {self.partial}"
        return "[bold green]🎙 LIVE[/bold green] [dim]— mic is on, speak when ready[/dim]"


# ─── modals ─────────────────────────────────────────────────────────────

class ModelPickerModal(ModalScreen[Optional[str]]):
    """Pick a model for one question type. Result is the model name or None."""

    BINDINGS = [Binding("escape", "dismiss(None)", "cancel")]

    def __init__(self, qtype: str, current: str) -> None:
        super().__init__()
        self.qtype = qtype
        self.current = current

    def compose(self) -> ComposeResult:
        choices = agent.model_choices()
        options = [(label, name) for label, name in choices]
        with Vertical(id="modal-box"):
            yield Label(f"Pick model for [b]{self.qtype}[/b] (current: {self.current})")
            yield Select(options=options, value=self.current, id="model-select")
            yield Label("[dim]Enter to confirm · Esc to cancel[/dim]")

    def on_select_changed(self, event: Select.Changed) -> None:
        if event.value != Select.BLANK:
            self.dismiss(str(event.value))


class KeyInputModal(ModalScreen[Optional[str]]):
    """Capture an Anthropic API key. Returns the trimmed key or None if cancelled.
    Used both for first-run setup (no current key) and for /key replacement."""

    BINDINGS = [Binding("escape", "dismiss(None)", "cancel")]

    def __init__(self, current_masked: str = "") -> None:
        super().__init__()
        self.current_masked = current_masked

    def compose(self) -> ComposeResult:
        with Vertical(id="modal-box"):
            if self.current_masked:
                yield Label(f"Current key: [dim]{self.current_masked}[/dim]")
                yield Label("Replace with a new key:")
            else:
                yield Label("[b]Welcome — set your Anthropic API key[/b]")
                yield Label("[dim]Get one at console.anthropic.com/settings/keys[/dim]")
            yield Input(placeholder="sk-ant-...", password=True, id="key-input")
            yield Label("[dim]Enter to save · Esc to skip[/dim]")

    def on_mount(self) -> None:
        self.query_one("#key-input", Input).focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        self.dismiss(text if text else None)


class RoundPickerModal(ModalScreen[Optional[int]]):
    """Select which round to mock. Returns the round index or None on cancel."""

    BINDINGS = [Binding("escape", "dismiss(None)", "cancel")]

    def __init__(self, rounds: list) -> None:
        super().__init__()
        self.rounds = rounds

    def compose(self) -> ComposeResult:
        with Vertical(id="modal-box"):
            yield Label("[b]Pick a round to mock[/b]")
            options = []
            for i, r in enumerate(self.rounds):
                qmix = ", ".join(f"{k}:{v}" for k, v in r.get("qtype_mix", {}).items() if v)
                label = f"{i+1}. {r.get('name','?')} ({r.get('duration_min','?')}m · {qmix})"
                options.append((label, str(i)))
            yield Select(options=options, id="round-select")
            yield Label("[dim]Enter to confirm · Esc to cancel[/dim]")

    def on_select_changed(self, event: Select.Changed) -> None:
        if event.value != Select.BLANK:
            self.dismiss(int(event.value))


class RoundsInputModal(ModalScreen[Optional[str]]):
    """Capture pasted recruiter info OR a URL describing the interview process."""

    BINDINGS = [Binding("escape", "dismiss(None)", "cancel")]

    def compose(self) -> ComposeResult:
        with Vertical(id="modal-box"):
            yield Label("[b]Paste recruiter info or URL[/b]")
            yield Label("[dim](e.g. recruiter email about the loop, or a glassdoor / blind URL)[/dim]")
            yield Input(placeholder="paste text or URL — Enter to save", id="rounds-input")
            yield Label("[dim]Enter to save · Esc to cancel[/dim]")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        self.dismiss(text if text else None)


class JobInputModal(ModalScreen[Optional[str]]):
    """Capture a job-posting URL or full JD text. Returns the raw text or None."""

    BINDINGS = [Binding("escape", "dismiss(None)", "cancel")]

    def compose(self) -> ComposeResult:
        with Vertical(id="modal-box"):
            yield Label("[b]Paste job URL or full JD text[/b]")
            yield Input(placeholder="https://… or paste text", id="job-input")
            yield Label("[dim]Enter to save · Esc to cancel[/dim]")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        self.dismiss(text if text else None)


# ─── main app ───────────────────────────────────────────────────────────

class InterviewAssistApp(App):
    """Phase 0.5 TUI. Wraps agent.py's pipeline behind a stable layout."""

    CSS = """
    StatusBar {
        height: 1;
        padding: 0 1;
        background: $boost;
    }
    #body {
        height: 1fr;
    }
    #main {
        width: 2fr;
        padding: 0 1;
        border-right: solid $primary;
    }
    #main-md {
        height: auto;
    }
    #peek {
        margin: 1 0 0 0;
    }
    #peek.-hidden {
        display: none;
    }
    #peek-body {
        height: auto;
        padding: 0 1;
    }
    #sidebar {
        width: 1fr;
        padding: 0 1;
    }
    QLogSidebar {
        height: 50%;
        border-bottom: solid $primary;
    }
    #qlog-list {
        height: 1fr;
    }
    JobPanel {
        height: 25%;
        border-bottom: solid $primary;
    }
    RoutesPanel {
        height: 25%;
    }
    TranscriptBand {
        dock: bottom;
        height: 2;
        padding: 0 1;
        background: $accent-darken-2;
    }
    TranscriptBand.-hidden {
        display: none;
    }
    #input {
        dock: bottom;
    }
    #modal-box {
        align: center middle;
        background: $panel;
        padding: 1 2;
        border: round $primary;
        width: 80;
        height: auto;
    }
    .narrow #sidebar {
        display: none;
    }
    """

    BINDINGS = [
        Binding("ctrl+c", "quit", "quit", priority=True),
        Binding("ctrl+l", "toggle_sidebar", "toggle sidebar"),
        Binding("j", "toggle_job", "expand job"),
        Binding("p", "toggle_peek", "toggle peek"),
    ]

    SLASH_COMMANDS = (
        "/mode", "/route", "/configure", "/audit", "/refine",
        "/job", "/rounds", "/key", "/session", "/mock", "/listen", "/stop",
        "/narrate", "/peek", "/manifest", "/status", "/clear", "/help", "/quit",
    )

    session_cost: reactive[float] = reactive(0.0)

    def __init__(self) -> None:
        super().__init__()
        self.corpus: str = ""
        self.chunks: list[dict] = []
        self.embeddings = None
        self.q_log: deque[dict[str, Any]] = deque(maxlen=50)
        self._streaming_buffer = ""
        self.mock = mock_mod.MockState()
        self._mock_q_started_at: Optional[float] = None
        self._mock_timer_handle = None
        self._mock_review_state: dict = {}  # {name, index, data} for /mock review
        # M3 audio state
        self._audio_capture: Optional[audio_mod.AudioCapture] = None
        self._dg_stream: Optional[audio_mod.DeepgramStream] = None
        self._listen_started_at: Optional[float] = None
        self._listen_timer_handle = None
        self._narrate_started_at: Optional[float] = None
        # Cached ideals — populated when a mock Q renders, consumed by grader + /peek
        self._pending_ideals: dict = {}

    # ─── lifecycle ──────────────────────────────────────────────────────

    def compose(self) -> ComposeResult:
        yield StatusBar(id="status")
        with Horizontal(id="body"):
            with VerticalScroll(id="main"):
                yield Markdown("", id="main-md")
                with Collapsible(title="Peek", collapsed=True, id="peek"):
                    yield Markdown("", id="peek-body")
            with Vertical(id="sidebar"):
                yield QLogSidebar(id="qlog")
                yield JobPanel(id="job")
                yield RoutesPanel(id="routes")
        yield TranscriptBand(id="transcript", classes="-hidden")
        yield Input(placeholder="Type a question or /command — Enter to send", id="input")
        yield Footer()

    def on_mount(self) -> None:
        self._set_narrow_class()
        # Peek collapsible starts hidden; only visible during an active mock Q.
        self.query_one("#peek", Collapsible).add_class("-hidden")
        if not agent.has_anthropic_key():
            # Defer the rest of setup until the user enters a key (or skips).
            self.push_screen(KeyInputModal(), self._after_key_entry)
        else:
            self._post_key_setup()

    def _after_key_entry(self, key: Optional[str]) -> None:
        if not key:
            self.notify(
                "no key set — most features will fail. Use /key to set one later.",
                severity="warning",
                timeout=8,
            )
        else:
            if not key.startswith("sk-"):
                self.notify(
                    "key doesn't look right (should start with sk-) — saved anyway",
                    severity="warning",
                )
            agent.save_anthropic_key(key)
            self.notify("API key saved to .env")
        self._post_key_setup()

    def _post_key_setup(self) -> None:
        self._load_pipeline_state()
        self.refresh_status()
        self.query_one("#routes", RoutesPanel).refresh_from_disk()
        self.query_one("#job", JobPanel).refresh_from_disk()
        self.query_one("#main-md", Markdown).update(
            "# interview-assist\n"
            "Type a question, or `/help` for commands. `Ctrl+L` toggles the sidebar."
        )
        self.query_one(Input).focus()

    def _set_narrow_class(self) -> None:
        if self.size.width < 100:
            self.add_class("narrow")
        else:
            self.remove_class("narrow")

    def on_resize(self) -> None:
        self._set_narrow_class()

    def _load_pipeline_state(self) -> None:
        self.corpus = agent.load_corpus()
        if not self.corpus.strip():
            self.notify("No docs in prep/ or frameworks/ — drop files in and restart.", severity="warning")
        if agent.needs_local_index():
            self._build_index_async()

    @work(thread=True)
    def _build_index_async(self) -> None:
        try:
            chunks, emb = local_mod.build_index()
            self.call_from_thread(self._index_ready, chunks, emb)
        except Exception as e:
            self.call_from_thread(
                self.notify, f"local index failed ({e}); local routes will fall back to Sonnet",
                severity="warning",
            )

    def _index_ready(self, chunks: list[dict], emb) -> None:
        self.chunks = chunks
        self.embeddings = emb
        self.notify(f"local index ready ({len(chunks)} chunks)")

    # ─── status bar plumbing ────────────────────────────────────────────

    def refresh_status(
        self,
        ttft: float | None = None,
        streaming_label: str = "",
    ) -> None:
        bar = self.query_one("#status", StatusBar)
        bar.mode = agent.get_mode()
        models = agent.get_models()
        # compact: behavioral→Haiku · case→Sonnet
        bar.route_summary = (
            f"behav→{short_model(models['behavioral'])}"
            f" · case→{short_model(models['case'])}"
        )
        if ttft is not None:
            bar.last_ttft = ttft
        bar.streaming_label = streaming_label
        bar.session_cost = self.session_cost
        if self.mock.active:
            bar.mock_progress = f"{self.mock.current_index + 1}/{self.mock.total}"
        else:
            bar.mock_progress = ""
            bar.mock_time_remaining = None

    # ─── input handling ─────────────────────────────────────────────────

    def on_input_submitted(self, event: Input.Submitted) -> None:
        text = event.value.strip()
        event.input.value = ""
        if not text:
            # Empty Enter behaviors, in priority order:
            if self._mock_review_state:
                self._mock_review_advance(+1)
            elif self.mock.active and not self.mock.is_done and self._mock_just_graded():
                # graded a Q, current_index already advanced — show the next Q
                self._mock_render_question()
            return
        if text.startswith("/"):
            self._handle_slash(text)
        else:
            self._submit_question(text)

    def _mock_just_graded(self) -> bool:
        """True if we just finished grading a Q and the user hasn't seen the next Q yet.
        Detected by: number of completed answers >= current_index (so current_index points
        at an unanswered Q) AND we're not currently narrating."""
        return (
            len(self.mock.answers) >= self.mock.current_index
            and len(self.mock.answers) > 0
            and not self.mock.narrating
        )

    def on_input_changed(self, event: Input.Changed) -> None:
        # Lightweight slash-completion hint: show first match in placeholder.
        v = event.value
        if v.startswith("/") and " " not in v:
            matches = [c for c in self.SLASH_COMMANDS if c.startswith(v)]
            if matches and matches[0] != v:
                event.input.placeholder = f"{matches[0]} — Tab to complete"
            else:
                event.input.placeholder = "Type a question or /command — Enter to send"

    def on_key(self, event) -> None:
        if event.key == "tab":
            inp = self.query_one(Input)
            v = inp.value
            if v.startswith("/") and " " not in v:
                matches = [c for c in self.SLASH_COMMANDS if c.startswith(v)]
                if matches:
                    inp.value = matches[0] + " "
                    event.stop()

    # ─── slash commands ─────────────────────────────────────────────────

    def _handle_slash(self, text: str) -> None:
        parts = text[1:].strip().split()
        cmd = parts[0].lower() if parts else ""
        if cmd in ("quit", "q", "exit"):
            self.exit()
        elif cmd == "help":
            self._show_help()
        elif cmd == "status":
            self.refresh_status()
            self.notify(f"preset: {agent.get_mode()} · {len(self.chunks)} chunks indexed")
        elif cmd == "mode":
            self._cmd_mode(parts[1:])
        elif cmd in ("route", "routes"):
            self._cmd_route(parts[1:])
        elif cmd == "configure":
            self._cmd_configure()
        elif cmd == "job":
            self._cmd_job(parts[1:])
        elif cmd == "manifest":
            self._cmd_manifest(parts[1:])
        elif cmd == "audit":
            self._cmd_audit()
        elif cmd == "refine":
            self._cmd_refine()
        elif cmd == "clear":
            self._cmd_clear(parts[1:])
        elif cmd == "key":
            self._cmd_key()
        elif cmd == "session":
            self._cmd_session(parts[1:])
        elif cmd == "mock":
            self._cmd_mock(parts[1:])
        elif cmd == "listen":
            self._cmd_listen(parts[1:])
        elif cmd == "stop":
            self._cmd_stop()
        elif cmd == "narrate":
            self._cmd_narrate(parts[1:])
        elif cmd == "peek":
            self._cmd_peek()
        elif cmd == "rounds":
            self._cmd_rounds(parts[1:])
        else:
            self.notify(f"unknown command: /{cmd}", severity="warning")

    def _cmd_key(self) -> None:
        current = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if current:
            masked = f"{current[:7]}…{current[-4:]}" if len(current) > 12 else "(set)"
        else:
            masked = ""
        self.push_screen(KeyInputModal(current_masked=masked), self._after_key_entry)

    def _cmd_clear(self, args: list[str]) -> None:
        target = args[0].lower() if args else "qlog"
        if target in ("all", "both"):
            self.q_log.clear()
            self.session_cost = 0.0
            self._refresh_qlog()
            self.refresh_status()
            self.query_one("#main-md", Markdown).update("")
            self._autosave()
            self.notify("cleared q-log and main pane")
        elif target in ("main", "pane", "answer"):
            self.query_one("#main-md", Markdown).update("")
            self.notify("cleared main pane")
        else:  # default: just the q-log
            self.q_log.clear()
            self.session_cost = 0.0
            self._refresh_qlog()
            self.refresh_status()
            self._autosave()
            self.notify("cleared q-log")

    # ─── sessions ───────────────────────────────────────────────────────

    def _default_session_name(self) -> str:
        """Slug of the current job label, or a timestamped fallback."""
        job = agent.get_job_context()
        if job and job.get("label"):
            return _slug(job["label"])
        return f"session-{datetime.now().strftime('%Y-%m-%d-%H%M')}"

    def _build_session_dict(self, name: str) -> dict:
        job = agent.get_job_context() or {}
        return {
            "name": name,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "job_label": job.get("label", ""),
            "job_text": job.get("text", ""),
            "session_cost": float(self.session_cost),
            "entries": list(self.q_log),
        }

    def _save_session(self, name: str) -> Path:
        _sessions_dir().mkdir(parents=True, exist_ok=True)
        data = self._build_session_dict(name)
        path = _session_path(name)
        # Preserve created_at across overwrites so the timeline stays honest.
        if path.exists():
            try:
                existing = json.loads(path.read_text())
                if existing.get("created_at"):
                    data["created_at"] = existing["created_at"]
            except Exception:
                pass
        data["updated_at"] = datetime.now().isoformat(timespec="seconds")
        path.write_text(json.dumps(data, indent=2))
        return path

    def _load_session(self, name: str) -> bool:
        path = _session_path(name)
        if not path.exists():
            self.notify(f"no session named '{name}'", severity="warning")
            return False
        try:
            data = json.loads(path.read_text())
        except Exception as e:
            self.notify(f"failed to read session: {e}", severity="error")
            return False
        self.q_log.clear()
        for entry in data.get("entries", []):
            self.q_log.append(entry)
        self._refresh_qlog()
        label = data.get("job_label", "")
        text = data.get("job_text", "")
        if label and text:
            agent.save_job_context(label, text)
            self.query_one("#job", JobPanel).refresh_from_disk()
        self.session_cost = float(data.get("session_cost", 0.0))
        self.refresh_status()
        n = len(self.q_log)
        self.notify(f"loaded '{name}' — {n} {'entry' if n == 1 else 'entries'}")
        return True

    def _autosave(self) -> None:
        """Idempotent best-effort persistence. Failures are silent — autosave
        is a safety net, not a feature; never disrupt the UI on a write error."""
        try:
            self._save_session(AUTOSAVE_NAME)
        except Exception:
            pass

    def _cmd_session(self, args: list[str]) -> None:
        sub = args[0].lower() if args else "list"
        if sub == "list":
            self._session_list()
        elif sub == "save":
            name = args[1] if len(args) > 1 else self._default_session_name()
            try:
                path = self._save_session(name)
                self.notify(f"saved → {path.name}")
            except Exception as e:
                self.notify(f"save failed: {e}", severity="error")
        elif sub == "load":
            if len(args) < 2:
                self.notify("usage: /session load <name>", severity="warning")
                return
            self._load_session(args[1])
        elif sub == "new":
            self.q_log.clear()
            self.session_cost = 0.0
            self._refresh_qlog()
            self.refresh_status()
            self.query_one("#main-md", Markdown).update(
                "# new session\nClean slate. Job context preserved — `/job clear` to drop it."
            )
            self._autosave()
            self.notify("new session started")
        elif sub == "delete":
            if len(args) < 2:
                self.notify("usage: /session delete <name>", severity="warning")
                return
            p = _session_path(args[1])
            if p.exists():
                p.unlink()
                self.notify(f"deleted '{args[1]}'")
            else:
                self.notify(f"no session named '{args[1]}'", severity="warning")
        else:
            self.notify("usage: /session list|save|load|new|delete", severity="warning")

    def _session_list(self) -> None:
        _sessions_dir().mkdir(parents=True, exist_ok=True)
        files = sorted(
            _sessions_dir().glob("*.json"),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if not files:
            self.query_one("#main-md", Markdown).update(
                "# Saved sessions\n\n_(none yet — `/session save [name]` to create one)_"
            )
            return
        lines = ["# Saved sessions", ""]
        for f in files:
            try:
                data = json.loads(f.read_text())
            except Exception:
                lines.append(f"- `{f.stem}` _(unreadable)_")
                continue
            n = len(data.get("entries", []))
            job_label = data.get("job_label") or "_(no job context)_"
            updated = data.get("updated_at", "?")
            marker = " **[autosave]**" if f.stem == AUTOSAVE_NAME else ""
            lines.append(
                f"- **`{f.stem}`**{marker} — {n} {'entry' if n == 1 else 'entries'}"
                f" · {job_label} · _{updated}_"
            )
        lines.append("")
        lines.append("Load with `/session load <name>`. Delete with `/session delete <name>`.")
        self.query_one("#main-md", Markdown).update("\n".join(lines))

    # ─── mock interview ─────────────────────────────────────────────────

    def _listen_is_available(self) -> bool:
        """Phase 1 gate. Flips True once Milestone 2 (Deepgram streaming) ships.
        AudioCapture alone (Milestone 1) isn't enough — we need DeepgramStream too."""
        try:
            import importlib
            mod = importlib.import_module("audio")
            return hasattr(mod, "DeepgramStream")
        except ImportError:
            return False

    def _cmd_mock(self, args: list[str]) -> None:
        sub = args[0].lower() if args else ""
        if sub == "start":
            kwargs = self._parse_mock_args(args[1:])
            self._mock_start(**kwargs)
        elif sub == "skip":
            self._mock_skip()
        elif sub == "end":
            self._mock_end(early=True)
        elif sub == "review":
            name = args[1] if len(args) > 1 else None
            self._mock_review(name)
        elif sub == "progress":
            slug = args[1] if len(args) > 1 else None
            self._mock_progress(slug)
        else:
            self.notify(
                "usage: /mock start [mix|behavioral|case|intro] [n=5] [time=120] · skip · end · review · progress",
                severity="warning",
                timeout=8,
            )

    def _parse_mock_args(self, args: list[str]) -> dict:
        """Parse '/mock start mixed n=5 time=120' style args."""
        out = {"mix": "mixed", "n": 5, "time_per_q": None}
        for a in args:
            if "=" in a:
                k, v = a.split("=", 1)
                if k == "n":
                    try: out["n"] = max(1, min(20, int(v)))
                    except ValueError: pass
                elif k == "time":
                    try: out["time_per_q"] = max(0, int(v)) or None
                    except ValueError: pass
            elif a.lower() in ("mixed", "behavioral", "case", "intro"):
                out["mix"] = a.lower()
        return out

    def _mock_start(
        self, mix: str = "mixed", n: int = 5, time_per_q: Optional[int] = None,
        round_idx: Optional[int] = None,
    ) -> None:
        if self.mock.active:
            self.notify("a mock is already in progress — /mock end first", severity="warning")
            return
        # Spoken-only — gate on Phase 1's /listen being available.
        if not self._listen_is_available():
            self.query_one("#main-md", Markdown).update(
                "# /mock start — not available yet\n\n"
                "Mock interviews are **spoken-only** by design — typed mocks would be a weaker simulation. "
                "That requires audio capture (`/listen`), which is Phase 1.\n\n"
                "**Status:** the mock infrastructure (grading, rollup, review, progress) is already in place. "
                "Once Phase 1 ships (BlackHole + Deepgram streaming), `/mock start` will work end-to-end.\n\n"
                "See `PHASE_1_PLAN.md` and `PHASE_MOCK_PLAN.md` for the rollout. `/mock review` and "
                "`/mock progress` work today against any saved mocks."
            )
            return
        stories = agent.find_story_files()
        if len(stories) < 3:
            self.notify(
                f"only {len(stories)} story files in prep/ — add more before mocking, or /audit to review",
                severity="warning",
                timeout=10,
            )
            return
        job = agent.get_job_context()
        if not job:
            self.notify("no job context set — /job set for tailored questions", severity="warning")

        # If rounds exist for this job and no round picked yet, prompt to pick one.
        rounds_payload = agent.get_job_rounds()
        rounds = rounds_payload.get("rounds", []) if rounds_payload else []
        if rounds and round_idx is None:
            self.push_screen(
                RoundPickerModal(rounds),
                lambda chosen: self._after_round_picked(chosen, mix, n, time_per_q),
            )
            return

        # Resolve round-tailored params if a round was picked.
        round_info = None
        n_to_use = n
        if rounds and round_idx is not None and 0 <= round_idx < len(rounds):
            round_info = rounds[round_idx]
            round_n = sum(round_info.get("qtype_mix", {}).values())
            if round_n > 0:
                n_to_use = max(round_n, 3)

        label_for_log = (
            f" for **{round_info['name']}**" if round_info else f" ({mix})"
        )
        self.query_one("#main-md", Markdown).update(
            f"# Generating {n_to_use} questions{label_for_log}…\n\n_(this takes ~10–15s)_"
        )
        self._mock_generate_async(
            mix, n_to_use, time_per_q,
            job.get("text", "") if job else "",
            job.get("label", "") if job else "",
            round_info,
        )

    def _after_round_picked(self, chosen, mix, n, time_per_q) -> None:
        if chosen is None:
            self.notify("mock cancelled")
            return
        self._mock_start(mix=mix, n=n, time_per_q=time_per_q, round_idx=chosen)

    @work(thread=True, group="mock-gen")
    def _mock_generate_async(
        self,
        mix: str, n: int, time_per_q: Optional[int],
        job_text: str, job_label: str,
        round_info: Optional[dict] = None,
    ) -> None:
        try:
            avoid = self._recent_mock_questions(limit=20)
            qs, qts = mock_mod.generate_questions(
                job_text, mix, n, avoid=avoid, round_info=round_info,
            )
        except Exception as e:
            self.call_from_thread(self.notify, f"question gen failed: {e}", severity="error", timeout=10)
            return
        self.call_from_thread(self._mock_questions_ready, qs, qts, time_per_q, job_label)

    def _recent_mock_questions(self, limit: int = 20) -> list:
        """Pull recent mock Qs from saved sessions to feed the avoid-list."""
        out = []
        try:
            files = sorted(_sessions_dir().glob("mock-*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
            for f in files[:5]:
                try:
                    data = json.loads(f.read_text())
                    out.extend(data.get("mock", {}).get("questions", []))
                except Exception:
                    continue
        except Exception:
            pass
        return out[:limit]

    def _mock_questions_ready(
        self, questions: list, qtypes: list, time_per_q: Optional[int], job_label: str
    ) -> None:
        self.mock = mock_mod.MockState(
            active=True,
            questions=questions,
            qtypes=qtypes,
            current_index=0,
            started_at=datetime.now(),
            per_q_seconds=time_per_q,
            job_label=job_label,
        )
        # CRITICAL — clear cached ideals from any prior mock so /peek and the
        # grader regenerate against THIS mock's questions. Without this, index 0
        # of a new mock returns the stale ideal from the previous mock.
        self._pending_ideals.clear()
        self._mock_render_question()
        self._autosave()

    def _mock_render_question(self) -> None:
        q = self.mock.current_q
        qt = self.mock.current_qtype
        if q is None:
            return
        listening_now = self._dg_stream is not None and self._dg_stream.is_running
        cue = (
            "🎙 **mic is on — speak when ready** (look at the band below the input)"
            if listening_now
            else "⚠️ **mic is OFF** — run `/listen` first, then speak"
        )
        body = (
            f"## Mock — Q {self.mock.current_index + 1}/{self.mock.total} · [{qt}]\n\n"
            f"> {q}\n\n"
            f"{cue}\n\n"
            "_Click the Peek panel below or press `P` to see the ideal answer · "
            "`/mock skip` · `/mock end`_"
        )
        self.query_one("#main-md", Markdown).update(body)
        self.query_one("#main", VerticalScroll).scroll_home(animate=False)
        try:
            self.query_one("#transcript", TranscriptBand).partial = ""
        except Exception:
            pass
        # Reset Peek collapsible: shows generating state, auto-collapsed.
        # If we already have a cached ideal for this idx (rare — possible if user
        # reloads a saved session), promote it straight to ready.
        idx = self.mock.current_index
        cached = self._pending_ideals.get(idx)
        if cached:
            self._set_peek_state("ready", cached)
        else:
            self._set_peek_state("generating")
        self._mock_q_started_at = time.time()
        self._start_mock_timer()
        self.refresh_status()
        # Pre-gen the ideal in background so the Peek panel and grading are instant.
        if idx not in self._pending_ideals:
            self._pregenerate_ideal_async(idx, q, qt)

    def _ideal_for(self, q: str, qtype: str) -> str:
        """Synchronously generate the assist's ideal answer using the existing pipeline.
        Used by both pre-gen (Q render) and grader (post-answer reveal)."""
        models = agent.get_models()
        model = models.get(qtype, agent.SONNET)
        if agent.is_local_model(model) and self.embeddings is None:
            model = agent.SONNET
        if agent.is_local_model(model):
            _, token_iter = agent.stream_local_answer(
                q, qtype, self.chunks, self.embeddings, model
            )
        else:
            token_iter = agent.stream_claude_answer(q, qtype, self.corpus, model)
        return "".join(token_iter)

    @work(thread=True, group="mock-pregen")
    def _pregenerate_ideal_async(self, idx: int, q: str, qtype: str) -> None:
        try:
            ideal = self._ideal_for(q, qtype)
        except Exception:
            self.call_from_thread(self._mark_peek_failed, idx)
            return
        self.call_from_thread(self._stash_pregenerated_ideal, idx, ideal)

    def _stash_pregenerated_ideal(self, idx: int, ideal: str) -> None:
        self._pending_ideals[idx] = ideal
        # Only flip the Peek panel if the user is still on this question.
        # If they've already advanced past it, the cache entry is still useful
        # for /mock review etc., but the panel shouldn't change underneath them.
        if self.mock.active and self.mock.current_index == idx and not self.mock.narrating:
            self._set_peek_state("ready", ideal)
            self.notify("peek ready", timeout=2)

    def _mark_peek_failed(self, idx: int) -> None:
        if self.mock.active and self.mock.current_index == idx and not self.mock.narrating:
            self._set_peek_state("error")

    # ─── /rounds — interview round structure for the active job ────────

    def _cmd_rounds(self, args: list) -> None:
        sub = args[0].lower() if args else "show"
        if sub == "show":
            self._rounds_show()
        elif sub == "research":
            self._rounds_research()
        elif sub == "set":
            self.push_screen(RoundsInputModal(), self._after_rounds_input)
        elif sub == "clear":
            agent.clear_job_rounds()
            self.query_one("#job", JobPanel).refresh_from_disk()
            self.notify("rounds cleared")
        else:
            self.notify("usage: /rounds [show|research|set|clear]", severity="warning")

    def _rounds_show(self) -> None:
        payload = agent.get_job_rounds()
        if not payload or not payload.get("rounds"):
            self.notify(
                "no rounds yet — `/rounds research` (AI from JD) or `/rounds set` (paste recruiter info)",
                severity="warning", timeout=8,
            )
            return
        rounds = payload["rounds"]
        lines = [f"# Interview rounds — {payload.get('label','?')}", ""]
        src = payload.get("source", "?")
        if payload.get("source_url"):
            lines.append(f"_Source: **{src}** · {payload['source_url']}_")
        else:
            lines.append(f"_Source: **{src}**_")
        lines.append("")
        for i, r in enumerate(rounds, 1):
            qmix = ", ".join(f"{k}:{v}" for k, v in r.get("qtype_mix", {}).items() if v)
            examples = "\n".join(f"  - _{q}_" for q in r.get("typical_questions", [])[:3])
            lines.append(f"## {i}. {r.get('name','?')}")
            lines.append(
                f"**{r.get('duration_min','?')}min** · {r.get('format','?')} · "
                f"focus: _{r.get('focus','?')}_"
            )
            lines.append(f"**Mix:** {qmix or '_(unspecified)_'}")
            if examples:
                lines.append("**Sample questions:**")
                lines.append(examples)
            lines.append("")
        lines.append(
            "---\n\n"
            "Run `/mock start` and you'll be asked which round to mock — questions tailored accordingly."
        )
        self.query_one("#main-md", Markdown).update("\n".join(lines))
        self.query_one("#main", VerticalScroll).scroll_home(animate=False)

    def _rounds_research(self) -> None:
        job = agent.get_job_context()
        if not job:
            self.notify("/job set first — research needs a JD", severity="warning")
            return
        self.notify("researching rounds with Sonnet (~15s)…")
        self._rounds_research_async(job.get("text", ""), job.get("label", ""))

    @work(thread=True, group="rounds-research")
    def _rounds_research_async(self, job_text: str, label: str) -> None:
        try:
            rounds = agent.research_rounds(job_text)
        except Exception as e:
            self.call_from_thread(
                self.notify, f"research failed: {e}", severity="error", timeout=10,
            )
            return
        agent.save_job_rounds(label, "ai_research", rounds)
        self.call_from_thread(self._after_rounds_saved, len(rounds))

    def _after_rounds_saved(self, n: int) -> None:
        self.query_one("#job", JobPanel).refresh_from_disk()
        self.notify(f"saved {n} rounds — `/rounds` to view")
        self._rounds_show()

    def _after_rounds_input(self, raw: Optional[str]) -> None:
        if not raw:
            return
        job = agent.get_job_context()
        job_text = job.get("text", "") if job else ""
        label = job.get("label", "") if job else ""
        if raw.startswith(("http://", "https://")) and " " not in raw:
            self.notify("fetching URL…")
            fetched = agent._fetch_url(raw)
            if not fetched:
                self.notify("URL fetch failed — paste content directly", severity="error")
                return
            source_text = fetched
            source_url = raw
            source_kind = "url"
        else:
            source_text = raw
            source_url = ""
            source_kind = "user_provided"
        self.notify("parsing source with Sonnet (~10s)…")
        self._rounds_parse_async(source_text, source_url, source_kind, job_text, label)

    @work(thread=True, group="rounds-parse")
    def _rounds_parse_async(
        self, source_text: str, source_url: str, source_kind: str,
        job_text: str, label: str,
    ) -> None:
        try:
            rounds = agent.parse_rounds_text(source_text, job_text)
        except Exception as e:
            self.call_from_thread(
                self.notify, f"parse failed: {e}", severity="error", timeout=10,
            )
            return
        agent.save_job_rounds(label, source_kind, rounds, source_url=source_url)
        self.call_from_thread(self._after_rounds_saved, len(rounds))

    def _set_peek_state(self, state: str, body: str = "") -> None:
        """Drive the Peek collapsible state machine.
        States: 'hidden' | 'generating' | 'ready' | 'error'
        body is the markdown to show when expanded; empty string clears it."""
        peek = self.query_one("#peek", Collapsible)
        peek_body = self.query_one("#peek-body", Markdown)
        if state == "hidden":
            peek.add_class("-hidden")
            peek.collapsed = True
            peek_body.update("")
            return
        peek.remove_class("-hidden")
        if state == "generating":
            peek.title = "⏳ Peek — generating ideal answer…"
            peek.collapsed = True
            peek_body.update("_(still generating — header will update when ready)_")
        elif state == "ready":
            peek.title = "✓ Peek ready — click or press P to expand"
            # Don't auto-expand; user opted into seeing it via click/P
            peek.collapsed = True
            peek_body.update(body)
        elif state == "error":
            peek.title = "⚠ Peek — generation failed (will retry at grading)"
            peek.collapsed = True
            peek_body.update("_(generation failed; the grader will fall back to live streaming)_")

    def action_toggle_peek(self) -> None:
        peek = self.query_one("#peek", Collapsible)
        if peek.has_class("-hidden"):
            return  # nothing to toggle
        peek.collapsed = not peek.collapsed

    def _cmd_peek(self) -> None:
        """Backward-compat alias — toggles the collapsible instead of rendering inline."""
        peek = self.query_one("#peek", Collapsible)
        if peek.has_class("-hidden"):
            self.notify("peek only available during a mock", severity="warning")
            return
        peek.collapsed = not peek.collapsed

    def _start_mock_timer(self) -> None:
        self._stop_mock_timer()
        budget = mock_mod.time_budget_for(
            self.mock.current_qtype or "behavioral", override=self.mock.per_q_seconds
        )
        if budget is None:
            self.query_one("#status", StatusBar).mock_time_remaining = None
            return
        self.query_one("#status", StatusBar).mock_time_remaining = float(budget)
        self._mock_timer_handle = self.set_interval(1.0, self._on_mock_tick)

    def _stop_mock_timer(self) -> None:
        if self._mock_timer_handle is not None:
            try:
                self._mock_timer_handle.stop()
            except Exception:
                pass
            self._mock_timer_handle = None

    def _on_mock_tick(self) -> None:
        bar = self.query_one("#status", StatusBar)
        if bar.mock_time_remaining is None:
            self._stop_mock_timer()
            return
        bar.mock_time_remaining = max(0.0, bar.mock_time_remaining - 1.0)
        # Soft pressure: do NOT auto-advance at 0; the user finishes the thought.

    def _mock_submit_answer(self, text: str) -> None:
        """Entry point for a graded mock answer.

        Phase 1's STT final-transcript handler will call this with `text` set to
        the verbatim Deepgram transcript. Spoken is the only shipped path —
        typed mock was deliberately not built (would be a weaker simulation)."""
        self._stop_mock_timer()
        seconds = (time.time() - self._mock_q_started_at) if self._mock_q_started_at else 0.0
        q = self.mock.current_q
        qt = self.mock.current_qtype
        if q is None or qt is None:
            return
        self.query_one("#main-md", Markdown).update(
            f"## Q {self.mock.current_index + 1}/{self.mock.total} · [{qt}]\n\n> {q}\n\n"
            f"## Your answer\n\n{text}\n\n## _Grading…_"
        )
        self._mock_grade_async(q, qt, text, seconds)

    @work(thread=True, exclusive=True, group="mock-grade")
    def _mock_grade_async(self, q: str, qtype: str, user_answer: str, seconds: float) -> None:
        models = agent.get_models()
        # Always grade with Sonnet for consistent rubric — even if behavioral routes to Haiku.
        grade_model = agent.SONNET
        budget = mock_mod.time_budget_for(qtype, override=self.mock.per_q_seconds)
        try:
            answer = mock_mod.grade(
                q, qtype, user_answer, self.corpus, grade_model,
                mode=self.mock.mode, seconds_taken=seconds, time_budget=budget,
            )
        except Exception as e:
            self.call_from_thread(self.notify, f"grade failed: {e}", severity="error", timeout=10)
            return
        # Render the grade (ideal placeholder shows _streaming…_)
        self.call_from_thread(self._mock_render_grade, answer, q, qtype, user_answer)

        # Use the pre-generated ideal if available, else stream live.
        cached_ideal = self._pending_ideals.get(self.mock.current_index)
        if cached_ideal:
            ideal_buf = cached_ideal
            self.call_from_thread(
                self._mock_render_streaming_ideal,
                answer, q, qtype, user_answer, ideal_buf,
            )
        else:
            ideal_model = models.get(qtype, agent.SONNET)
            ideal_buf = ""
            try:
                if agent.is_local_model(ideal_model) and self.embeddings is None:
                    ideal_model = agent.SONNET
                if agent.is_local_model(ideal_model):
                    _, token_iter = agent.stream_local_answer(
                        q, qtype, self.chunks, self.embeddings, ideal_model
                    )
                else:
                    token_iter = agent.stream_claude_answer(q, qtype, self.corpus, ideal_model)
                for chunk in token_iter:
                    ideal_buf += chunk
                    self.call_from_thread(
                        self._mock_render_streaming_ideal,
                        answer, q, qtype, user_answer, ideal_buf,
                    )
            except Exception as e:
                ideal_buf = f"_(ideal generation failed: {e})_"
                self.call_from_thread(
                    self._mock_render_streaming_ideal,
                    answer, q, qtype, user_answer, ideal_buf,
                )

        answer.ideal = ideal_buf
        self.call_from_thread(self._mock_finalize_answer, answer)

    def _mock_render_grade(
        self, answer: "mock_mod.Answer", q: str, qtype: str, user_answer: str
    ) -> None:
        bullets = "\n".join(f"- {b}" for b in answer.feedback) if answer.feedback else "_(no feedback)_"
        body = (
            f"## Q {self.mock.current_index + 1}/{self.mock.total} · [{qtype}]\n\n"
            f"> {q}\n\n"
            f"## Your answer\n\n{user_answer}\n\n"
            f"## Grade: **{answer.score}/10** · {answer.seconds_taken:.0f}s\n{bullets}\n\n"
            f"## What the assist would've said\n\n_streaming…_"
        )
        self.query_one("#main-md", Markdown).update(body)
        # Hide Peek during the grade view — ideal is rendered inline.
        self._set_peek_state("hidden")
        self.query_one("#main", VerticalScroll).scroll_end(animate=False)

    def _mock_render_streaming_ideal(
        self, answer, q: str, qtype: str, user_answer: str, ideal_buf: str
    ) -> None:
        bullets = "\n".join(f"- {b}" for b in answer.feedback) if answer.feedback else "_(no feedback)_"
        body = (
            f"## Q {self.mock.current_index + 1}/{self.mock.total} · [{qtype}]\n\n"
            f"> {q}\n\n"
            f"## Your answer\n\n{user_answer}\n\n"
            f"## Grade: **{answer.score}/10** · {answer.seconds_taken:.0f}s\n{bullets}\n\n"
            f"## What the assist would've said\n\n{ideal_buf}\n\n"
            f"_Enter for next · `/mock skip` · `/mock end`_"
        )
        self.query_one("#main-md", Markdown).update(body)
        self.query_one("#main", VerticalScroll).scroll_end(animate=False)

    def _mock_finalize_answer(self, answer) -> None:
        self.mock.answers.append(answer)
        # Append to q-log with a 🧠 marker so review and history coexist.
        self.q_log.append({
            "ts": datetime.now().strftime("%H:%M"),
            "qtype": answer.qtype,
            "model": "mock",
            "q": answer.q,
            "text": answer.ideal,
            "spoken": False,
            "mock": True,
            "score": answer.score,
        })
        self._refresh_qlog()
        self.mock.current_index += 1
        self._autosave()
        if self.mock.is_done:
            self._mock_end(early=False)

    def _mock_skip(self) -> None:
        if not self.mock.active or self.mock.is_done:
            return
        self._stop_mock_timer()
        seconds = (time.time() - self._mock_q_started_at) if self._mock_q_started_at else 0.0
        q = self.mock.current_q or ""
        qt = self.mock.current_qtype or "behavioral"
        self.mock.answers.append(mock_mod.Answer(
            q=q, qtype=qt, user_answer="", score=0, feedback=["skipped"],
            ideal="", seconds_taken=seconds, skipped=True,
        ))
        self.mock.current_index += 1
        self._autosave()
        if self.mock.is_done:
            self._mock_end(early=False)
        else:
            self._mock_render_question()

    def _mock_end(self, early: bool) -> None:
        self._stop_mock_timer()
        self.query_one("#main-md", Markdown).update(
            "# Generating mock rollup…\n\n_(synthesizing your answers — ~10s)_"
        )
        self._mock_rollup_async(early)

    @work(thread=True, group="mock-rollup")
    def _mock_rollup_async(self, early: bool) -> None:
        try:
            report = mock_mod.rollup(self.mock, self.mock.job_label)
        except Exception as e:
            report = f"# Mock complete\n\n_(rollup failed: {e})_\n\nAvg: {self.mock.avg_score:.1f}/10 across {len(self.mock.answers)} questions."
        # Save as a session
        slug = _slug(self.mock.job_label) if self.mock.job_label else "mock"
        date = datetime.now().strftime("%Y-%m-%d-%H%M")
        session_name = f"mock-{slug}-{date}"
        self.call_from_thread(self._mock_finish, report, session_name, early)

    def _mock_finish(self, report: str, session_name: str, early: bool) -> None:
        # Mark mock inactive BEFORE saving so q-log entries survive without re-triggering grading.
        self.mock.active = False
        # Clear cached ideals — they belong to the questions of THIS mock only.
        self._pending_ideals.clear()
        # Hide Peek panel — no current Q to peek at.
        self._set_peek_state("hidden")
        try:
            self._save_session(session_name)
        except Exception as e:
            self.notify(f"save failed: {e}", severity="error")
        self.query_one("#main-md", Markdown).update(
            report + f"\n\n---\n\n_Saved as `{session_name}`. `/mock review {session_name}` to walk through it._"
        )
        self.query_one("#main", VerticalScroll).scroll_home(animate=False)
        self.refresh_status()
        marker = "ended early" if early else "complete"
        self.notify(f"mock {marker} — saved {session_name}")

    # ─── mock review (v3) ───────────────────────────────────────────────

    def _mock_review(self, name: Optional[str]) -> None:
        if name is None:
            # render a list of available mocks
            mocks = sorted(
                _sessions_dir().glob("mock-*.json"),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )
            if not mocks:
                self.notify("no saved mocks yet", severity="warning")
                return
            lines = ["# Past mocks", "", "Pass a name to walk through one:", ""]
            for f in mocks[:20]:
                try:
                    data = json.loads(f.read_text())
                    mock_data = data.get("mock", {})
                    n = len([a for a in mock_data.get("answers", []) if not a.get("skipped")])
                    avg = sum(a.get("score", 0) for a in mock_data.get("answers", []) if not a.get("skipped"))
                    avg = avg / n if n else 0
                    job = data.get("job_label") or "_(no job)_"
                    lines.append(f"- `{f.stem}` — {n} Qs · avg {avg:.1f}/10 · {job}")
                except Exception:
                    lines.append(f"- `{f.stem}` _(unreadable)_")
            lines.append("")
            lines.append("Run `/mock review <name>` to step through.")
            self.query_one("#main-md", Markdown).update("\n".join(lines))
            return

        path = _session_path(name)
        if not path.exists():
            self.notify(f"no mock named '{name}'", severity="warning")
            return
        try:
            data = json.loads(path.read_text())
        except Exception as e:
            self.notify(f"failed to read: {e}", severity="error")
            return
        mock_data = data.get("mock") or {}
        if not mock_data.get("answers"):
            self.notify(f"'{name}' is not a mock or has no answers", severity="warning")
            return
        self._mock_review_state = {"name": name, "index": 0, "data": mock_data, "job_label": data.get("job_label", "")}
        self._mock_review_render()

    def _mock_review_render(self) -> None:
        s = self._mock_review_state
        if not s:
            return
        answers = s["data"].get("answers", [])
        i = s["index"]
        if i < 0 or i >= len(answers):
            return
        a = answers[i]
        bullets = "\n".join(f"- {b}" for b in a.get("feedback", [])) or "_(no feedback)_"
        skip_note = " · **SKIPPED**" if a.get("skipped") else ""
        body = (
            f"# Reviewing `{s['name']}` — Q {i+1}/{len(answers)}{skip_note}\n\n"
            f"_{s['job_label']}_\n\n"
            f"## Question [{a.get('qtype','?')}]\n\n> {a.get('q','')}\n\n"
            f"## Your answer\n\n{a.get('user_answer','') or '_(no answer)_'}\n\n"
            f"## Grade: **{a.get('score',0)}/10** · {a.get('seconds_taken',0):.0f}s\n{bullets}\n\n"
            f"## What the assist would've said\n\n{a.get('ideal','') or '_(not saved)_'}\n\n"
            f"---\n\n"
            f"_Enter or `n` for next · `p` for previous · `q` to exit review_"
        )
        self.query_one("#main-md", Markdown).update(body)
        self.query_one("#main", VerticalScroll).scroll_home(animate=False)

    def _mock_review_advance(self, delta: int) -> None:
        s = self._mock_review_state
        if not s:
            return
        answers = s["data"].get("answers", [])
        new = s["index"] + delta
        if new < 0 or new >= len(answers):
            self._mock_review_state = {}
            self.notify("review done")
            self.query_one("#main-md", Markdown).update("_review ended_")
            return
        s["index"] = new
        self._mock_review_render()

    # ─── mock progress (v3) ─────────────────────────────────────────────

    def _mock_progress(self, slug: Optional[str]) -> None:
        files = sorted(_sessions_dir().glob("mock-*.json"), key=lambda p: p.stat().st_mtime)
        if not files:
            self.notify("no saved mocks", severity="warning")
            return
        rows = []
        for f in files:
            try:
                data = json.loads(f.read_text())
            except Exception:
                continue
            if slug and slug.lower() not in f.stem.lower():
                continue
            mock_data = data.get("mock") or {}
            answers = [a for a in mock_data.get("answers", []) if not a.get("skipped")]
            if not answers:
                continue
            avg = sum(a.get("score", 0) for a in answers) / len(answers)
            avg_time = sum(a.get("seconds_taken", 0) for a in answers) / len(answers)
            mix_types = {a.get("qtype", "?") for a in answers}
            mix_str = "mixed" if len(mix_types) > 1 else next(iter(mix_types))
            top_weak = self._top_weakness(answers)
            updated = data.get("updated_at", "")[:10]
            rows.append({
                "date": updated,
                "name": f.stem,
                "mix": mix_str,
                "score": avg,
                "time": avg_time,
                "weakness": top_weak,
                "job": data.get("job_label", ""),
            })
        if not rows:
            self.notify("no matching mocks", severity="warning")
            return
        title = f"Mock progress" + (f" — {slug}" if slug else "")
        lines = [f"# {title}", ""]
        lines.append("| Date | Mix | Score | Time/Q | Top weakness |")
        lines.append("|---|---|---|---|---|")
        for r in rows:
            mins = int(r["time"] // 60)
            secs = int(r["time"] % 60)
            lines.append(
                f"| {r['date']} | {r['mix']} | {r['score']:.1f}/10 | {mins}:{secs:02d} | {r['weakness']} |"
            )
        if len(rows) >= 2:
            delta = rows[-1]["score"] - rows[0]["score"]
            arrow = "↑" if delta > 0 else ("↓" if delta < 0 else "→")
            lines.append("")
            lines.append(f"**Trend:** {arrow} {abs(delta):.1f} across {len(rows)} sessions.")
        self.query_one("#main-md", Markdown).update("\n".join(lines))

    @staticmethod
    def _top_weakness(answers: list) -> str:
        """Cheap heuristic: scan feedback bullets for keywords across answers."""
        from collections import Counter
        keywords = ["metric", "story", "structure", "STAR", "specific", "vague", "framework", "clarif"]
        counts = Counter()
        for a in answers:
            for b in a.get("feedback", []):
                bl = b.lower()
                for k in keywords:
                    if k.lower() in bl:
                        counts[k] += 1
        if not counts:
            return "—"
        return counts.most_common(1)[0][0]

    # ─── audio listening (M3) ───────────────────────────────────────────

    def _cmd_listen(self, args: list) -> None:
        if self._dg_stream is not None and self._dg_stream.is_running:
            self.notify("already listening — /stop first", severity="warning")
            return
        if not agent.has_anthropic_key():
            self.notify("set Anthropic key first (/key)", severity="warning")
            return
        import os as _os
        if not _os.environ.get("DEEPGRAM_API_KEY", "").strip():
            self.notify("DEEPGRAM_API_KEY not set — add it to .env", severity="error", timeout=8)
            return

        # If no device passed, AudioCapture resolves to the OS-default input.
        device = " ".join(args).strip() if args else None
        try:
            self._audio_capture = audio_mod.AudioCapture(device_name=device)
            self._audio_capture.start()
        except Exception as e:
            self.notify(f"capture failed: {e}", severity="error", timeout=10)
            self._audio_capture = None
            return

        # Longer utterance window when in mock — answers are bigger thoughts than questions.
        utterance_end = 1500 if self.mock.active else 1000

        def on_partial(text: str) -> None:
            self.call_from_thread(self._on_audio_partial, text)

        def on_final(text: str, conf: float) -> None:
            self.call_from_thread(self._on_audio_final, text, conf)

        def on_error(err: str) -> None:
            self.call_from_thread(self.notify, f"STT: {err}", severity="error", timeout=8)

        try:
            self._dg_stream = audio_mod.DeepgramStream(
                self._audio_capture,
                on_partial=on_partial,
                on_final=on_final,
                on_error=on_error,
                utterance_end_ms=utterance_end,
            )
            self._dg_stream.start()
        except Exception as e:
            self.notify(f"deepgram start failed: {e}", severity="error", timeout=10)
            try:
                self._audio_capture.stop()
            except Exception:
                pass
            self._audio_capture = None
            self._dg_stream = None
            return

        self._listen_started_at = time.time()
        self._listen_timer_handle = self.set_interval(1.0, self._on_listen_tick)
        band = self.query_one("#transcript", TranscriptBand)
        band.partial = ""
        band.remove_class("-hidden")
        self.refresh_status()
        self.notify(f"listening on {self._audio_capture.device_name}")

    def _cmd_stop(self) -> None:
        stopped_anything = False
        if self._dg_stream is not None:
            try:
                self._dg_stream.stop()
            except Exception:
                pass
            self._dg_stream = None
            stopped_anything = True
        if self._audio_capture is not None:
            try:
                self._audio_capture.stop()
            except Exception:
                pass
            self._audio_capture = None
            stopped_anything = True
        if self._listen_timer_handle is not None:
            try:
                self._listen_timer_handle.stop()
            except Exception:
                pass
            self._listen_timer_handle = None
        band = self.query_one("#transcript", TranscriptBand)
        band.partial = ""
        band.add_class("-hidden")
        self.query_one("#status", StatusBar).listening = ""
        self._listen_started_at = None
        # if we were narrating, exit narration cleanly
        if self.mock.narrating:
            self.mock.narrating = False
            self.mock.narrating_idx = None
        if stopped_anything:
            self.notify("stopped listening")

    def _on_listen_tick(self) -> None:
        if self._listen_started_at is None:
            return
        elapsed = time.time() - self._listen_started_at
        m = int(elapsed // 60)
        s = int(elapsed % 60)
        # Deepgram nova-3 streaming pricing ~ $0.0043/min
        cost = elapsed * 0.0043 / 60.0
        self.query_one("#status", StatusBar).listening = f"{m}:{s:02d} · ${cost:.4f}"

    def _on_audio_partial(self, text: str) -> None:
        band = self.query_one("#transcript", TranscriptBand)
        band.partial = text[-200:]  # keep band tight; truncate from the front

    def _on_audio_final(self, text: str, confidence: float) -> None:
        band = self.query_one("#transcript", TranscriptBand)
        band.partial = ""
        # Filter out garbage (low confidence, single words like "yeah" / "uh huh")
        if confidence < 0.5:
            return
        if len(text.split()) < 3:
            return
        # Dispatch fork: narration > active mock answer > regular question
        if self.mock.active and self.mock.narrating and self.mock.narrating_idx is not None:
            self._mock_submit_narration(text)
        elif self.mock.active and not self.mock.is_done:
            self._mock_submit_answer(text)
        else:
            self._submit_question(text)

    # ─── /narrate self-eval loop ────────────────────────────────────────

    def _cmd_narrate(self, args: list) -> None:
        if not self.mock.active:
            self.notify("/narrate only works during a mock", severity="warning")
            return
        if args and args[0].lower() == "end":
            self.mock.narrating = False
            self.mock.narrating_idx = None
            self.notify("exited narration mode")
            return
        if not self.mock.answers:
            self.notify("no graded answer yet to narrate", severity="warning")
            return
        if self._dg_stream is None or not self._dg_stream.is_running:
            self.notify("/narrate needs /listen first", severity="warning")
            return
        target_idx = len(self.mock.answers) - 1
        if args:
            try:
                target_idx = int(args[0]) - 1
                if not 0 <= target_idx < len(self.mock.answers):
                    raise ValueError
            except ValueError:
                self.notify("usage: /narrate [N] | end", severity="warning")
                return
        a = self.mock.answers[target_idx]
        if not a.ideal:
            self.notify(f"Q{target_idx + 1} has no ideal answer saved", severity="warning")
            return
        self.mock.narrating = True
        self.mock.narrating_idx = target_idx
        self._narrate_started_at = time.time()
        self.query_one("#main-md", Markdown).update(
            f"# Narrate Q{target_idx + 1} · attempt {len(a.narrations) + 1}\n\n"
            f"## Question\n> {a.q}\n\n"
            f"## Read this aloud at interview pace\n\n"
            f"{a.ideal}\n\n"
            f"---\n\n"
            f"_Speak now — STT will pick it up automatically._  \n"
            f"_`/narrate end` to exit · `/narrate` again after to retry · Enter for next Q_"
        )
        # Hide Peek during narration — ideal is already on screen as the target.
        self._set_peek_state("hidden")
        self.query_one("#main", VerticalScroll).scroll_home(animate=False)

    def _mock_submit_narration(self, transcript: str) -> None:
        idx = self.mock.narrating_idx
        if idx is None or idx >= len(self.mock.answers):
            return
        seconds = (time.time() - self._narrate_started_at) if self._narrate_started_at else 0.0
        a = self.mock.answers[idx]
        # Holding render — keep transcript visible while grading runs
        self.query_one("#main-md", Markdown).update(
            f"# Narrate Q{idx + 1} · attempt {len(a.narrations) + 1}\n\n"
            f"## Your narration ({seconds:.0f}s)\n{transcript}\n\n"
            f"## _Grading delivery..._"
        )
        self._narrate_grade_async(idx, transcript, seconds, a.ideal, a.qtype)

    @work(thread=True, exclusive=True, group="narrate-grade")
    def _narrate_grade_async(
        self, idx: int, transcript: str, seconds: float, ideal: str, qtype: str
    ) -> None:
        try:
            n = mock_mod.grade_narration(
                ideal=ideal, narration=transcript, qtype=qtype,
                seconds_taken=seconds, model=agent.SONNET,
            )
        except Exception as e:
            self.call_from_thread(
                self.notify, f"narrate grade failed: {e}", severity="error", timeout=10,
            )
            return
        self.call_from_thread(self._narrate_finalize, idx, n)

    def _narrate_finalize(self, idx: int, narration) -> None:
        if idx >= len(self.mock.answers):
            return
        a = self.mock.answers[idx]
        a.narrations.append(narration)
        bullets = "\n".join(f"- {b}" for b in narration.feedback) if narration.feedback else "_(no feedback)_"
        self.query_one("#main-md", Markdown).update(
            f"# Narrate Q{idx + 1} · attempt {len(a.narrations)}\n\n"
            f"## Your narration ({narration.seconds_taken:.0f}s)\n{narration.transcript}\n\n"
            f"## **Score: {narration.score}/10**\n"
            f"Coverage **{narration.coverage}** · Pacing **{narration.pacing}** · Polish **{narration.polish}**\n\n"
            f"{bullets}\n\n"
            f"## Ideal (target)\n{a.ideal}\n\n"
            f"---\n\n"
            f"_`/narrate` to retry this Q · `/narrate end` to exit · Enter for next Q_"
        )
        self.query_one("#main", VerticalScroll).scroll_end(animate=False)
        self._autosave()

    def _show_help(self) -> None:
        body = (
            "## Commands\n\n"
            "- `/mode <name>` — apply preset: cloud_fast, claude_only, hybrid, local_only\n"
            "- `/route` — show routes (also in sidebar)\n"
            "- `/route <type>` — open model picker for one type\n"
            "- `/route <type> <model>` — set directly\n"
            "- `/configure` — walk through all 8 types\n"
            "- `/audit` — audit prep against most-recent resume\n"
            "- `/refine` — critique + regenerate the last response\n"
            "- `/job` — show job context · `/job set` · `/job clear`\n"
            "- `/rounds` — show interview rounds · `research` (AI from JD) · `set` (paste recruiter info / URL) · `clear`\n"
            "- `/key` — set or replace your Anthropic API key (persists to .env)\n"
            "- `/session` — list saved sessions · `save [name]` · `load <name>` · `new` · `delete <name>`\n"
            "- `/listen [device]` — start STT capture (default: BlackHole 2ch). Spoken finals dispatch to mock or live-assist.\n"
            "- `/stop` — stop STT capture, hide transcript band\n"
            "- `/mock start [mix|behavioral|case|intro] [n=5] [time=120]` · `skip` · `end` · `review [name]` · `progress [job]`\n"
            "- `/narrate [N|end]` — during mock: read the assist's ideal aloud, get a delivery score. Defaults to most recent Q.\n"
            "- `/peek` — during mock: see the assist's ideal answer for the CURRENT Q upfront (you'll still be graded on what you actually say)\n"
            "- `/manifest` — show story manifest · `/manifest rebuild`\n"
            "- `/status` — print preset + index status\n"
            "- `/clear` — clear q-log · `/clear main` · `/clear all`\n"
            "- `/quit` — exit\n\n"
            "**Autosave:** every answer also writes to `_autosave` — load it after a crash with "
            "`/session load _autosave`, or promote it to a named save with `/session save apollo`.\n\n"
            "**Keys:** `Ctrl+L` toggle sidebar · `j` expand job · `Tab` complete slash\n"
        )
        self.query_one("#main-md", Markdown).update(body)

    def _cmd_mode(self, args: list[str]) -> None:
        if not args:
            self.notify(f"preset: {agent.get_mode()}")
            return
        name = args[0].lower()
        if name not in agent.PRESETS:
            self.notify(f"invalid preset: {name}", severity="warning")
            return
        agent.apply_preset(name)
        if agent.needs_local_index() and self.embeddings is None:
            self._build_index_async()
        self._refresh_routes_panel()
        self.refresh_status()
        self.notify(f"preset → {name}")

    def _cmd_route(self, args: list[str]) -> None:
        if not args:
            self._refresh_routes_panel()
            return
        qtype = args[0].lower()
        if qtype == "all" and len(args) >= 2:
            for t in agent.QUESTION_TYPES:
                agent.set_route(t, args[1])
            self._after_route_change()
            self.notify(f"all → {args[1]}")
            return
        if qtype not in agent.QUESTION_TYPES:
            self.notify(f"invalid type: {qtype}", severity="warning")
            return
        if len(args) >= 2:
            agent.set_route(qtype, args[1])
            self._after_route_change()
            self.notify(f"{qtype} → {args[1]}")
            return
        # interactive picker
        current = agent.get_models()[qtype]
        self.push_screen(
            ModelPickerModal(qtype, current),
            lambda chosen: self._after_picker(qtype, chosen),
        )

    def _after_picker(self, qtype: str, chosen: str | None) -> None:
        if not chosen:
            return
        agent.set_route(qtype, chosen)
        self._after_route_change()
        self.notify(f"{qtype} → {chosen}")

    def _cmd_configure(self) -> None:
        self._configure_iter = iter(agent.QUESTION_TYPES)
        self._configure_next()

    def _configure_next(self) -> None:
        try:
            qtype = next(self._configure_iter)
        except StopIteration:
            self._after_route_change()
            self.notify("configure done")
            return
        current = agent.get_models()[qtype]
        self.push_screen(
            ModelPickerModal(qtype, current),
            lambda chosen: self._configure_step(qtype, chosen),
        )

    def _configure_step(self, qtype: str, chosen: str | None) -> None:
        if chosen is None:
            self.notify("configure cancelled")
            return
        agent.set_route(qtype, chosen)
        self._configure_next()

    def _after_route_change(self) -> None:
        if agent.needs_local_index() and self.embeddings is None:
            self._build_index_async()
        self._refresh_routes_panel()
        self.refresh_status()

    def _refresh_routes_panel(self) -> None:
        self.query_one("#routes", RoutesPanel).refresh_from_disk()

    def _cmd_job(self, args: list[str]) -> None:
        if not args:
            self.query_one("#job", JobPanel).refresh_from_disk()
            return
        sub = args[0].lower()
        if sub == "clear":
            agent.clear_job_context()
            self.query_one("#job", JobPanel).refresh_from_disk()
            self.notify("job context cleared")
        elif sub == "set":
            self.push_screen(JobInputModal(), self._after_job_input)
        else:
            self.notify("usage: /job · /job set · /job clear", severity="warning")

    def _after_job_input(self, raw: str | None) -> None:
        if not raw:
            return
        text = raw
        if text.startswith(("http://", "https://")) and " " not in text:
            self.notify("fetching JD…")
            fetched = agent._fetch_url(text)
            if fetched:
                text = f"Source URL: {text}\n\n{fetched}"
        label = agent._label_for_job(text)
        agent.save_job_context(label, text)
        self.query_one("#job", JobPanel).refresh_from_disk()
        self._autosave()
        self.notify(f"saved: {label}")

    def _cmd_manifest(self, args: list[str]) -> None:
        refresh = bool(args) and args[0].lower() in ("rebuild", "refresh")
        self.notify("rebuilding manifest…" if refresh else "loading manifest…")
        self._manifest_async(refresh)

    @work(thread=True)
    def _manifest_async(self, refresh: bool) -> None:
        manifest = agent.get_manifest(force_refresh=refresh)
        if not manifest:
            self.call_from_thread(self.notify, "no stories detected", severity="warning")
            return
        body = ["# Story manifest", ""]
        for i, s in enumerate(manifest, 1):
            tags = ", ".join(s.get("best_for", []))
            body.append(
                f"{i}. **{s.get('title','?')}** — {s.get('company','?')}  \n"
                f"   tags: {tags}  \n"
                f"   metric: {s.get('headline_metric','?')}"
            )
        self.call_from_thread(self.query_one("#main-md", Markdown).update, "\n".join(body))

    def _cmd_audit(self) -> None:
        self.notify("audit takes ~60s — running")
        self._audit_async()

    @work(thread=True)
    def _audit_async(self) -> None:
        # Reuse cmd_audit's logic but redirect output to the main pane.
        from pathlib import Path
        resume = agent.find_resume_truth()
        if resume is None:
            self.call_from_thread(self.notify, "no resume_*.md in prep/", severity="error")
            return
        stories = agent.find_story_files(exclude=resume)
        if not stories:
            self.call_from_thread(self.notify, "no story files to audit", severity="warning")
            return
        truth_text = resume.read_text()
        story_block = "\n\n".join(
            f'<story_file name="{f.name}">\n{f.read_text()}\n</story_file>' for f in stories
        )
        audit_system = (
            "You are auditing a senior PMM's interview prep corpus for accuracy and quality.\n\n"
            f"# GROUND TRUTH\n{truth_text}\n\n# STORY FILES\n{story_block}\n\n"
            "Output a markdown report with: Overall Summary, Top Issues, Per-Story Scorecard "
            "(table), Cross-File Inconsistencies, Recommended Actions. Be direct."
        )
        buffer = ""
        try:
            with agent.get_client().messages.stream(
                model=agent.SONNET,
                max_tokens=16000,
                system=[{"type": "text", "text": audit_system}],
                messages=[{"role": "user", "content": "Run the audit now."}],
            ) as stream:
                for text in stream.text_stream:
                    buffer += text
                    self.call_from_thread(self.query_one("#main-md", Markdown).update, buffer)
        except Exception as e:
            self.call_from_thread(self.notify, f"audit err: {e}", severity="error")
            return
        out = Path(agent.ROOT) / "cache" / f"audit_{int(time.time())}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(buffer)
        self.call_from_thread(self.notify, f"audit saved → {out.name}")

    def _cmd_refine(self) -> None:
        if not agent.last_response.get("text"):
            self.notify("no previous response to refine", severity="warning")
            return
        q = agent.last_response["q"]
        qtype = agent.last_response["qtype"]
        prev = agent.last_response["text"]
        model = agent.last_response.get("model") or agent.SONNET
        if agent.is_local_model(model):
            model = agent.SONNET  # refine always cloud
        refine_q = (
            f"[REFINE REQUEST]\n\nThe previous question was a {qtype} interview question:\n"
            f'"{q}"\n\nYou generated:\n---\n{prev}\n---\n\n'
            "Critique for coherence, sequencing, linkage, specificity, format compliance. "
            "Then output ONLY the refined version. No preamble."
        )
        self._submit_question(refine_q, override_qtype=qtype, override_model=model)

    # ─── question dispatch ──────────────────────────────────────────────

    def _submit_question(
        self,
        q: str,
        override_qtype: str | None = None,
        override_model: str | None = None,
    ) -> None:
        if not self.corpus.strip():
            self.notify("corpus empty — add files to prep/ first", severity="error")
            return
        self._streaming_buffer = ""
        self.query_one("#main-md", Markdown).update("_classifying…_")
        self._dispatch_async(q, override_qtype, override_model)

    @work(thread=True, exclusive=True, group="dispatch")
    def _dispatch_async(
        self, q: str, override_qtype: str | None, override_model: str | None
    ) -> None:
        try:
            qtype = override_qtype or agent.classify(q)
        except Exception as e:
            self.call_from_thread(self.notify, f"classify err: {e}", severity="error")
            qtype = "behavioral"

        models = agent.get_models()
        model = override_model or models.get(qtype, agent.SONNET)
        is_local = agent.is_local_model(model)
        if is_local and self.embeddings is None:
            self.call_from_thread(
                self.notify,
                f"{qtype} → {model} but no index built; falling back to Sonnet",
                severity="warning",
            )
            model = agent.SONNET
            is_local = False

        label = f"[{qtype} → {short_model(model)}]"
        self.call_from_thread(self.refresh_status, None, label)

        t0 = time.time()
        ttft: float | None = None
        buffer = ""
        try:
            if is_local:
                retrieved, token_iter = agent.stream_local_answer(
                    q, qtype, self.chunks, self.embeddings, model
                )
                sources = ", ".join(r["source"] for r in retrieved[:3])
                self.call_from_thread(self.notify, f"retrieved: {sources}")
            else:
                token_iter = agent.stream_claude_answer(q, qtype, self.corpus, model)

            for text in token_iter:
                if ttft is None:
                    ttft = time.time() - t0
                buffer += text
                self.call_from_thread(self._render_streaming, buffer)
        except Exception as e:
            self.call_from_thread(self.notify, f"answer err: {e}", severity="error")
            return

        elapsed = time.time() - t0
        cost = estimate_cost(qtype, model, output_tokens=max(len(buffer) // 4, 100))
        self.call_from_thread(self._finalize_response, q, qtype, model, buffer, ttft, elapsed, cost)

    def _render_streaming(self, buffer: str) -> None:
        self.query_one("#main-md", Markdown).update(buffer)
        # Auto-follow the live response. User can still scroll up after streaming ends.
        self.query_one("#main", VerticalScroll).scroll_end(animate=False)

    def _finalize_response(
        self,
        q: str,
        qtype: str,
        model: str,
        buffer: str,
        ttft: float | None,
        elapsed: float,
        cost: float,
    ) -> None:
        agent.last_response.update({"q": q, "qtype": qtype, "model": model, "text": buffer})
        self.session_cost += cost
        entry = {
            "ts": datetime.now().strftime("%H:%M"),
            "qtype": qtype,
            "model": model,
            "q": q,
            "text": buffer,
            "spoken": False,  # Phase 1 will set True for STT-sourced questions
        }
        self.q_log.append(entry)
        self._refresh_qlog()
        self.refresh_status(ttft=ttft, streaming_label="")
        self._autosave()

    def _refresh_qlog(self) -> None:
        lst = self.query_one("#qlog-list", ListView)
        lst.clear()
        for entry in reversed(self.q_log):
            icon = "🎙" if entry["spoken"] else "  "
            short = entry["q"][:40] + ("…" if len(entry["q"]) > 40 else "")
            lst.append(ListItem(Label(f"{entry['ts']} {icon} [{entry['qtype'][:5]}] {short}")))

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        idx = event.list_view.index
        if idx is None:
            return
        # q_log is appended; sidebar shows reversed
        entries = list(reversed(self.q_log))
        if 0 <= idx < len(entries):
            entry = entries[idx]
            self.query_one("#main-md", Markdown).update(
                f"_replaying:_ **{entry['q']}**\n\n{entry['text']}"
            )

    # ─── bindings ───────────────────────────────────────────────────────

    def action_toggle_sidebar(self) -> None:
        if self.has_class("narrow"):
            self.remove_class("narrow")
        else:
            self.add_class("narrow")

    def action_toggle_job(self) -> None:
        panel = self.query_one("#job", JobPanel)
        panel.expanded = not panel.expanded
        panel.refresh_from_disk()


# ─── entry point ────────────────────────────────────────────────────────

def main() -> None:
    InterviewAssistApp().run()


if __name__ == "__main__":
    main()
