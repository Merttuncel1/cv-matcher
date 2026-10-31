"""English and Turkish messages."""

from __future__ import annotations

import os

SUPPORTED = ("en", "tr")
DEFAULT = "en"

MESSAGES: dict[str, dict[str, str]] = {
    "en": {
        "score": "Match score: {score}%",
        "matched": "Skills you already show ({count}):",
        "missing_required": "Required skills missing from your CV ({count}):",
        "missing_nice": "Nice-to-have skills missing ({count}):",
        "extra": "Other skills on your CV the posting does not mention ({count}):",
        "none": "  (none)",
        "item": "  - {name}",
        "no_skills_in_job": "I could not find any known skills in this posting, so there is no score. Try pasting the full requirements section.",
        "reminder": "Only add a skill to your CV if you really have it. Missing skills are a to-do list, not something to fake.",
        "ai_header": "AI suggestions:",
        "ai_disabled": "AI mode is off or unavailable (set ANTHROPIC_API_KEY and install the 'ai' extra). Showing the rule-based result only.",
        "ai_failed": "The AI did not return suggestions this time. The rule-based result above is still valid.",
        "file_error": "Error: cannot read {path}.",
        "skills_header": "Skills cvmatch can detect ({count}):",
    },
    "tr": {
        "score": "Eşleşme puanı: %{score}",
        "matched": "CV'nde zaten görünen beceriler ({count}):",
        "missing_required": "CV'nde eksik olan zorunlu beceriler ({count}):",
        "missing_nice": "Eksik olan artı beceriler ({count}):",
        "extra": "CV'nde olan ama ilanda geçmeyen diğer beceriler ({count}):",
        "none": "  (yok)",
        "item": "  - {name}",
        "no_skills_in_job": "Bu ilanda bilinen bir beceri bulamadım, o yüzden puan yok. İlanın gereksinimler kısmının tamamını yapıştırmayı dene.",
        "reminder": "CV'ne sadece gerçekten sahip olduğun becerileri ekle. Eksik beceriler bir yapılacaklar listesidir, uydurulacak bir şey değil.",
        "ai_header": "Yapay zeka önerileri:",
        "ai_disabled": "Yapay zeka modu kapalı ya da kullanılamıyor (ANTHROPIC_API_KEY ayarla ve 'ai' ekini kur). Sadece kural tabanlı sonuç gösteriliyor.",
        "ai_failed": "Yapay zeka bu sefer öneri döndürmedi. Yukarıdaki kural tabanlı sonuç hâlâ geçerli.",
        "file_error": "Hata: {path} okunamıyor.",
        "skills_header": "cvmatch'in tanıyabildiği beceriler ({count}):",
    },
}


def resolve_lang(requested: str | None = None) -> str:
    """Explicit flag first, then CVMATCH_LANG env var, then English."""
    for candidate in (requested, os.environ.get("CVMATCH_LANG")):
        if candidate and candidate.lower() in SUPPORTED:
            return candidate.lower()
    return DEFAULT


def t(key: str, lang: str = DEFAULT, **kwargs: object) -> str:
    table = MESSAGES.get(lang, MESSAGES[DEFAULT])
    template = table.get(key) or MESSAGES[DEFAULT][key]
    return template.format(**kwargs)
