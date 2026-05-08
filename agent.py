"""Interview assist — Phase 0 with per-type model routing.

Each question type (behavioral, case, estimation, metrics, product_sense,
technical, conversational, classify) has its own model. Set them with /route.
Apply a preset across all types with /mode.

Cloud models start with `claude-`. Anything else routes through Ollama.
Settings persist to cache/settings.json.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterator

import questionary
from anthropic import Anthropic
from dotenv import load_dotenv
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from rich.table import Table

import local as local_mod
from prompts import (
    SYSTEM_PROMPT,
    CLASSIFY_PROMPT,
    LOCAL_BEHAVIORAL_PROMPT,
    LOCAL_CONVERSATIONAL_PROMPT,
    LOCAL_INTRO_PROMPT,
    BEHAVIORAL_STRICT_ADDENDUM,
    ROUNDS_RESEARCH_PROMPT,
    ROUNDS_PARSE_PROMPT,
)

load_dotenv()
console = Console()

# Lazy client — defers init so the module imports cleanly without a key set.
# Re-creates the client when the key changes (so /key in the TUI takes effect
# without restarting). Use get_client() everywhere instead of a module-level handle.
_client_cache: dict = {}


def has_anthropic_key() -> bool:
    return bool(os.environ.get("ANTHROPIC_API_KEY", "").strip())


def get_client() -> Anthropic:
    key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Use /key in the TUI to set it, or "
            "edit .env with a key from console.anthropic.com/settings/keys."
        )
    if _client_cache.get("key") != key:
        _client_cache["client"] = Anthropic(api_key=key)
        _client_cache["key"] = key
    return _client_cache["client"]


def save_anthropic_key(key: str) -> None:
    """Persist key to .env and update the in-process environment.
    The next get_client() call picks it up automatically."""
    from dotenv import set_key
    key = key.strip()
    env_path = ROOT / ".env"
    if not env_path.exists():
        env_path.write_text("")
    set_key(str(env_path), "ANTHROPIC_API_KEY", key)
    os.environ["ANTHROPIC_API_KEY"] = key

ROOT = Path(__file__).parent
PREP_DIR = ROOT / "prep"
FRAMEWORKS_DIR = ROOT / "frameworks"
REFERENCES_DIR = ROOT / "references"
SETTINGS_FILE = ROOT / "cache" / "settings.json"
JOB_CONTEXT_FILE = ROOT / "cache" / "job_context.json"
JOB_ROUNDS_FILE = ROOT / "cache" / "job_rounds.json"
MANIFEST_FILE = ROOT / "cache" / "story_manifest.json"

HAIKU = "claude-haiku-4-5-20251001"
SONNET = "claude-sonnet-4-6"
OPUS = "claude-opus-4-7"

QUESTION_TYPES = (
    "classify",
    "intro",
    "behavioral",
    "conversational",
    "case",
    "estimation",
    "metrics",
    "product_sense",
    "technical",
)

# Each preset is a complete routing table. /mode <preset> applies it.
PRESETS: dict[str, dict[str, str]] = {
    "cloud_fast": {
        "classify": HAIKU,
        "intro": HAIKU,
        "behavioral": HAIKU,
        "conversational": HAIKU,
        "case": SONNET,
        "estimation": SONNET,
        "metrics": SONNET,
        "product_sense": SONNET,
        "technical": SONNET,
    },
    "claude_only": {
        "classify": HAIKU,
        "intro": SONNET,
        "behavioral": SONNET,
        "conversational": SONNET,
        "case": SONNET,
        "estimation": SONNET,
        "metrics": SONNET,
        "product_sense": SONNET,
        "technical": SONNET,
    },
    "hybrid": {
        "classify": HAIKU,
        "intro": "qwen2.5:7b-instruct",
        "behavioral": "qwen2.5:7b-instruct",
        "conversational": "qwen2.5:7b-instruct",
        "case": SONNET,
        "estimation": SONNET,
        "metrics": SONNET,
        "product_sense": SONNET,
        "technical": SONNET,
    },
    "local_only": {t: "qwen2.5:7b-instruct" for t in QUESTION_TYPES},
}

DEFAULT_MODE = "cloud_fast"
LOCAL_PROMPT_TYPES = {"behavioral", "conversational"}  # types that use local-style prompts when routed local

# Tracks the most recent response so /refine can critique and regenerate it.
last_response: dict = {"q": None, "qtype": None, "model": None, "text": ""}


def _read_settings() -> dict:
    if SETTINGS_FILE.exists():
        try:
            return json.loads(SETTINGS_FILE.read_text())
        except Exception:
            return {}
    return {}


def _write_settings(s: dict) -> None:
    SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS_FILE.write_text(json.dumps(s, indent=2))


def get_mode() -> str:
    return _read_settings().get("mode", DEFAULT_MODE)


def get_models() -> dict[str, str]:
    """Effective routing table. Preset defaults + per-type overrides."""
    s = _read_settings()
    mode = s.get("mode", DEFAULT_MODE)
    base = PRESETS.get(mode, PRESETS[DEFAULT_MODE]).copy()
    overrides = s.get("models", {})
    if isinstance(overrides, dict):
        for t, m in overrides.items():
            if t in QUESTION_TYPES and isinstance(m, str):
                base[t] = m
    return base


def set_route(qtype: str, model: str) -> None:
    s = _read_settings()
    s.setdefault("models", {})[qtype] = model
    _write_settings(s)


def apply_preset(name: str) -> None:
    s = _read_settings()
    s["mode"] = name
    s.pop("models", None)  # clear per-type overrides
    _write_settings(s)


def is_local_model(model: str) -> bool:
    return not model.startswith("claude-")


def get_job_context() -> dict | None:
    if JOB_CONTEXT_FILE.exists():
        try:
            return json.loads(JOB_CONTEXT_FILE.read_text())
        except Exception:
            return None
    return None


def save_job_context(label: str, text: str) -> None:
    JOB_CONTEXT_FILE.parent.mkdir(parents=True, exist_ok=True)
    JOB_CONTEXT_FILE.write_text(json.dumps({"label": label, "text": text}, indent=2))


def clear_job_context() -> None:
    if JOB_CONTEXT_FILE.exists():
        JOB_CONTEXT_FILE.unlink()
    # Rounds are tied to the job — clear them too so they don't apply to a new role.
    clear_job_rounds()


def get_job_rounds() -> dict | None:
    """Returns the saved rounds payload {label, source, source_url, rounds: [...]} or None."""
    if JOB_ROUNDS_FILE.exists():
        try:
            return json.loads(JOB_ROUNDS_FILE.read_text())
        except Exception:
            return None
    return None


def save_job_rounds(label: str, source: str, rounds: list, source_url: str = "") -> None:
    JOB_ROUNDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "label": label,
        "source": source,  # "ai_research" | "user_provided" | "url"
        "source_url": source_url,
        "rounds": rounds,
    }
    JOB_ROUNDS_FILE.write_text(json.dumps(payload, indent=2))


def clear_job_rounds() -> None:
    if JOB_ROUNDS_FILE.exists():
        JOB_ROUNDS_FILE.unlink()


def _strip_json_array(text: str) -> str:
    """Tolerant unwrap of a JSON array embedded in possibly-fenced LLM output."""
    import re as _re
    text = text.strip()
    if text.startswith("```"):
        text = _re.sub(r"^```\w*\n", "", text)
        text = _re.sub(r"\n```$", "", text)
    if "[" in text:
        start = text.index("[")
        end = text.rfind("]")
        if end > start:
            text = text[start : end + 1]
    return text


def research_rounds(job_text: str) -> list:
    """Sonnet generates likely interview rounds from the JD using its training knowledge.
    Returns the parsed rounds list or raises on failure."""
    if not job_text.strip():
        raise ValueError("no job context — /job set first")
    prompt = ROUNDS_RESEARCH_PROMPT.format(job_text=job_text[:30_000])
    resp = get_client().messages.create(
        model=SONNET,
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}],
    )
    text = _strip_json_array(resp.content[0].text)
    return json.loads(text)


def parse_rounds_text(source_text: str, job_text: str) -> list:
    """Parse user-pasted recruiter info / URL-fetched content into structured rounds.
    Returns the parsed rounds list or raises on failure."""
    if not source_text.strip():
        raise ValueError("source text is empty")
    prompt = ROUNDS_PARSE_PROMPT.format(
        source_text=source_text[:30_000],
        job_text=(job_text or "(no job context set)")[:10_000],
    )
    resp = get_client().messages.create(
        model=SONNET,
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}],
    )
    text = _strip_json_array(resp.content[0].text)
    return json.loads(text)


def _label_for_job(text: str) -> str:
    """Use Haiku to generate a short 'Company — Role' label for display."""
    try:
        resp = get_client().messages.create(
            model=HAIKU,
            max_tokens=80,
            messages=[{
                "role": "user",
                "content": (
                    "From this job context, return ONLY a short label like "
                    "'Company — Role' (e.g. 'Apollo GraphQL — Principal PMM'). "
                    "No quotes, no preamble, no other text.\n\n" + text[:4000]
                ),
            }],
        )
        return resp.content[0].text.strip().strip("'\"")
    except Exception:
        return "Saved job context"


def _fetch_url(url: str) -> str | None:
    """Best-effort fetch of a job posting URL. Returns extracted text or None."""
    import urllib.request
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
    except Exception as e:
        console.print(f"[yellow]Couldn't fetch URL ({e}); using URL as context.[/yellow]")
        return None
    try:
        extract = get_client().messages.create(
            model=HAIKU,
            max_tokens=2000,
            messages=[{
                "role": "user",
                "content": (
                    "Extract the job description from this HTML. Output clean markdown "
                    "with sections: Company, Role, Location, Description, Requirements, "
                    "Bonus. If a section isn't present, omit it.\n\n" + html[:80000]
                ),
            }],
        )
        return extract.content[0].text.strip()
    except Exception as e:
        console.print(f"[yellow]Couldn't parse fetched HTML ({e}); using URL as context.[/yellow]")
        return None


def prompt_for_job_context() -> None:
    """Run at startup. Either keeps existing context, replaces it, or skips."""
    existing = get_job_context()
    if existing:
        console.print(f"\n[bold]📋 Job context on file:[/bold] [cyan]{existing['label']}[/cyan]")
        choice = questionary.select(
            "Use this for tailoring responses?",
            choices=[
                "Keep current",
                "Replace with new",
                "Clear (proceed without job context)",
            ],
            default="Keep current",
        ).ask()
        if choice == "Keep current" or choice is None:
            return
        if choice == "Clear (proceed without job context)":
            clear_job_context()
            console.print("[dim]job context cleared.[/dim]")
            return
        # Fall through to capture new

    console.print("\n[bold]📋 Job context[/bold] (helps tailor assists to a specific role)")
    console.print("[dim]Paste a job-posting URL OR the full JD text. Submit with ESC+Enter. Empty = skip.[/dim]")
    raw = questionary.text(
        "Job URL or JD text:",
        multiline=True,
    ).ask()
    if not raw or not raw.strip():
        console.print("[dim]proceeding without job context.[/dim]")
        return

    text = raw.strip()
    looks_like_url = text.startswith(("http://", "https://")) and " " not in text and "\n" not in text
    if looks_like_url:
        console.print("[dim]fetching JD from URL...[/dim]")
        fetched = _fetch_url(text)
        if fetched:
            text = f"Source URL: {text}\n\n{fetched}"

    console.print("[dim]labeling...[/dim]")
    label = _label_for_job(text)
    save_job_context(label, text)
    console.print(f"[green]✓ saved: {label}[/green]")


def is_interactive() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


def list_local_models() -> list[str]:
    try:
        r = subprocess.run(
            ["ollama", "list"], capture_output=True, text=True, timeout=5
        )
        names = []
        for line in r.stdout.splitlines()[1:]:
            parts = line.split()
            if parts and parts[0]:
                name = parts[0]
                if "embed" in name.lower():
                    continue  # skip embedding models — not for chat
                names.append(name)
        return names
    except Exception:
        return []


def model_choices() -> list[tuple[str, str]]:
    """Returns list of (label, model_name) for the picker."""
    cloud = [
        (f"☁  {HAIKU}  (Haiku 4.5 — fast, cheap)", HAIKU),
        (f"☁  {SONNET}  (Sonnet 4.6 — balanced)", SONNET),
        (f"☁  {OPUS}  (Opus 4.7 — best reasoning, costliest)", OPUS),
    ]
    local = [(f"🖥  {n}  (local Ollama)", n) for n in list_local_models()]
    return cloud + local


def pick_model_interactive(qtype: str, current: str) -> str | None:
    """Show a dropdown to pick a model. Returns chosen model name or None if cancelled."""
    choices = model_choices()
    labels = [c[0] for c in choices]
    custom_label = "✎  Custom (type a model name)…"
    cancel_label = "✗  Cancel"
    labels.extend([custom_label, cancel_label])

    default = next((label for label, name in choices if name == current), None)
    answer = questionary.select(
        f"Pick model for [{qtype}]  current: {current}",
        choices=labels,
        default=default,
        use_shortcuts=False,
    ).ask()

    if answer is None or answer == cancel_label:
        return None
    if answer == custom_label:
        custom = questionary.text("Model name (e.g. claude-sonnet-4-6, phi4):").ask()
        return custom.strip() if custom and custom.strip() else None
    for label, name in choices:
        if label == answer:
            return name
    return None


def needs_local_index() -> bool:
    return any(is_local_model(m) for m in get_models().values())


def load_corpus() -> str:
    parts = []
    for d, label in [
        (FRAMEWORKS_DIR, "FRAMEWORK"),
        (REFERENCES_DIR, "REFERENCE"),
        (PREP_DIR, "PREP"),
    ]:
        if not d.exists():
            continue
        files = sorted(list(d.glob("**/*.md")) + list(d.glob("**/*.txt")))
        for f in files:
            parts.append(f'<{label} name="{f.name}">\n{f.read_text()}\n</{label}>')
    return "\n\n".join(parts)


def classify(question: str) -> str:
    classifier_model = get_models().get("classify", HAIKU)
    valid = {"behavioral", "case", "estimation", "metrics", "product_sense", "technical", "conversational", "intro"}
    if is_local_model(classifier_model):
        try:
            buf = "".join(local_mod.stream_local(
                "Classify the interview question. Respond with EXACTLY ONE WORD: behavioral, case, estimation, metrics, product_sense, technical, conversational, or intro. Use 'intro' for resume-walkthrough/self-introduction prompts. Nothing else.",
                question,
                max_tokens=8,
                model=classifier_model,
            ))
            word = buf.strip().lower().split()[0] if buf.strip() else "behavioral"
            if word in valid:
                return word
        except Exception:
            pass
        # local failed — fallback to Haiku
        classifier_model = HAIKU
    resp = get_client().messages.create(
        model=classifier_model,
        max_tokens=10,
        messages=[{"role": "user", "content": CLASSIFY_PROMPT.format(question=question)}],
    )
    word = resp.content[0].text.strip().lower().split()[0]
    return word if word in valid else "behavioral"


def render_stream(token_iter: Iterator[str], on_first_token=None) -> str:
    buffer = ""
    with Live(
        Markdown(""),
        console=console,
        refresh_per_second=8,
        vertical_overflow="visible",
    ) as live:
        for text in token_iter:
            if not buffer and on_first_token:
                on_first_token()
            buffer += text
            live.update(Markdown(buffer))
    return buffer


def stream_local_answer(
    question: str, qtype: str, chunks: list[dict], embeddings, model: str
) -> tuple[list[dict], Iterator[str]]:
    """Pure pipeline: returns (retrieved_chunks, token_iter). No rendering, no console output.
    The TUI consumes the iterator directly; the CLI wraps it via answer_local."""
    # Behavioral and intro both lean heavily on resume/story content — use the same kind filter.
    kind_filter = {"story"} if qtype in ("behavioral", "intro") else None
    retrieved = local_mod.retrieve(question, chunks, embeddings, k=5, kind_filter=kind_filter)
    if not retrieved:
        retrieved = local_mod.retrieve(question, chunks, embeddings, k=5, kind_filter=None)
    ctx = local_mod.format_context(retrieved)

    if qtype == "behavioral":
        sys_prompt = LOCAL_BEHAVIORAL_PROMPT.format(context=ctx)
    elif qtype == "intro":
        sys_prompt = LOCAL_INTRO_PROMPT.format(context=ctx)
    elif qtype == "conversational":
        sys_prompt = LOCAL_CONVERSATIONAL_PROMPT.format(context=ctx)
    else:
        sys_prompt = SYSTEM_PROMPT + f"\n\n=== TOP CHUNKS FROM RAM'S CORPUS ===\n{ctx}"

    job = get_job_context()
    if job:
        sys_prompt = (
            f"=== JOB CONTEXT — tailor your assist to THIS role ===\n"
            f"Label: {job['label']}\n{job['text']}\n\n"
            + sys_prompt
        )

    if qtype == "behavioral":
        manifest = get_manifest()
        sys_prompt = sys_prompt + "\n\n" + BEHAVIORAL_STRICT_ADDENDUM.format(manifest=format_manifest(manifest))

    return retrieved, local_mod.stream_local(
        sys_prompt, f"Question: {question}", max_tokens=8000, model=model
    )


def answer_local(question: str, qtype: str, chunks: list[dict], embeddings, model: str) -> str:
    """CLI rendering wrapper. TUI uses stream_local_answer directly."""
    retrieved, token_iter = stream_local_answer(question, qtype, chunks, embeddings, model)
    sources = [f'{r["source"]}({r.get("kind","?")})' for r in retrieved]
    console.print(f"[dim]retrieved: {', '.join(sources)}[/dim]")

    t0 = time.time()
    ttft = [None]

    def mark():
        ttft[0] = time.time() - t0

    text = render_stream(token_iter, on_first_token=mark)
    elapsed = time.time() - t0
    ttft_str = f"{ttft[0]:.2f}s" if ttft[0] is not None else "n/a"
    console.print(f"[dim]LOCAL ({model}) · ttft {ttft_str} · total {elapsed:.2f}s · $0[/dim]")
    return text


def stream_claude_answer(
    question: str, qtype: str, corpus: str, model: str
) -> Iterator[str]:
    """Pure token generator. No rendering, no timing, no console output.
    The TUI consumes this directly; the CLI wraps it via answer_claude."""
    user_msg = (
        f"=== QUESTION TYPE: {qtype.upper()} ===\n"
        f"You MUST use the `{qtype}` format defined in the system prompt — NOT the intro format "
        f"unless qtype is literally `intro`. The corpus contains prep docs (some titled like "
        f"'<Company> Interview Intro Response') — those are REFERENCE FACTS for retrieving real "
        f"metrics and story names, NOT templates to paste. Synthesize a fresh response.\n\n"
        f"=== INTERVIEWER QUESTION ===\n"
        f"{question}\n\n"
        f"=== RESPOND USING THE {qtype.upper()} FORMAT ==="
    )

    job = get_job_context()
    system_blocks = [{"type": "text", "text": SYSTEM_PROMPT}]
    if job:
        system_blocks.append({
            "type": "text",
            "text": (
                "=== JOB CONTEXT — tailor your assist to THIS role; lean on stories, "
                "frameworks, and angles that map to the company's stated needs and the "
                "role's keywords ===\n"
                f"Label: {job['label']}\n{job['text']}"
            ),
        })
    system_blocks.append({
        "type": "text",
        "text": f"=== USER'S CORPUS ===\n{corpus}",
        "cache_control": {"type": "ephemeral"},
    })
    if qtype == "behavioral":
        manifest = get_manifest()
        system_blocks.append({
            "type": "text",
            "text": BEHAVIORAL_STRICT_ADDENDUM.format(manifest=format_manifest(manifest)),
        })

    with get_client().messages.stream(
        model=model,
        max_tokens=16000,
        system=system_blocks,
        messages=[{"role": "user", "content": user_msg}],
    ) as stream:
        yield from stream.text_stream


def answer_claude(question: str, qtype: str, corpus: str, model: str) -> str:
    """CLI rendering wrapper. TUI uses stream_claude_answer directly."""
    t0 = time.time()
    ttft = [None]

    def gen():
        for text in stream_claude_answer(question, qtype, corpus, model):
            if ttft[0] is None:
                ttft[0] = time.time() - t0
            yield text

    text = render_stream(gen())
    elapsed = time.time() - t0
    ttft_str = f"{ttft[0]:.2f}s" if ttft[0] is not None else "n/a"
    short = "HAIKU" if "haiku" in model else "OPUS" if "opus" in model else "SONNET"
    console.print(f"[dim]{short} ({model}) · ttft {ttft_str} · total {elapsed:.2f}s[/dim]")
    return text


def find_resume_truth() -> Path | None:
    """Most recently modified resume_*.md file. The audit's source of truth."""
    resumes = sorted(
        list(PREP_DIR.glob("resume_*.md")),
        key=lambda f: f.stat().st_mtime,
        reverse=True,
    )
    return resumes[0] if resumes else None


