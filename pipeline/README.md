# Data ingestion pipeline

Run the ingestion script with optional CLI parameters:

```bash
uv run python ingest_data.py \
  --year 2021 \
  --month 1 \
  --pg-user root \
  --pg-pass root \
  --pg-host localhost \
  --pg-port 5432 \
  --pg-db ny_taxi \
  --chunksize 100000 \
  --target-table yellow_taxi_data
```

Run `uv run python ingest_data.py --help` to view all options and defaults.
