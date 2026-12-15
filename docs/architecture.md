# Portfolio Architecture

## Operating model

This repository contains four independent analytics projects. Each project is executed by a normal Python module loaded from its project directory. There is no workflow-orchestration service in the active architecture.

The runtime consists of:

1. **PostgreSQL 16** — one analytics database with four project schemas: climate_risk, dark_store, hiring_bias and fraud_pattern.
2. **Python pipelines** — direct ingestion, validation, transformation, database loading and model execution through scripts/run_pipelines.py.
3. **SQL analytics** — idempotent project SQL scripts populate analytical tables.
4. **Streamlit** — four decision-support dashboards (ports 8501–8504) and four AutoML leaderboard applications (ports 8505–8508).
5. **Docker Compose** — reproducible PostgreSQL, pipeline and dashboard containers.
6. **GitHub Actions** — syntax, configuration, package-integrity and unit-test checks.

## Data flow

    External / synthetic source data
                |
                v
       Project Python pipeline
                |
        validation + cleaning
                |
                v
       PostgreSQL project schema
                |
          project SQL models
                |
                v
       Four dashboards + four AutoML apps

## Project execution

The direct runner applies each project's 001_schema.sql before executing its pipeline. It supports individual projects and the complete portfolio:

    docker compose run --build --rm pipeline
    docker compose run --rm pipeline python scripts/run_pipelines.py --project climate
    docker compose run --rm pipeline python scripts/run_pipelines.py --project dark-store
    docker compose run --rm pipeline python scripts/run_pipelines.py --project hiring
    docker compose run --rm pipeline python scripts/run_pipelines.py --project fraud

The runner reports row counts and failures per project and returns a non-zero exit code if any selected project fails.

## Database access

The analytics role is used by ingestion and SQL transformations. Streamlit applications use the separate read-only role. Local service ports are bound to 127.0.0.1 by default.

## Project boundaries

- Climate Risk: real Open-Meteo observations and explicitly synthetic business-exposure assumptions.
- Dark Store: real UCI retail transaction records with synthetic store assignment, inventory and cost assumptions.
- Hiring Bias: fully synthetic applicant and funnel data; this is an audit demonstration, not a hiring decision system.
- Fraud Pattern: fully synthetic accounts and transactions with known injected ground truth.

## Reporting

The four business dashboards and four companion AutoML results apps are independently addressable Docker Compose services. The AutoML applications read archived leaderboard snapshots from PostgreSQL; they do not launch H2O training jobs.

The Streamlit dashboards query project tables directly. The AutoML apps read persisted H2O leaderboard snapshots. Power BI PBIP packages are retained and structurally validated; opening, refreshing and rendering them in Power BI Desktop is a separate deferred check.
