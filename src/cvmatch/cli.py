"""Command line: `cvmatch compare cv.txt job.txt` and `cvmatch skills`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .ai import Advisor, make_advisor
from .i18n import SUPPORTED, resolve_lang, t
from .matcher import MatchResult, compare
from .skills import SKILLS


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cvmatch",
        description="Compare your CV with a job posting. / CV'ni bir iş ilanıyla karşılaştır.",
    )
    parser.add_argument("--version", action="version", version=f"cvmatch {__version__}")
    parser.add_argument("--lang", choices=SUPPORTED, help="Language / Dil (en, tr)")
    sub = parser.add_subparsers(dest="command", required=True)

    cmp_ = sub.add_parser("compare", help="Compare a CV file with a job posting file (plain text)")
    cmp_.add_argument("cv", type=Path)
    cmp_.add_argument("job", type=Path)
    cmp_.add_argument("--ai", action="store_true", help="Ask Claude for project and presentation tips")

    sub.add_parser("skills", help="List the skills cvmatch can detect")
    return parser


def _print_group(title_key: str, names: list[str], lang: str) -> None:
    print(t(title_key, lang, count=len(names)))
    if not names:
        print(t("none", lang))
    for name in names:
        print(t("item", lang, name=name))
    print()


def render(result: MatchResult, lang: str) -> None:
    if result.score is None:
        print(t("no_skills_in_job", lang))
        return
    print(t("score", lang, score=result.score))
    print()
    _print_group("matched", result.matched, lang)
    _print_group("missing_required", result.missing_required, lang)
    _print_group("missing_nice", result.missing_nice, lang)
    _print_group("extra", result.extra, lang)
    print(t("reminder", lang))


def _read(path: Path, lang: str) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        print(t("file_error", lang, path=path), file=sys.stderr)
        return None


def main(argv: list[str] | None = None, advisor: Advisor | None = None) -> int:
    args = build_parser().parse_args(argv)
    lang = resolve_lang(args.lang)

    if args.command == "skills":
        print(t("skills_header", lang, count=len(SKILLS)))
        for name in SKILLS:
            print(t("item", lang, name=name))
        return 0

    cv_text, job_text = _read(args.cv, lang), _read(args.job, lang)
    if cv_text is None or job_text is None:
        return 1

    result = compare(cv_text, job_text)
    render(result, lang)

    if args.ai:
        advisor = advisor or make_advisor()
        print()
        if advisor is None:
            print(t("ai_disabled", lang))
        else:
            advice = advisor(cv_text, job_text, result, lang)
            print(t("ai_header", lang) if advice else t("ai_failed", lang))
            if advice:
                print(advice)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
