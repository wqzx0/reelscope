# ReelScope

**Instagram Reels Analytics & Performance Tool**

ReelScope is a local-first Python CLI application for analyzing Instagram Reels performance using user-provided CSV/JSON analytics exports or synthetic sample data.

It focuses on measurable historical performance rather than account automation.

## Features

- CSV and JSON import
- Column normalization and validation
- Engagement, share, save and follower-conversion metrics
- Account-specific performance scoring
- Top/lowest-performing Reel rankings
- Category, hashtag and audio analysis
- Posting-time analysis
- Trend charts
- Evidence-based insights and recommendations
- Offline HTML, JSON, CSV and TXT reports
- SQLite analysis history
- SHA-256 dataset identification
- Rich terminal interface
- Fully local processing
- No Instagram password or cookie collection

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
```

## Quick Start

```bash
python main.py
```

Or use the CLI:

```bash
python main.py analyze data/sample_reels.csv
python main.py top data/sample_reels.csv --metric engagement_rate --limit 10
python main.py trends data/sample_reels.csv
python main.py report data/sample_reels.csv
python main.py history
```

## Data Format

A minimal CSV can contain:

```csv
reel_id,title,published_at,views,likes,comments,shares,saves,reach,duration_seconds
001,Python Tips,2026-09-01,12000,840,32,91,120,9800,24
002,Linux Tutorial,2026-09-03,18400,1200,48,143,190,14200,31
```

Additional fields are supported, including followers, watch time, categories, hashtags and audio.

## Metrics

ReelScope calculates:

- Like rate
- Comment rate
- Share rate
- Save rate
- Engagement rate
- Views-to-follower ratio
- Follower conversion
- Performance score

Missing or zero denominators safely produce `N/A` rather than a crash.

## Reports

Reports are generated under `reports/`.

Supported formats:

- HTML
- JSON
- CSV
- TXT
- PNG charts

HTML reports are standalone and work offline.

## Privacy

ReelScope is designed to process analytics locally.

By default it:

- does not upload datasets
- does not collect Instagram passwords
- does not collect session cookies
- does not perform account actions
- does not send telemetry

## Data Sources and Limitations

The project is designed around user-provided exports and legitimate official APIs where configured by the user. It does not implement unofficial scraping or protection bypasses.

## Disclaimer

ReelScope is an educational analytics project.

It does not automate Instagram accounts, bypass platform protections, collect credentials, or perform unauthorized actions.

Users are responsible for complying with Instagram/Meta policies and applicable laws when using data sources or APIs.

**School Purpose Only**
