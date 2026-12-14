# Environment and Runtime Audit

## Current supported runtime

The supported portfolio runtime is Docker Compose with PostgreSQL 16 and Python 3.12. Python pipelines run directly through scripts/run_pipelines.py; Streamlit dashboards run as separate Compose services.

No workflow orchestrator is required by the active project workflow. The repository's current runtime does not start or depend on an Airflow deployment.

## Isolation

The portfolio owns its PostgreSQL service and named data volume. Development ports are bound to 127.0.0.1 by default. The analytics writer role is separate from the read-only role used by dashboards.

## Environment configuration

- .env is private and git-ignored.
- .env.example documents non-secret configuration.
- scripts/create_env.py creates unique PostgreSQL credentials and refuses to overwrite an existing .env.
- The database initialization script is a first-volume-creation bootstrap only. Existing database roles and passwords must be changed inside PostgreSQL; editing .env alone does not rotate an existing database role password.

## Historical observations

The original project development environment and historical test notes are retained in the build-history document. They are not current health checks and do not establish that external Streamlit deployments or source providers are available now.

## Verification boundaries

A successful Compose health check confirms PostgreSQL is accepting connections. It does not prove that project tables exist, pipelines have completed, dashboards can query populated tables, or external deployments are reachable. Those checks are recorded in docs/implementation-plan.md.