def _build_manifest_from_corpus() -> list[dict]:
    """One-shot Haiku call: scan all story-kind files and produce a deduped manifest."""
    files = find_story_files()
    if not files:
        return []
    corpus_text = "\n\n".join(
        f"=== FILE: {f.name} ===\n{f.read_text()}" for f in files
    )

    extract_prompt = """Extract a manifest of all DISTINCT interview stories from the user's prep corpus below.

For each story, return JSON with:
- title: short clear title (e.g., "Building FeedHub at Cruise", "Seller Assistant Launch Failure"). Use the title that appears in the corpus, or write a clean canonical title if needed.
- company: the company where it happened (one of: Meta Reality Labs, TikTok Shop, Cruise, Meta Platforms, Amazon, ZS Associates, Independent)
- best_for: array of 2-3 competency tags (leadership, scale, conflict, failure, ambiguity, customer-obsession, data-driven, ownership, exec-influence, build-from-zero, prioritization, etc.)
- headline_metric: the single most memorable quantified result (e.g., "+10% QoQ trip ratings", "$200M → $1B run-rate", "+40% adoption, -20% CPO")
- summary: 1-line description so a human can recognize the story

DEDUPE: if the same story appears across multiple files (e.g., FeedHub appears in both story_feedhub_*.md and parloa_interview_brief.md), list it ONCE.

EXCLUDE: framework explanations, prep notes that aren't stories, mock interview feedback, generic question banks.

Output ONLY a JSON array. No markdown fences, no preamble:

[
  {"title": "...", "company": "...", "best_for": ["..."], "headline_metric": "...", "summary": "..."},
  ...
]"""

    try:
        resp = get_client().messages.create(
            model=SONNET,
            max_tokens=8000,
            messages=[{
                "role": "user",
                "content": extract_prompt + "\n\n" + corpus_text[:180000],
            }],
        )
        text = resp.content[0].text.strip()
        if text.startswith("```"):
            import re as _re
            text = _re.sub(r"^```\w*\n", "", text)
            text = _re.sub(r"\n```$", "", text)
        # Tolerate trailing junk after the JSON array
        if "[" in text:
            start = text.index("[")
            end = text.rfind("]")
            if end > start:
                text = text[start : end + 1]
        return json.loads(text)
    except Exception as e:
        console.print(f"[yellow]manifest build failed ({e}); behavioral will run without strict allow-list[/yellow]")
        return []


