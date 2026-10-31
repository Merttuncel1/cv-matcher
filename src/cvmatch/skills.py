"""A small, readable skill vocabulary. Each skill has a display name and its aliases.

Aliases are matched case-insensitively as whole words, so "java" does not match inside
"javascript". Turkish aliases are included because many postings are written in Turkish.
"""

from __future__ import annotations

SKILLS: dict[str, list[str]] = {
    # Languages
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js", "node.js", "nodejs"],
    "TypeScript": ["typescript"],
    "C++": ["c++"],
    "C#": ["c#"],
    "SQL": ["sql", "mysql", "postgresql", "postgres", "sqlite", "veritabanı", "veritabani", "veri tabanı", "veri tabani", "database", "databases"],
    "HTML/CSS": ["html", "css"],
    # AI / data
    "Machine Learning": ["machine learning", "makine öğrenmesi", "makine ogrenmesi", "ml"],
    "Deep Learning": ["deep learning", "derin öğrenme", "derin ogrenme", "neural network", "sinir ağı"],
    "Artificial Intelligence": ["artificial intelligence", "yapay zeka", "yapay zekâ", "ai"],
    "LLMs / Prompt Engineering": ["llm", "llms", "large language model", "large language models", "prompt engineering", "prompt", "chatgpt", "claude"],
    "NLP": ["nlp", "natural language processing", "doğal dil işleme", "dogal dil isleme"],
    "Data Analysis": ["data analysis", "veri analizi", "pandas", "numpy", "excel"],
    "TensorFlow/PyTorch": ["tensorflow", "pytorch", "keras", "scikit-learn", "sklearn"],
    # Tools
    "Git/GitHub": ["git", "github", "gitlab", "version control", "sürüm kontrol"],
    "Docker": ["docker", "container", "konteyner"],
    "Linux": ["linux", "bash", "terminal"],
    "REST APIs": ["rest api", "restful", "api", "apis", "web service"],
    "Automation": ["automation", "otomasyon", "n8n", "zapier", "workflow", "scripting"],
    "Cloud": ["aws", "azure", "gcp", "google cloud", "cloud", "bulut"],
    # Soft / language skills
    "English": ["english", "ingilizce"],
    "Teamwork": ["teamwork", "team player", "takım çalışması", "takim calismasi", "ekip çalışması"],
    "Communication": ["communication", "iletişim", "iletisim"],
    "Problem Solving": ["problem solving", "problem çözme", "problem cozme", "analytical", "analitik"],
}
