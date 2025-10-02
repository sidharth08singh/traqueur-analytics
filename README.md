# Traqueur Analytics

A local data pipeline for personal yoga sessions using **PySpark + Delta Lake**.
Implements a lightweight **medallion architecture**: raw → bronze → silver → gold.

---

## Setup

1. Clone this repo
   git clone git@github.com:YOURUSERNAME/traqueur-analytics.git
   cd traqueur-analytics
2. Install dependencies with uv
    uv sync
3. Activate the venv (if not auto-activated)
    source .venv/bin/activate

## Project Structure

traqueur-analytics/
├── data/                # data lake
│   ├── raw/             # original csv
│   ├── bronze/          # normalized schema
│   ├── silver/          # cleaned & typed
│   └── gold/            # aggregates
│
├── pipelines/           # ETL jobs
│   ├── yoga_bronze.py
│   ├── yoga_silver.py
│   ├── yoga_gold.py
│   └── inspect.py
│
├── traqueur/            # reusable helpers
│   ├── spark.py
│   └── utils.py
│
├── tests/               # test cases
├── main.py              # orchestrator (runs bronze→silver→gold)
├── pyproject.toml       # dependencies
└── .pre-commit-config.yaml

### Running pipelines

Run full pipeline (bronze → silver → gold):

uv run python main.py


Inspect a table:

uv run python -m pipelines.inspect silver
uv run python -m pipelines.inspect gold_sessions
uv run python -m pipelines.inspect gold_avg

### Dev workflow

Install pre-commit:
uv run pre-commit install

Run lint & format manually:
uv run ruff check .
uv run black .

Run tests:
uv run pytest

### Features so far

Ingest yoga sessions CSV into Spark
Normalize columns & clean strings (bronze)
Parse dates with current year (silver)
Aggregations: session counts, avg duration (gold)
Inspect tables via CLI helper
Delta Lake storage with ACID & time-travel support
