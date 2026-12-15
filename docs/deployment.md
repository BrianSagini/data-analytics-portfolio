# Deployment and Local Runtime

## Services and ports

| Component | Compose service | Default port |
|---|---|---:|
| PostgreSQL | postgres | 5433 |
| Climate Risk dashboard | dashboard-climate | 8501 |
| Dark Store dashboard | dashboard-darkstore | 8502 |
| Hiring Bias dashboard | dashboard-hiring | 8503 |
| Fraud Pattern dashboard | dashboard-fraud | 8504 |

The Python pipeline is an on-demand Compose service, not a long-running service.

## First run

Generate a private environment file:

    python scripts/create_env.py

Start PostgreSQL and wait for its health check. Synchronize the existing PostgreSQL role passwords with the private .env file (safe for both new and existing volumes):

    docker compose up -d --build postgres
    docker compose ps
    bash scripts/sync_db_credentials.sh

Run all project pipelines directly:

    docker compose run --build --rm pipeline

Run one project for debugging:

    docker compose run --rm pipeline python scripts/run_pipelines.py --project climate

Start dashboards after data has been loaded:

    docker compose up -d --build dashboard-climate dashboard-darkstore dashboard-hiring dashboard-fraud

In GitHub Codespaces, open the forwarded ports in the Ports panel. The Compose ports bind to localhost inside the Codespace.

## Rebuild guidance

- Changes to pipeline scripts, shared modules, SQL or dashboard apps require rebuilding the Python image before launching containers: use docker compose up --build for dashboards or docker compose run --build for the pipeline.
- Changes to Dockerfile or requirements.txt require an image rebuild.
- Database schema files are idempotent and are applied by the direct pipeline runner before each selected project is run.

## Data safety

    docker compose down

This stops containers but preserves the postgres_data volume. Do not use docker compose down -v unless the database is intentionally being destroyed.

PostgreSQL's docker-entrypoint-initdb.d scripts run only when the data directory is first initialized. Changes to those scripts do not retroactively alter existing database roles or passwords. For existing installations, update roles explicitly and preserve the existing data volume.
