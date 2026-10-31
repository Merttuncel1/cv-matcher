from pathlib import Path

from cvmatch.ai import build_prompt
from cvmatch.cli import main
from cvmatch.i18n import MESSAGES, resolve_lang
from cvmatch.matcher import compare, find_skills

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def test_java_does_not_match_inside_javascript():
    assert find_skills("I know JavaScript") == {"JavaScript"}
    assert find_skills("I know Java") == {"Java"}


def test_symbols_in_names_are_handled():
    assert find_skills("C++ and C# projects") == {"C++", "C#"}


def test_turkish_aliases_and_dotted_capital_i():
    found = find_skills("İNGİLİZCE, yapay zeka ve veri tabanı bilgisi")
    assert {"English", "Artificial Intelligence", "SQL"} <= found


def test_plural_forms_are_detected():
    assert find_skills("Experience with LLMs and databases") == {"LLMs / Prompt Engineering", "SQL"}


def test_common_words_are_not_skills():
    assert find_skills("The rest of the team will go to the restaurant") == set()


def test_full_match_scores_100():
    result = compare("Python and SQL", "Requirements: Python, SQL")
    assert result.score == 100
    assert result.missing_required == []


def test_nice_to_have_counts_half():
    # required: Python (have). nice: Docker (missing). got=1, total=1.5 -> 67
    result = compare("Python", "Requirements: Python\nNice to have: Docker")
    assert result.score == 67
    assert result.missing_nice == ["Docker"]
    assert result.missing_required == []


def test_missing_required_and_extra_are_reported():
    result = compare("Python, Git, Linux", "Requirements: Python, SQL")
    assert result.score == 50
    assert result.matched == ["Python"]
    assert result.missing_required == ["SQL"]
    assert result.extra == ["Git/GitHub", "Linux"]


def test_posting_without_known_skills_gives_no_score():
    result = compare("Python", "We are a friendly company with free coffee")
    assert result.score is None


def test_english_and_turkish_example_postings_agree():
    cv = (EXAMPLES / "cv.txt").read_text(encoding="utf-8")
    en = compare(cv, (EXAMPLES / "job_en.txt").read_text(encoding="utf-8"))
    tr = compare(cv, (EXAMPLES / "job_tr.txt").read_text(encoding="utf-8"))
    assert en.score is not None and en.score == tr.score
    assert en.missing_required == tr.missing_required
    assert en.missing_nice == tr.missing_nice


def test_both_languages_cover_every_message_key():
    assert MESSAGES["en"].keys() == MESSAGES["tr"].keys()


def test_language_resolution(monkeypatch):
    monkeypatch.delenv("CVMATCH_LANG", raising=False)
    assert resolve_lang(None) == "en"
    monkeypatch.setenv("CVMATCH_LANG", "tr")
    assert resolve_lang(None) == "tr"
    assert resolve_lang("en") == "en"


def test_cli_compare_in_turkish(capsys):
    code = main(["--lang", "tr", "compare", str(EXAMPLES / "cv.txt"), str(EXAMPLES / "job_tr.txt")])
    out = capsys.readouterr().out
    assert code == 0
    assert "Eşleşme puanı" in out and "Docker" in out


def test_cli_missing_file_returns_error(tmp_path):
    assert main(["compare", str(tmp_path / "nope.txt"), str(EXAMPLES / "job_en.txt")]) == 1


def test_cli_ai_uses_given_advisor_and_survives_failure(capsys):
    args = ["compare", str(EXAMPLES / "cv.txt"), str(EXAMPLES / "job_en.txt"), "--ai"]
    assert main(args, advisor=lambda cv, job, result, lang: "Build a Docker project.") == 0
    assert "Build a Docker project." in capsys.readouterr().out

    assert main(args, advisor=lambda cv, job, result, lang: None) == 0
    assert "did not return suggestions" in capsys.readouterr().out


def test_ai_prompt_forbids_faking_skills():
    result = compare("Python", "Requirements: Python, Docker")
    prompt = build_prompt("Python", "Requirements: Python, Docker", result, "tr")
    assert "never suggest claiming skills" in prompt
    assert "Turkish" in prompt and "Docker" in prompt
