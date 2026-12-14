<p align="center">
  <img src="profile/assets/profile-banner.svg" alt="Brian Sagini Nyakonu — Finance, Business Intelligence, Data Science and AI" width="100%" />
</p>

<p align="center">
  <strong>Finance &amp; Business Intelligence | Data Science | Applied AI</strong><br/>
  Practical analytical systems built around business questions, transparent methods and decision support.
</p>

<p align="center">
  <a href="profile/README.md">View the professional GitHub profile README draft</a>
</p>

---

# Data Analytics Portfolio

Four end-to-end analytics projects covering climate exposure, retail operations, responsible-AI auditing and fraud-pattern detection. Each project has a Python pipeline, PostgreSQL data model and SQL analytics, a Streamlit dashboard, and a separate AutoML-results app.

| # | Project | Data | Dashboard | AutoML results |
|---|---|---|---|---|
| 1 | [Climate Risk & Business Impact](projects/01_climate_risk_business_impact/) | Open-Meteo climate observations + explicitly synthetic business exposure | [Dashboard](https://climate-risk-business-impact.streamlit.app/) | [Results](https://climate-risk-automl.streamlit.app/) |
| 2 | [Dark Store Intelligence](projects/02_dark_store_intelligence/) | UCI Online Retail II + explicitly synthetic store/inventory dimensions | [Dashboard](https://dark-store-intelligence.streamlit.app/) | [Results](https://dark-store-automl.streamlit.app/) |
| 3 | [AI Hiring Bias Detector](projects/03_ai_hiring_bias_detector/) | Fully synthetic applicant and hiring-funnel data | [Dashboard](https://ai-hiring-bias-detector.streamlit.app/) | [Results](https://hiring-bias-automl.streamlit.app/) |
| 4 | [Fraud Pattern Evolution Tracker](projects/04_fraud_pattern_evolution/) | Fully synthetic transactions with documented fraud-ring injection | [Dashboard](https://fraud-pattern-evolution.streamlit.app/) | [Results](https://fraud-pattern-automl.streamlit.app/) |

Deployment URLs are portfolio links; current availability is not asserted by repository CI.

Each project also has a standalone repository:
- [Climate Risk Business Impact Analyzer](https://github.com/BrianSagini/climate-risk-business-impact-analyzer)
- [Dark Store Intelligence Dashboard](https://github.com/BrianSagini/dark-store-intelligence-dashboard)
- [AI Hiring Bias Detector](https://github.com/BrianSagini/ai-hiring-bias-detector)
- [Fraud Pattern Evolution Tracker](https://github.com/BrianSagini/fraud-pattern-evolution-tracker)

See the [project case studies](docs/case_studies/) for business questions, data provenance, analytical workflows, outputs and limitations. Methodology and source attribution are documented in the project guides and [data sources register](docs/data_sources.md).

## Architecture

The operational stack is intentionally simple and directly executable:

- Python runs each project's ingestion, validation, transformation, modelling and loading steps.
- PostgreSQL stores project tables and analytical outputs in four schemas.
- SQL computes project metrics and reporting tables.
- Streamlit serves four dashboards and four AutoML-results apps.
- Docker Compose provides a repeatable local/Codespaces runtime.
- GitHub Actions checks syntax, configuration, package structure and automated tests.

No workflow orchestrator is required. The four pipelines are run directly through scripts/run_pipelines.py. Power BI project packages are retained and structurally validated; opening and refreshing them in Power BI Desktop is outside the current hosted validation workflow.

## Run locally or in GitHub Codespaces

Prerequisites: Docker with Compose, Git, and Python 3.10+ for the environment bootstrap.

1. Generate a private environment file:

   python scripts/create_env.py

2. Start PostgreSQL:

   docker compose up -d --build postgres
   docker compose ps
   bash scripts/sync_db_credentials.sh

3. Run all four pipelines directly. This applies the idempotent project table schemas, loads the sourced AutoML leaderboard snapshots and then runs the project data pipelines:

   docker compose run --build --rm pipeline

   Run one project at a time when debugging:

   docker compose run --build --rm pipeline python scripts/run_pipelines.py --project climate
   docker compose run --rm pipeline python scripts/run_pipelines.py --project dark-store
   docker compose run --rm pipeline python scripts/run_pipelines.py --project hiring
   docker compose run --rm pipeline python scripts/run_pipelines.py --project fraud

4. Start the four dashboards after the pipelines have populated their tables:

   docker compose up -d --build dashboard-climate dashboard-darkstore dashboard-hiring dashboard-fraud

   The default local ports are 8501–8504. In GitHub Codespaces, open the forwarded ports from the Ports panel.

5. Stop services without deleting database data:

   docker compose down

Do not use docker compose down -v unless you deliberately intend to destroy the PostgreSQL data volume.

## Repository layout

    database/init/           first-boot PostgreSQL roles and schema bootstrap
    docker/                  shared Python/Streamlit container image
    projects/01_* ... 04_*/  four independent pipeline, SQL, dashboard and AutoML apps
    scripts/                 environment bootstrap, direct pipeline runner and validators
    shared/                  database, ingestion, transformation and validation helpers
    powerbi/                 retained PBIP reports and semantic-model packages
    docs/                    architecture, data sources, methodology and case studies
    profile/                 professional GitHub profile README and visual assets

## Data integrity and responsible interpretation

- Climate observations and UCI retail transactions are sourced from the providers identified in the project documentation. Business exposure, store allocation/inventory, hiring and fraud-ring data are explicitly labelled synthetic where applicable.
- The hiring project is a fairness-audit demonstration, not a candidate-selection system.
- The fraud project uses synthetic ground truth; its evaluation metrics must not be represented as production fraud performance.
- Financial impact, profitability and inventory assumptions are illustrative and are not actuarial or audited financial estimates.
- Historical browser tests and reconciliation records are labelled by date; they are not presented as current runtime verification.

## Quality and validation

GitHub Actions validates Docker Compose configuration, Python compilation, PBIP package structure and automated tests. Runtime checks are recorded separately in docs/implementation-plan.md; CI passing does not imply that external Streamlit deployments or live data sources are reachable.