def get_manifest(force_refresh: bool = False) -> list[dict]:
    if not force_refresh and MANIFEST_FILE.exists():
        try:
            return json.loads(MANIFEST_FILE.read_text())
        except Exception:
            pass
    manifest = _build_manifest_from_corpus()
    if manifest:
        MANIFEST_FILE.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST_FILE.write_text(json.dumps(manifest, indent=2))
    return manifest


def format_manifest(manifest: list[dict]) -> str:
    if not manifest:
        return "(no stories indexed; behavioral may invent — flag any output that doesn't cite a real corpus story)"
    lines = []
    for i, s in enumerate(manifest, 1):
        tags = ", ".join(s.get("best_for", []))
        lines.append(
            f"{i}. **{s.get('title','?')}** | {s.get('company','?')} | tags: {tags} | metric: {s.get('headline_metric','?')}"
            + (f" — {s['summary']}" if s.get("summary") else "")
        )
    return "\n".join(lines)


def cmd_manifest(refresh: bool = False) -> None:
    if refresh:
        if MANIFEST_FILE.exists():
            MANIFEST_FILE.unlink()
        console.print("[dim]rebuilding story manifest from corpus...[/dim]")
    manifest = get_manifest(force_refresh=refresh)
    if not manifest:
        console.print("[yellow]no stories detected in prep/[/yellow]")
        return
    console.print(f"[bold]story manifest ({len(manifest)} stories)[/bold]")
    table = Table(show_header=True, header_style="bold")
    table.add_column("#", width=3)
    table.add_column("title", style="cyan")
    table.add_column("company", width=18)
    table.add_column("metric", style="dim")
    table.add_column("best for", style="dim")
    for i, s in enumerate(manifest, 1):
        table.add_row(
            str(i),
            s.get("title", "?"),
            s.get("company", "?"),
            s.get("headline_metric", "?"),
            ", ".join(s.get("best_for", []))[:40],
        )
    console.print(table)


