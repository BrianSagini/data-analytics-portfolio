# Environment and Reproducibility Notes

**Audit date:** 2026-09-12  
**Purpose:** Record the technical assumptions used to design the local development stack, without publishing personal machine details or information about unrelated projects.

## Toolchain used during the original local audit

The original implementation was developed and tested on a Windows 11 workstation using a Unix-compatible shell, Python, Git, Docker Desktop, and Docker Compose. The audit recorded Python 3.14.2, Git 2.55.0, Docker 29.6.2, and Docker Compose 5.3.1 at that time.

These are historical environment details, not current minimum-version requirements. Refer to the repository dependency files and Docker images for the versions used by the project itself. A fresh environment should verify compatibility before upgrading Python, Airflow, PostgreSQL, or other pinned components.

## Local service isolation

The portfolio was designed as an isolated Docker Compose project with:

- One PostgreSQL service hosting the Airflow metadata database and the analytics database.
- One Airflow deployment using LocalExecutor.
- Four Streamlit dashboard services, one per project.
- No separate Redis service because LocalExecutor does not require Redis.
- Separate project schemas and shared Python ingestion, validation, and database utilities.

The original local development configuration used dedicated host ports to avoid conflicts with other applications. Host port assignments are configurable through environment variables in `.env`. Do not assume the historical port assignments will be available on another workstation.

## Isolation decision

The portfolio remains an independent project rather than sharing another application's Airflow deployment or database. This reduces coupling: changes, upgrades, or shutdowns in another project should not take down this portfolio's orchestration or analytics database.

The stack uses one PostgreSQL service for its two logical databases to keep the local footprint smaller while retaining logical separation between Airflow metadata and analytics data.

## Reproducibility and security notes

- Run `python scripts/create_env.py` to create a private `.env` with unique secrets. The script refuses to overwrite an existing `.env` and never prints secret values.
- Never commit `.env`, credentials, private keys, database dumps containing personal data, or production connection strings.
- Keep local development services bound to loopback unless remote access is explicitly required and protected by an appropriate network/security layer.
- Use a managed secrets store and hardened deployment configuration for production; this local Compose setup is not a production security architecture.
- Do not reuse credentials across environments.
- Review the current Docker Compose configuration and README before starting services; this document records design rationale, not a guarantee that the stack has been run successfully on the reader's machine.

## Historical verification boundary

This note describes the environment observed during the original audit on 2026-09-12. It is not a live health check and does not prove that Docker services, dashboards, or pipelines are currently running.
