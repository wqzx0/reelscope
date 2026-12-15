# ReelScope

![Python](https://img.shields.io/badge/Python-3.15%2B-555555) ![Type](https://img.shields.io/badge/Type-CLI-555555) ![Version](https://img.shields.io/badge/Version-1.0.0-555555)

A local-first analytics CLI for evaluating Instagram Reels from user-provided CSV/JSON exports or sample data. Developed by [wqzx0](https://github.com/wqzx0).

## Features

- CSV/JSON imports, normalized fields and validation
- Engagement, share, save and follower-conversion metrics
- Performance rankings, category and time analysis
- Offline HTML/JSON/CSV/TXT reports and charts; SQLite history

## Quick start

Recommended interpreter: Python 3.15.3 (`.python-version`).

Requires Python 3.15+ and the listed dependencies.

```bash
git clone https://github.com/wqzx0/reelscope.git
cd reelscope
python -m venv .venv
# Activate .venv, then:
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py
python main.py analyze data/sample_reels.csv
python main.py top data/sample_reels.csv --metric engagement_rate --limit 10
python main.py trends data/sample_reels.csv
python main.py report data/sample_reels.csv
python main.py history
```

## Limitations and responsible use

Educational local analytics, not account automation. No passwords or session cookies are requested. Use only data you may lawfully process and review outputs before sharing.

[MIT License](LICENSE)
