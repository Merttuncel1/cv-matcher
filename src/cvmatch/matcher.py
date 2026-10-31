"""Find skills in text and compare a CV against a job posting."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .skills import SKILLS

# Everything after one of these words counts as "nice to have" and weighs half as much.
NICE_MARKER = re.compile(
    r"nice[- ]to[- ]have|preferred|bonus|a plus|tercihen|artı olarak|avantaj|tercih sebebi",
    re.IGNORECASE,
)
NICE_WEIGHT = 0.5


def normalize(text: str) -> str:
    """Lowercase, handling Turkish dotted/dotless I so 'İNGİLİZCE' still matches."""
    return text.replace("İ", "i").lower()


def _compile(alias: str) -> re.Pattern[str]:
    # Not preceded/followed by a letter, digit, '+' or '#': 'java' must not match 'javascript'.
    return re.compile(rf"(?<![\w+#]){re.escape(alias.lower())}(?![\w+#])", re.IGNORECASE)


_PATTERNS: dict[str, list[re.Pattern[str]]] = {
    skill: [_compile(alias) for alias in aliases] for skill, aliases in SKILLS.items()
}


def find_skills(text: str) -> set[str]:
    """Return the set of known skills mentioned in the text."""
    lowered = normalize(text)
    return {
        skill
        for skill, patterns in _PATTERNS.items()
        if any(p.search(lowered) for p in patterns)
    }


def split_required_nice(job_text: str) -> tuple[str, str]:
    """Split a posting into (required part, nice-to-have part)."""
    match = NICE_MARKER.search(job_text)
    if not match:
        return job_text, ""
    return job_text[: match.start()], job_text[match.start():]


@dataclass
class MatchResult:
    score: int | None  # 0-100, or None if the posting mentions no known skills
    matched: list[str] = field(default_factory=list)
    missing_required: list[str] = field(default_factory=list)
    missing_nice: list[str] = field(default_factory=list)
    extra: list[str] = field(default_factory=list)  # on the CV but not asked for


def compare(cv_text: str, job_text: str) -> MatchResult:
    """Compare a CV with a job posting. Required skills count fully, nice-to-have half."""
    required_text, nice_text = split_required_nice(job_text)
    cv = find_skills(cv_text)
    required = find_skills(required_text)
    nice = find_skills(nice_text) - required

    if not required and not nice:
        return MatchResult(score=None, extra=sorted(cv))

    total = len(required) + NICE_WEIGHT * len(nice)
    got = len(required & cv) + NICE_WEIGHT * len(nice & cv)
    return MatchResult(
        score=round(100 * got / total),
        matched=sorted((required | nice) & cv),
        missing_required=sorted(required - cv),
        missing_nice=sorted(nice - cv),
        extra=sorted(cv - required - nice),
    )
