# cvmatch 📄

**English** | [Türkçe](README.tr.md)

A small command-line tool that compares your CV with a job or internship posting. It tells you which skills you already show, which required skills are missing, and gives you a match score. Optionally, an AI model (Claude) suggests honest project ideas to close the gaps. It works in English and Turkish, for both the tool's messages and the postings it reads.

## Why I built this

I applied for an internship and was told my profile was not strong enough. Instead of guessing what was missing, I wanted a quick, repeatable way to compare my CV with a posting and turn the gaps into a to-do list. The core is plain Python and works offline. The AI part is optional and is built so it never encourages faking skills.

## Features

- **Match score** from 0 to 100, based on the skills a posting asks for
- **Required vs nice-to-have**: skills after words like "Nice to have", "Preferred" or "Tercihen" count half
- **Matched, missing and extra skills** in separate lists
- **Bilingual detection**: finds skills in English and Turkish text (for example `yapay zeka`, `veri tabanı`, `makine öğrenmesi`)
- **Whole-word matching**: `Java` does not match inside `JavaScript`
- **Optional AI tips** (`--ai`): up to 3 realistic project ideas for missing skills and 2 tips to present your experience better. The prompt tells the model never to suggest claiming skills you do not have
- **Tested**: 16 pytest tests, run automatically with GitHub Actions

## Install

Requires Python 3.10 or newer.

```bash
git clone https://github.com/Merttuncel1/cv-matcher.git
cd cv-matcher
pip install -e .            # rules only, works offline
pip install -e ".[ai]"      # also installs the optional AI support
```

## Usage

Save your CV and the posting as plain `.txt` files, then:

```bash
cvmatch compare examples/cv.txt examples/job_en.txt
cvmatch --lang tr compare examples/cv.txt examples/job_tr.txt
cvmatch skills                  # list the skills the tool can detect
```

Example output (using the fictional files in `examples/`):

```text
Match score: 61%

Skills you already show (6):
  - Artificial Intelligence
  - Git/GitHub
  - LLMs / Prompt Engineering
  - Machine Learning
  - Python
  - SQL

Required skills missing from your CV (2):
  - Communication
  - Teamwork

Nice-to-have skills missing (3):
  - Docker
  - REST APIs
  - TensorFlow/PyTorch
```

You can set the language once with the `CVMATCH_LANG=tr` environment variable.

### Optional: AI mode

```bash
export ANTHROPIC_API_KEY="your-key"     # Windows PowerShell: $env:ANTHROPIC_API_KEY="your-key"
cvmatch compare my_cv.txt job.txt --ai
```

Privacy note: with `--ai`, the text of your CV and the posting is sent to the model. Without `--ai`, nothing leaves your computer. If there is no key, no network, or the model fails, you still get the full rule-based result.

## How the score works

`score = (required skills you have + 0.5 × nice-to-have skills you have) / (all required + 0.5 × all nice-to-have)`

The tool only knows the skills listed in `src/cvmatch/skills.py` (about 25 common ones). It is a quick first check, not a replacement for reading the posting yourself. Adding a skill is one line in that file.

## Project structure

```text
src/cvmatch/
  skills.py     skill names and their English/Turkish aliases
  matcher.py    find skills in text, compare, score
  ai.py         optional Claude-based advice
  i18n.py       English / Turkish messages
  cli.py        command-line interface
examples/       fictional CV and postings (EN and TR)
tests/          pytest test suite
.github/workflows/ci.yml   runs the tests on every push
```

## Run the tests

```bash
pip install -e ".[dev]"
pytest
```

## Ideas for next steps

- Read `.pdf` and `.docx` CVs directly
- Read a posting from a URL
- Let users add their own skills from a config file

## About me

I'm **Mert Tuncel**, an Artificial Intelligence Engineering student at International Balkan University in Skopje, North Macedonia. I'm learning Python and building small AI and automation projects. See also [ai-otomasyon](https://github.com/Merttuncel1/ai-otomasyon).

GitHub: [@Merttuncel1](https://github.com/Merttuncel1)

## License

MIT, see [LICENSE](LICENSE).
