# dbt-polars-duckdb-practice

This repo demonstrates ingesting raw web event data with Polars, seeding into DuckDB, and building transformations + tests with dbt.

## Lineage

Here’s the lineage graph for the pipeline:
![dbt lineage](docs/lineage.png)

- **web_Events_clean**: seed data (cleaned /RAW/web_Events_raw.csv from Polars)
- **stg_web_events**: staging model (normalisation + parsing)
- **daily_events**: mart model (daily aggregates)
- **no_dupes_web_events**: custom data test (uniqueness)

## How to run

```bash
# Ingest & clean raw CSV → write seed
python scripts/ingest_clean.py

# Run dbt pipeline
cd dbt
export DBT_PROFILES_DIR=.
dbt seed
dbt run
dbt test
dbt docs serve   # open docs & lineage graph locally