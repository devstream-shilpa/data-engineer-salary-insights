# What Do Data Engineers Earn? Insights from the Stack Overflow Developer Survey

An analysis of the 2025 and 2026 Stack Overflow Developer Surveys to understand data engineer salaries, and which databases, programming languages and cloud platforms are associated with higher pay.

**Status:** in progress

## Questions

1. How do data engineers' salaries compare with other developer roles?
2. Among US data engineers, which databases are associated with higher pay (Snowflake, BigQuery, Databricks SQL, PostgreSQL and others)?
3. Is AWS, Azure or Google Cloud experience associated with higher pay?
4. What changed between the 2025 and 2026 surveys?

## Data

[Stack Overflow Annual Developer Survey](https://survey.stackoverflow.co/), 2025 and 2026 public response data. The raw CSV files are not stored in this repository because of their size. See [`data/README.md`](data/README.md) for download instructions.

## Tools

Python, DuckDB (SQL), pandas, matplotlib

## Project structure

```
├── data/        raw survey files (downloaded locally, not committed)
├── scripts/     data loading
├── sql/         analysis queries, one file per question
└── notebooks/   analysis notebook with charts
```

## How to run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# download the survey files into data/ (see data/README.md)
python scripts/load_data.py
```

## Findings

Coming soon.

## Limitations

Survey respondents are self-selected and salaries are self-reported, so results describe Stack Overflow survey respondents rather than all data engineers.
