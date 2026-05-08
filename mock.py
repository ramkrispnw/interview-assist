"""Mock interview engine — question generation, grading, rollup.

Pure functions; state lives on the TUI App. Each function makes one Sonnet call.
The 'ideal answer' reveal uses agent.stream_claude_answer() directly — no new
prompt machinery, just the existing pipeline.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Optional

import agent
from prompts import (
    MOCK_QGEN_PROMPT,
    MOCK_GRADE_PROMPT,
    MOCK_ROLLUP_PROMPT,
    MOCK_NARRATE_GRADE_PROMPT,
)


# ─── data model ─────────────────────────────────────────────────────────

@dataclass
class NarrationAttempt:
    """One attempt at reading the ideal answer aloud. Multiple per Answer ok —
    users iterate to drill delivery."""
    transcript: str
    score: int = 0
    coverage: int = 0
    pacing: int = 0
    polish: int = 0
    feedback: list = field(default_factory=list)
    seconds_taken: float = 0.0

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Answer:
    q: str
    qtype: str
    user_answer: str
    score: int = 0
    feedback: list = field(default_factory=list)
    ideal: str = ""
    seconds_taken: float = 0.0
    skipped: bool = False
    narrations: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class MockState:
    active: bool = False
    questions: list = field(default_factory=list)
    qtypes: list = field(default_factory=list)
    answers: list = field(default_factory=list)
    current_index: int = 0
    started_at: Optional[datetime] = None
    per_q_seconds: Optional[int] = None
    mode: str = "spoken"
    job_label: str = ""
    # /narrate self-eval loop — when narrating, the next STT final goes to the
    # narration grader for the question at narrating_idx (defaults to last graded)
    narrating: bool = False
    narrating_idx: Optional[int] = None

    @property
    def total(self) -> int:
        return len(self.questions)

    @property
    def current_q(self) -> Optional[str]:
        if 0 <= self.current_index < self.total:
            return self.questions[self.current_index]
        return None

    @property
    def current_qtype(self) -> Optional[str]:
        if 0 <= self.current_index < self.total:
            return self.qtypes[self.current_index]
        return None

    @property
    def is_done(self) -> bool:
        return self.current_index >= self.total

    @property
    def avg_score(self) -> float:
        scored = [a.score for a in self.answers if not a.skipped]
        return sum(scored) / len(scored) if scored else 0.0

    def to_dict(self) -> dict:
        return {
            "active": self.active,
            "questions": list(self.questions),
            "qtypes": list(self.qtypes),
            "answers": [a.to_dict() for a in self.answers],
            "current_index": self.current_index,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "per_q_seconds": self.per_q_seconds,
            "mode": self.mode,
            "job_label": self.job_label,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "MockState":
        s = cls()
        s.active = bool(d.get("active", False))
        s.questions = list(d.get("questions", []))
        s.qtypes = list(d.get("qtypes", []))
        s.answers = []
        for a in d.get("answers", []):
            narrations = [NarrationAttempt(**n) for n in a.get("narrations", [])]
            payload = {k: v for k, v in a.items() if k != "narrations"}
            ans = Answer(**payload)
            ans.narrations = narrations
            s.answers.append(ans)
        s.current_index = int(d.get("current_index", 0))
        ts = d.get("started_at")
        s.started_at = datetime.fromisoformat(ts) if ts else None
        s.per_q_seconds = d.get("per_q_seconds")
        s.mode = d.get("mode", "spoken")
        s.job_label = d.get("job_label", "")
        s.narrating = bool(d.get("narrating", False))
        s.narrating_idx = d.get("narrating_idx")
        return s


# ─── helpers ────────────────────────────────────────────────────────────

def _strip_fences(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```\w*\n", "", text)
        text = re.sub(r"\n```$", "", text)
    return text


def _extract_json_array(text: str) -> str:
    text = _strip_fences(text)
    if "[" in text:
        start = text.index("[")
        end = text.rfind("]")
        if end > start:
            return text[start : end + 1]
    return text


def _extract_json_object(text: str) -> str:
    text = _strip_fences(text)
    if "{" in text:
        start = text.index("{")
        end = text.rfind("}")
        if end > start:
            return text[start : end + 1]
    return text


# ─── core API ───────────────────────────────────────────────────────────

def generate_questions(
    job_text: str,
    mix: str,
    n: int,
    avoid: Optional[list] = None,
    round_info: Optional[dict] = None,
) -> tuple[list, list]:
    """One Sonnet call. Returns (questions, qtypes). Raises on parse failure.

    `round_info` (optional): a single round dict from job_rounds.json. When provided,
    qgen tailors questions to that round's focus and qtype_mix."""
    avoid_block = ""
    if avoid:
        items = "\n".join(f"- {q}" for q in avoid[:20])
        avoid_block = f"\n\nAVOID near-duplicates of these recent questions:\n{items}"

    round_context = ""
    if round_info:
        mix_str = ", ".join(f"{k}={v}" for k, v in round_info.get("qtype_mix", {}).items() if v)
        examples = "\n".join(f"  - {q}" for q in round_info.get("typical_questions", [])[:4])
        round_context = (
            f"\n\nROUND CONTEXT — questions MUST match this round's nature:\n"
            f"  Round: {round_info.get('name','?')}\n"
            f"  Duration: {round_info.get('duration_min','?')} min\n"
            f"  Focus: {round_info.get('focus','?')}\n"
            f"  Format: {round_info.get('format','?')}\n"
            f"  Required qtype mix: {mix_str or '(use mixed)'}\n"
            f"  Typical questions in this round (style references):\n{examples or '  (none provided)'}"
        )

    prompt = MOCK_QGEN_PROMPT.format(
        job_text=job_text or "(no job context — generate generically tailored questions for a senior PMM)",
        round_context=round_context,
        mix=mix,
        n=n,
        avoid=avoid_block,
    )
    resp = agent.get_client().messages.create(
        model=agent.SONNET,
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    text = _extract_json_array(resp.content[0].text)
    items = json.loads(text)
    questions = [item["question"] for item in items]
    qtypes = [item.get("type", "behavioral") for item in items]
    return questions, qtypes


def grade(
    q: str,
    qtype: str,
    user_answer: str,
    corpus: str,
    model: str,
    mode: str = "typed",
    seconds_taken: float = 0.0,
    time_budget: Optional[int] = None,
) -> Answer:
    """One Sonnet call. Grades user_answer; caller fills .ideal afterward."""
    pacing = ""
    if time_budget:
        pacing = (
            f"\n\nUser took {seconds_taken:.0f}s vs {time_budget}s budget. "
            "Factor pacing in (don't dock more than 1pt for overrun)."
        )
    if mode == "spoken":
        pacing += (
            "\n\nThis is a Deepgram STT transcript — be lenient on minor mishearing "
            "and filler words ('um','uh','so'). Score pacing if relevant."
        )

    prompt = MOCK_GRADE_PROMPT.format(
        q=q, qtype=qtype, user_answer=user_answer, corpus=corpus[:50_000], pacing=pacing
    )
    resp = agent.get_client().messages.create(
        model=model,
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )
    text = _extract_json_object(resp.content[0].text)
    data = json.loads(text)
    return Answer(
        q=q,
        qtype=qtype,
        user_answer=user_answer,
        score=int(data.get("score", 5)),
        feedback=list(data.get("feedback", [])),
        seconds_taken=seconds_taken,
    )


def rollup(state: MockState, job_label: str) -> str:
    """Synthesizes a session report. Returns markdown."""
    if not state.answers:
        return "# Mock complete\n\n_(no answered questions)_"

    answers_block_parts = []
    for i, a in enumerate(state.answers):
        if a.skipped:
            answers_block_parts.append(
                f"### Q{i+1} [{a.qtype}] · SKIPPED\nQ: {a.q}"
            )
            continue
        snippet = a.user_answer[:500] + ("…" if len(a.user_answer) > 500 else "")
        fb = " · ".join(a.feedback) if a.feedback else "(no feedback)"
        answers_block_parts.append(
            f"### Q{i+1} [{a.qtype}] · score {a.score}/10 · {a.seconds_taken:.0f}s\n"
            f"Q: {a.q}\n\n"
            f"User: {snippet}\n\n"
            f"Feedback: {fb}"
        )
    answers_block = "\n\n".join(answers_block_parts)

    prompt = MOCK_ROLLUP_PROMPT.format(
        job_label=job_label or "(no job set)",
        answers=answers_block,
        avg=f"{state.avg_score:.1f}",
        n=len([a for a in state.answers if not a.skipped]),
    )
    resp = agent.get_client().messages.create(
        model=agent.SONNET,
        max_tokens=2500,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text.strip()


# ─── time budget defaults (v2) ──────────────────────────────────────────

DEFAULT_TIME_BUDGETS = {
    "intro": 120,
    "behavioral": 120,
    "conversational": 60,
    "case": 480,
    "estimation": 300,
    "metrics": 300,
    "product_sense": 360,
    "technical": 360,
}


def grade_narration(
    ideal: str, narration: str, qtype: str, seconds_taken: float, model: str
) -> NarrationAttempt:
    """Grade how well the user delivered the ideal answer aloud.
    Three sub-scores (coverage, pacing, polish) plus a holistic score."""
    # Approx target — spoken English averages ~17 chars/sec at interview pace.
    target_seconds = max(60.0, len(ideal) / 17.0)
    pacing_note = (
        f"Target ≈ {target_seconds:.0f}s; user took {seconds_taken:.0f}s "
        f"({(seconds_taken / target_seconds * 100) if target_seconds else 100:.0f}% of target)."
    )
    prompt = MOCK_NARRATE_GRADE_PROMPT.format(
        qtype=qtype, ideal=ideal, narration=narration, pacing=pacing_note
    )
    resp = agent.get_client().messages.create(
        model=model, max_tokens=1200,
        messages=[{"role": "user", "content": prompt}],
    )
    text = _extract_json_object(resp.content[0].text)
    data = json.loads(text)
    return NarrationAttempt(
        transcript=narration,
        score=int(data.get("score", 5)),
        coverage=int(data.get("coverage", 5)),
        pacing=int(data.get("pacing", 5)),
        polish=int(data.get("polish", 5)),
        feedback=list(data.get("feedback", [])),
        seconds_taken=seconds_taken,
    )


def time_budget_for(qtype: str, override: Optional[int] = None) -> Optional[int]:
    """Return the per-Q time budget in seconds. None = no timer.
    `override` is the value passed to /mock start ... time=NNN; if set, applies to all."""
    if override is None:
        return None
    if override == 0:
        return None
    return override or DEFAULT_TIME_BUDGETS.get(qtype, 240)