def find_story_files(exclude: Path | None = None) -> list[Path]:
    """Story-kind files in prep/, by filename pattern."""
    out = []
    for f in sorted(PREP_DIR.glob("*.md")):
        if exclude and f == exclude:
            continue
        if local_mod._classify_source(f.name) == "story":
            out.append(f)
    return out


def cmd_audit() -> None:
    resume = find_resume_truth()
    if resume is None:
        console.print("[red]No resume_*.md in prep/ — add one as the source of truth.[/red]")
        return
    stories = find_story_files(exclude=resume)
    if not stories:
        console.print("[yellow]No story files to audit.[/yellow]")
        return

    console.print(f"[bold]Auditing {len(stories)} story files against [cyan]{resume.name}[/cyan][/bold]")
    console.print(f"[dim]Source of truth: {resume.name} (most recent resume by mtime)[/dim]")
    console.print(f"[dim]Auditing: {', '.join(f.name for f in stories)}[/dim]")
    console.print(f"[dim]This takes ~30–90 seconds.[/dim]\n")

    truth_text = resume.read_text()
    story_block = "\n\n".join(
        f'<story_file name="{f.name}">\n{f.read_text()}\n</story_file>'
        for f in stories
    )

    audit_system = f"""You are auditing a senior PMM's interview prep corpus for accuracy and quality.

# GROUND TRUTH (assume this resume is correct — Ram's most recent)
{truth_text}

# STORY FILES TO AUDIT
{story_block}

For every story you find across these files, evaluate:
1. **Contradictions with the resume** — metrics, dates, companies, project names, role titles, team sizes
2. **Missing STAR fields** — Situation, Task, Action(s), Result with metric
3. **Vague metrics or platitudes** — "improved engagement" vs "+18%"; "built trust" vs concrete actions
4. **Stale dates** — events older than ~3 years (today is 2026-05-06)
5. **Cross-story consistency** — same story told in multiple files with different numbers

Output as markdown:

## Overall Summary
<2–3 sentences on corpus health>

## Top Issues to Fix Before Interviews
1. <highest-impact issue, with file name and what's wrong>
2. ...
3. ...
4. ...
5. ...

## Per-Story Scorecard

| Story | File | Score 1-10 | Top Issue |
|---|---|---|---|
| ... | ... | ... | ... |

## Cross-File Inconsistencies
<list any case where the same story has different numbers across files; "none" if clean>

## Recommended Actions
<3–5 concrete edits, prioritized>

Be direct. This is a triage tool, not a celebration."""

    t0 = time.time()
    cache_dir = ROOT / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_path = cache_dir / f"audit_{int(t0)}.md"

    buffer = ""
    with Live(
        Markdown(""),
        console=console,
        refresh_per_second=6,
        vertical_overflow="visible",
    ) as live:
        with get_client().messages.stream(
            model=SONNET,
            max_tokens=16000,
            system=[{"type": "text", "text": audit_system}],
            messages=[{"role": "user", "content": "Run the audit now."}],
        ) as stream:
            for text in stream.text_stream:
                buffer += text
                live.update(Markdown(buffer))

    out_path.write_text(buffer)
    elapsed = time.time() - t0
    console.print(f"\n[dim]audit done in {elapsed:.1f}s · saved to {out_path.relative_to(ROOT)}[/dim]")


