"""Optional AI advice on how to close the gaps. Off unless the user passes --ai.

Privacy: with --ai the CV text and the job posting are sent to the model. Without an API key
or the optional `anthropic` package, nothing is sent anywhere and the rule-based result is
all you get.
"""

from __future__ import annotations

import os
from typing import Callable, Optional

from .matcher import MatchResult

# advisor(cv_text, job_text, result, lang) -> advice text, or None on any failure
Advisor = Callable[[str, str, MatchResult, str], Optional[str]]

MODEL = "claude-haiku-5-5"
MAX_INPUT_CHARS = 6000
LANGUAGE_NAMES = {"en": "English", "tr": "Turkish"}


def build_prompt(cv_text: str, job_text: str, result: MatchResult, lang: str) -> str:
    missing = result.missing_required + result.missing_nice
    return (
        "You are a careful career coach helping a student prepare an internship application.\n"
        f"Answer in {LANGUAGE_NAMES.get(lang, 'English')}.\n"
        "Rules: never suggest claiming skills or experience the student does not have. "
        "Be concrete and short.\n"
        f"Skills missing from the CV: {', '.join(missing) or 'none'}.\n"
        "Give: (1) up to 3 small, realistic project ideas that would honestly build the missing "
        "skills, and (2) 2 tips to present the existing experience better for this posting.\n\n"
        f"CV:\n{cv_text[:MAX_INPUT_CHARS]}\n\nJob posting:\n{job_text[:MAX_INPUT_CHARS]}"
    )


def make_advisor() -> Advisor | None:
    """Return a Claude-backed advisor, or None if no API key or package is available."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    try:
        import anthropic
    except ImportError:
        return None

    client = anthropic.Anthropic()

    def advise(cv_text: str, job_text: str, result: MatchResult, lang: str) -> str | None:
        try:
            response = client.messages.create(
                model=MODEL,
                max_tokens=600,
                messages=[{"role": "user", "content": build_prompt(cv_text, job_text, result, lang)}],
            )
            return response.content[0].text.strip() or None
        except Exception:  # network/API problems must never break the main result
            return None

    return advise
