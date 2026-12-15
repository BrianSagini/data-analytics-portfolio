# How I built this, and what I verified

This document records the portfolio's design decisions, engineering fixes and historical validation. It distinguishes historical build evidence from the current runtime and does not present old test results as current health checks.

## Infrastructure and execution

The active portfolio runtime is PostgreSQL 16, direct Python pipelines, SQL analytics and four Streamlit dashboards. Docker Compose provides the local/Codespaces environment. The four projects are executed directly through scripts/run_pipelines.py; no workflow orchestrator is required.

The project is deliberately separated into four schemas in one analytics database. Pipeline writes use the analytics role, while dashboards use analytics_ro. The Python image is shared by the pipeline and dashboard services to keep dependency versions consistent.

## Engineering issues found during development

- PostgreSQL 15+ changed default privileges on the public schema. The current application uses project-specific schemas and grants dashboard read access explicitly.
- Python dependency conflicts were reduced by consolidating the active runtime dependencies in the root requirements.txt.
- A fraud model-evaluation timestamp was staying frozen at its first insert. The write path now includes computed_at explicitly so upserts refresh the timestamp.
- The fraud dashboard gained a severity filter so users can focus on alert categories.
- A browser-test script initially undercounted Dark Store charts because it did not wait long enough for rendering; the dashboard itself was not the cause.

## Historical verification records

The following results are historical records from the original project build. They are useful context but have not been rerun as part of the current repository optimization.

**Dashboard browser checks:** historical headless-Chromium testing (Playwright) covered page load, chart and metric rendering, a filter interaction, console/JavaScript errors and a narrow-viewport render. The recorded results are dated September 2026. See scripts/browser_test_results.json and docs/browser_testing.md.

**KPI reconciliation:** the original build record traced selected KPIs through SQL, reporting views and dashboard outputs. The recorded values below are historical and are not a current live-service check:

| Project | KPI | Historical value |
|---|---|---|
| Dark Store | Total revenue / orders | $10,667,354.24 / 19,960 |
| Fraud | Precision / recall / ROC-AUC | 0.1161 / 0.7794 / 0.9268 |
| Climate | Top-3 moderate-scenario impact | Houston $17.0M, NYC $7.58M, Phoenix $6.0M |
| Hiring | Gender adverse-impact ratio @ hire | Man 0.895, Non-binary 1.0, Woman 0.984 |

Current reconciliation must be rerun after fresh pipeline execution. Power BI comparison is deferred; current hosted work does not claim Power BI Desktop rendering or refresh validation.

## Power BI package history

The four PBIP/TMDL/PBIR packages contain authored report and semantic-model assets. Their source snapshots and package structure are documented in powerbi/README.md. The current branch validates file inventories, JSON structure, page/visual assets and model references. Opening, refreshing and rendering the reports in Power BI Desktop remains deferred.

Historical development notes include report layout and visual fixes made in Power BI Desktop. Those notes do not establish that the synchronized monorepo packages have been freshly opened or refreshed.

## Remaining work

The live runtime and data checks are tracked in docs/implementation-plan.md. In particular, the current branch must verify PostgreSQL table creation, direct execution of each pipeline, all eight Streamlit apps, and SQL-to-dashboard KPI reconciliation.

The repository and its standalone project repositories are published on GitHub. The monorepo is the integrated portfolio; the standalone repositories provide focused project views.