def cmd_refine(corpus: str) -> None:
    if not last_response.get("text"):
        console.print("[yellow]No previous response to refine. Ask a question first.[/yellow]")
        return

    q = last_response["q"]
    qtype = last_response["qtype"]
    prev = last_response["text"]
    model = last_response.get("model") or SONNET

    # Local models don't have full corpus context — refine routes to Sonnet for higher quality.
    if is_local_model(model):
        console.print("[dim]refine routes through Sonnet 4.6 (uses full cached corpus)[/dim]")
        model = SONNET

    refine_question = f"""[REFINE REQUEST]

The previous question was a {qtype} interview question:
"{q}"

You generated this assist:
---
{prev}
---

Critique the previous assist for:
1. **Coherence** — does the narrative flow logically?
2. **Sequencing** — are actions chronological and building (analyze → align → ship → measure)? No two actions should be variations of the same step.
3. **Linkage** — does each action plausibly lead to the result?
4. **Specificity** — are claims grounded in real metrics from the corpus? No invented numbers.
5. **Format compliance** — proper STAR or framework structure per system prompt.

Then output ONLY the refined version. No preamble, no "here's the refined version", no critique text — just the rewrite.
"""

    console.print(f"\n[bold cyan][refining last response → {model}][/bold cyan]\n")
    text = answer_claude(refine_question, qtype, corpus, model=model)
    last_response.update({"q": q, "qtype": qtype, "model": model, "text": text})


