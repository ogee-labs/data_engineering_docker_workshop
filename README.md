# Data Engineering Docker Workshop

A hands-on workshop project for ingesting NYC Yellow Taxi trip data into PostgreSQL using Python, Docker, and Docker Compose.

## What this project does

The project downloads a monthly NYC Yellow Taxi CSV file, reads it in chunks, applies explicit column types and date parsing, and loads it into a PostgreSQL table. It includes:

- A Python ingestion CLI built with Click and pandas.
- Chunked CSV processing with a progress bar.
- PostgreSQL storage with SQLAlchemy.
- Docker Compose services for PostgreSQL and pgAdmin.
- A Docker image for running the ingestion pipeline.
- A Jupyter notebook for exploring the data and testing the ingestion workflow.
- A small example pipeline that writes a Parquet file.

## Architecture

```text
NYC taxi CSV (remote) -> ingest_data.py -> PostgreSQL
                                      \
                                       -> progress output

Docker Compose -> PostgreSQL + pgAdmin
Docker image   -> ingestion CLI
```

## Prerequisites

- Docker and Docker Compose
- `uv` for running the Python scripts locally
- Internet access to download the taxi dataset

## Quick start

From the `pipeline` directory, start PostgreSQL and pgAdmin:

```bash
cd pipeline
docker compose up -d
```

The services are available at:

- PostgreSQL: `localhost:5432`
- pgAdmin: <http://localhost:8085>

pgAdmin login:

- Email: `admin@admin.com`
- Password: `root`

In pgAdmin, add a server with these connection values:

- Host: `pgdatabase`
- Port: `5432`
- Database: `ny_taxi`
- Username: `root`
- Password: `root`

## Run the ingestion locally

Install and synchronize the project dependencies:

```bash
uv sync
```

Load January 2021 data with the default settings:

```bash
uv run python ingest_data.py \
  --year 2021 \
  --month 1 \
  --pg-host localhost \
  --pg-port 5432 \
  --pg-user root \
  --pg-pass root \
  --pg-db ny_taxi \
  --target-table yellow_taxi_trips_2021_1 \
  --chunksize 100000
```

Run `uv run python ingest_data.py --help` to see all options.

## Run ingestion with Docker

Build the ingestion image:

```bash
docker build -t taxi_ingest:v001 .
```

Run it on the Compose network so it can reach the PostgreSQL container:

```bash
docker run --rm \
  --network=pipeline_default \
  taxi_ingest:v001 \
  --year 2021 \
  --month 1 \
  --pg-user root \
  --pg-pass root \
  --pg-host pgdatabase \
  --pg-port 5432 \
  --pg-db ny_taxi \
  --target-table yellow_taxi_trips_2021_1 \
  --chunksize 100000
```

The ingestion script creates the target table from the first chunk and appends subsequent chunks. Re-running the same target table replaces its existing schema and data.

## Configuration

| Option | Default | Description |
| --- | --- | --- |
| `--year` | `2021` | Dataset year |
| `--month` | `1` | Dataset month (`1`-`12`) |
| `--pg-user` | `root` | PostgreSQL username |
| `--pg-pass` | `root` | PostgreSQL password |
| `--pg-host` | `localhost` | PostgreSQL host |
| `--pg-port` | `5432` | PostgreSQL port |
| `--pg-db` | `ny_taxi` | PostgreSQL database |
| `--chunksize` | `100000` | Rows processed per chunk |
| `--target-table` | `yellow_taxi_data` | Destination table name |

## Project structure

```text
.
├── README.md
├── pipeline/
│   ├── Dockerfile              # Ingestion image definition
│   ├── docker-compose.yaml     # PostgreSQL and pgAdmin services
│   ├── ingest_data.py          # Chunked taxi-data ingestion CLI
│   ├── pipeline.py             # Small Parquet pipeline example
│   ├── notebook.ipynb          # Data exploration and ingestion notebook
│   ├── postgresgl_setup.txt    # Manual Docker and ingestion commands
│   ├── pyproject.toml          # Python dependencies and project metadata
│   └── src/pipeline/           # Python package source
└── test/                       # Sample files and script
```

## Stop and clean up

Stop the containers while preserving database volumes:

```bash
docker compose down
```

Stop the containers and delete the persisted PostgreSQL and pgAdmin data:

```bash
docker compose down -v
```