def print_help() -> None:
    console.print("[bold]commands[/bold]")
    console.print("  [cyan]/mode[/cyan]                          show current preset")
    console.print("  [cyan]/mode <name>[/cyan]                   apply preset: cloud_fast | claude_only | hybrid | local_only")
    console.print("  [cyan]/route[/cyan]                         show full routing table")
    console.print("  [cyan]/route <type>[/cyan]                  open dropdown for one type")
    console.print("  [cyan]/route <type> <model>[/cyan]          set one type's model directly")
    console.print("  [cyan]/route all <model>[/cyan]             set ALL types to a model")
    console.print("  [cyan]/configure[/cyan]                     walk through all 8 types with dropdowns")
    console.print("  [cyan]/audit[/cyan]                         audit prep stories against most-recent resume")
    console.print("  [cyan]/refine[/cyan]                        critique + regenerate the last response")
    console.print("  [cyan]/job[/cyan]                           show current job context (or 'clear', 'set')")
    console.print("  [cyan]/manifest[/cyan]                      show extracted story manifest (or 'rebuild')")
    console.print("  [cyan]/status[/cyan]                        mode + corpus + index")
    console.print("  [cyan]/help[/cyan]                          this help")
    console.print("  [cyan]quit[/cyan]                           exit")
    console.print()
    console.print("[dim]types: " + " · ".join(QUESTION_TYPES) + "[/dim]")


def print_routes() -> None:
    models = get_models()
    table = Table(show_header=True, header_style="bold")
    table.add_column("type", style="dim", width=16)
    table.add_column("model")
    table.add_column("loc", width=6)
    for t in QUESTION_TYPES:
        m = models[t]
        loc = "local" if is_local_model(m) else "cloud"
        color = "yellow" if loc == "local" else "cyan"
        table.add_row(t, f"[{color}]{m}[/{color}]", loc)
    console.print(table)


def print_status(corpus_chars: int, indexed: int) -> None:
    mode = get_mode()
    has_overrides = bool(_read_settings().get("models"))
    suffix = " [yellow](customized)[/yellow]" if has_overrides else ""
    console.print(f"[bold]preset:[/bold] [cyan]{mode}[/cyan]{suffix}")
    print_routes()
    if needs_local_index():
        console.print(f"[dim]corpus: {corpus_chars:,} chars · index: {indexed} chunks[/dim]")
    else:
        console.print(f"[dim]corpus: {corpus_chars:,} chars · no local index needed[/dim]")


def main() -> None:
    if not has_anthropic_key():
        if is_interactive():
            console.print("[yellow]No ANTHROPIC_API_KEY set.[/yellow]")
            console.print("[dim]Get one at console.anthropic.com/settings/keys[/dim]")
            key = questionary.password("Anthropic API key:").ask()
            if key and key.strip():
                save_anthropic_key(key.strip())
                console.print("[green]✓ saved to .env[/green]\n")
            else:
                console.print("[red]Skipping — most features will fail until you set one.[/red]\n")
        else:
            console.print("[red]Set ANTHROPIC_API_KEY in .env or run interactively.[/red]")
            return

    corpus = load_corpus()
    if not corpus.strip():
        console.print("[red]No docs in prep/ or frameworks/. Drop files in and rerun.[/red]")
        return

    chunks: list[dict] = []
    embeddings = None

    def ensure_index() -> bool:
        nonlocal chunks, embeddings
        if embeddings is not None:
            return True
        try:
            console.print("[dim]building local embedding index...[/dim]")
            chunks, embeddings = local_mod.build_index()
            return True
        except Exception as e:
            console.print(f"[yellow]local index failed ({e}); local routes will fall back to Sonnet[/yellow]")
            return False

    if needs_local_index():
        ensure_index()

    print_status(len(corpus), len(chunks))

    # Capture or confirm job context before the main loop.
    if is_interactive():
        try:
            prompt_for_job_context()
        except Exception as e:
            console.print(f"[yellow]job-context prompt skipped ({e})[/yellow]")
    else:
        job = get_job_context()
        if job:
            console.print(f"[dim]job context: {job['label']}[/dim]")

    console.print("\nType a question, [cyan]/help[/cyan] for commands, or [cyan]quit[/cyan].")

    while True:
        try:
            q = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not q:
            continue
        if q.lower() in {"quit", "exit", "q"}:
            break

        # slash commands
        if q.startswith("/"):
            parts = q[1:].strip().split()
            cmd = parts[0].lower() if parts else ""
            if cmd == "mode":
                if len(parts) == 1:
                    console.print(f"[bold]preset:[/bold] [cyan]{get_mode()}[/cyan]")
                    console.print("usage: [cyan]/mode cloud_fast | claude_only | hybrid | local_only[/cyan]")
                elif parts[1].lower() in PRESETS:
                    apply_preset(parts[1].lower())
                    console.print(f"[green]✓ preset → {parts[1].lower()}[/green]")
                    if needs_local_index() and embeddings is None:
                        ensure_index()
                else:
                    console.print(f"[red]invalid preset: {parts[1]}[/red] — valid: {', '.join(PRESETS.keys())}")
            elif cmd in ("route", "routes"):
                if len(parts) == 1:
                    print_routes()
                elif len(parts) == 2:
                    qtype = parts[1].lower()
                    if qtype not in QUESTION_TYPES:
                        console.print(f"[red]invalid type: {qtype}[/red] — valid: {', '.join(QUESTION_TYPES)}")
                    elif is_interactive():
                        # dropdown picker
                        current = get_models()[qtype]
                        chosen = pick_model_interactive(qtype, current)
                        if chosen:
                            set_route(qtype, chosen)
                            console.print(f"[green]✓ {qtype} → {chosen}[/green]")
                            if needs_local_index() and embeddings is None:
                                ensure_index()
                        else:
                            console.print("[dim]cancelled[/dim]")
                    else:
                        # non-TTY: show current
                        m = get_models()[qtype]
                        loc = "local" if is_local_model(m) else "cloud"
                        console.print(f"  {qtype}  →  [cyan]{m}[/cyan]  ({loc})")
                else:
                    qtype = parts[1].lower()
                    model = parts[2]
                    if qtype == "all":
                        for t in QUESTION_TYPES:
                            set_route(t, model)
                        console.print(f"[green]✓ all types → {model}[/green]")
                    elif qtype in QUESTION_TYPES:
                        set_route(qtype, model)
                        console.print(f"[green]✓ {qtype} → {model}[/green]")
                    else:
                        console.print(f"[red]invalid type: {qtype}[/red]")
                    if needs_local_index() and embeddings is None:
                        ensure_index()
            elif cmd == "configure":
                if not is_interactive():
                    console.print("[yellow]/configure needs an interactive terminal[/yellow]")
                else:
                    console.print("[dim]Walking through all 8 question types. Pick a model for each (or Cancel to stop early).[/dim]\n")
                    for qtype in QUESTION_TYPES:
                        current = get_models()[qtype]
                        chosen = pick_model_interactive(qtype, current)
                        if chosen is None:
                            console.print("[dim]configure stopped.[/dim]")
                            break
                        set_route(qtype, chosen)
                        console.print(f"[green]✓ {qtype} → {chosen}[/green]")
                    if needs_local_index() and embeddings is None:
                        ensure_index()
                    print_routes()
            elif cmd == "job":
                if len(parts) == 1:
                    job = get_job_context()
                    if job:
                        console.print(f"[bold]current job:[/bold] [cyan]{job['label']}[/cyan]")
                        snippet = job["text"][:400].replace("\n", " ")
                        console.print(f"[dim]{snippet}{'…' if len(job['text']) > 400 else ''}[/dim]")
                    else:
                        console.print("[dim]no job context. use [cyan]/job set[/cyan] to add one.[/dim]")
                elif parts[1].lower() == "clear":
                    clear_job_context()
                    console.print("[green]✓ job context cleared[/green]")
                elif parts[1].lower() == "set":
                    clear_job_context()
                    prompt_for_job_context()
                else:
                    console.print("[red]usage: /job  |  /job clear  |  /job set[/red]")
            elif cmd == "manifest":
                refresh = len(parts) > 1 and parts[1].lower() in ("rebuild", "refresh")
                try:
                    cmd_manifest(refresh=refresh)
                except Exception as e:
                    console.print(f"[red]manifest err: {e}[/red]")
            elif cmd == "audit":
                try:
                    cmd_audit()
                except Exception as e:
                    console.print(f"[red]audit err: {e}[/red]")
            elif cmd == "refine":
                try:
                    cmd_refine(corpus)
                except Exception as e:
                    console.print(f"[red]refine err: {e}[/red]")
            elif cmd in ("help", "?"):
                print_help()
            elif cmd == "status":
                print_status(len(corpus), len(chunks))
            else:
                console.print(f"[red]unknown command: /{cmd}[/red] — try /help")
            continue

        # question routing
        try:
            qtype = classify(q)
        except Exception as e:
            console.print(f"[red]classify err: {e}[/red]")
            qtype = "behavioral"

        models = get_models()
        model = models.get(qtype, SONNET)
        local = is_local_model(model)

        if local and embeddings is None:
            console.print(f"[yellow]{qtype} → {model} but no index built; falling back to {SONNET}[/yellow]")
            model = SONNET
            local = False

        short = "LOCAL" if local else ("HAIKU" if "haiku" in model else ("OPUS" if "opus" in model else "SONNET"))
        console.print(f"\n[bold cyan][{qtype} → {short}][/bold cyan]\n")

        try:
            if local:
                text = answer_local(q, qtype, chunks, embeddings, model=model)
            else:
                text = answer_claude(q, qtype, corpus, model=model)
            last_response.update({"q": q, "qtype": qtype, "model": model, "text": text})
        except Exception as e:
            console.print(f"[red]answer err: {e}[/red]")


if __name__ == "__main__":
    main()
