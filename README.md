<p align="center">
  <img src="profile/assets/profile-banner.svg" alt="Brian Sagini Nyakonu — Finance, Business Intelligence, Data Science and AI" width="100%" />
</p>

<p align="center">
  <strong>Finance &amp; Business Intelligence | Data Analytics | Data Science | Applied AI</strong><br/>
  Business-focused analytical projects built around transparent methods, reproducible data workflows and decision support.
</p>

<p align="center">
  <a href="https://github.com/BrianSagini/data-analytics-portfolio/actions/workflows/ci.yml"><img src="https://github.com/BrianSagini/data-analytics-portfolio/actions/workflows/ci.yml/badge.svg?branch=portfolio-audit-and-improvements" alt="Portfolio CI" /></a>
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker" />
  <a href="profile/README.md">Professional profile</a>
</p>

# Data Analytics Portfolio

> **[Visit Brian Sagini Nyakonu's professional profile](profile/)** — career overview, selected projects, technical capabilities, experience and printable CV.


This repository brings together four end-to-end analytical projects across climate exposure, retail operations, responsible AI and financial-crime analytics. The work demonstrates how raw or generated data can be transformed into validated datasets, PostgreSQL models, analytical measures and interactive decision-support applications.

The portfolio is intentionally business-led: each project starts with a practical question, explains its data provenance and assumptions, documents its analytical method, and distinguishes demonstrated results from limitations.

## Portfolio at a glance

| # | Project | Business / analytical focus | Data provenance | Project guide | Case study |
|---|---|---|---|---|---|
| 01 | **Climate Risk & Business Impact Analyzer** | Climate indicators, location risk scoring and scenario-based asset impact | Real Open-Meteo observations + synthetic business exposure | [Project README](projects/01_climate_risk_business_impact/README.md) | [Read case study](docs/case_studies/01-climate-risk-business-impact.md) |
| 02 | **Dark Store Intelligence** | Retail demand, fulfilment performance, inventory simulation and store economics | Real UCI Online Retail II transactions + synthetic store, inventory and cost assumptions | [Project README](projects/02_dark_store_intelligence/README.md) | [Read case study](docs/case_studies/02-dark-store-intelligence.md) |
| 03 | **AI Hiring Bias Detector** | Recruitment funnel analysis, group selection rates and fairness auditing | Fully synthetic applicant and hiring-funnel data | [Project README](projects/03_ai_hiring_bias_detector/README.md) | [Read case study](docs/case_studies/03-ai-hiring-bias-detector.md) |
| 04 | **Fraud Pattern Evolution Tracker** | Transaction anomaly detection, graph relationships and explainable alerts | Fully synthetic accounts and transactions with injected fraud patterns | [Project README](projects/04_fraud_pattern_evolution/README.md) | [Read case study](docs/case_studies/04-fraud-pattern-evolution.md) |

### Explore the applications

| Project | Interactive dashboard | AutoML leaderboard |
|---|---|---|
| Climate Risk | [Open dashboard](https://climate-risk-business-impact.streamlit.app/) | [Open results](https://climate-risk-automl.streamlit.app/) |
| Dark Store | [Open dashboard](https://dark-store-intelligence.streamlit.app/) | [Open results](https://dark-store-automl.streamlit.app/) |
| Hiring Bias | [Open dashboard](https://ai-hiring-bias-detector.streamlit.app/) | [Open results](https://hiring-bias-automl.streamlit.app/) |
| Fraud Pattern | [Open dashboard](https://fraud-pattern-evolution.streamlit.app/) | [Open results](https://fraud-pattern-automl.streamlit.app/) |

Application URLs are published portfolio links. Their live availability is not guaranteed by repository CI; use the local/Codespaces deployment instructions below if a hosted application is unavailable.

## Application screenshot gallery

The portfolio's visual evidence comes from eight genuine browser captures of the repository's own Streamlit applications: four business dashboards and four companion H2O AutoML leaderboard views. The screenshot workflow provisions a fresh database, executes the project pipelines and captures the local apps; it does not rely on a sleeping hosted instance. The AutoML pages display archived model leaderboard snapshots, not live training sessions.

| Project | Streamlit dashboard | Machine-learning results |
|---|---|---|
| Climate Risk | ![Climate Risk dashboard](docs/screenshots/climate-dashboard.png) | ![Climate Risk AutoML results](docs/screenshots/climate-automl.png) |
| Dark Store | ![Dark Store dashboard](docs/screenshots/dark-store-dashboard.png) | ![Dark Store AutoML results](docs/screenshots/dark-store-automl.png) |
| AI Hiring Bias | ![Hiring Bias dashboard](docs/screenshots/hiring-dashboard.png) | ![Hiring Bias AutoML results](docs/screenshots/hiring-automl.png) |
| Fraud Pattern | ![Fraud Pattern dashboard](docs/screenshots/fraud-dashboard.png) | ![Fraud Pattern AutoML results](docs/screenshots/fraud-automl.png) |

Screenshot files, capture provenance and re-capture instructions are in [docs/screenshots](docs/screenshots/README.md).

Each project also has a standalone repository:
- [Climate Risk Business Impact Analyzer](https://github.com/BrianSagini/climate-risk-business-impact-analyzer)
- [Dark Store Intelligence Dashboard](https://github.com/BrianSagini/dark-store-intelligence-dashboard)
- [AI Hiring Bias Detector](https://github.com/BrianSagini/ai-hiring-bias-detector)
- [Fraud Pattern Evolution Tracker](https://github.com/BrianSagini/fraud-pattern-evolution-tracker)


## How to explore this portfolio

Choose a project by the kind of work you want to review:

| Area | Projects and evidence |
|---|---|
| Business and operational analytics | [Climate exposure](projects/01_climate_risk_business_impact/README.md), [retail demand and fulfilment](projects/02_dark_store_intelligence/README.md) |
| SQL, data engineering and analytics pipelines | Four independent Python pipelines, PostgreSQL project schemas, SQL analytical models and documented data provenance |
| Data science and machine learning | [Demand forecasting](projects/02_dark_store_intelligence/README.md), [fairness model comparison](projects/03_ai_hiring_bias_detector/README.md), [fraud analytics](projects/04_fraud_pattern_evolution/README.md), and [climate risk modelling](projects/01_climate_risk_business_impact/README.md) |
| Responsible AI and risk | [Hiring fairness audit](projects/03_ai_hiring_bias_detector/README.md), [climate scenario limitations](docs/methodology_climate_risk.md), and [fraud investigation signals](docs/methodology_fraud_pattern.md) |

**Suggested review order:** start with the root project catalogue, open a project README for the business question and data provenance, inspect its case study for the analytical narrative, then open the Streamlit dashboard and its companion model-results view. Technical reviewers can follow the source links, architecture and reproduction instructions.

## What this portfolio demonstrates

| Capability | Examples in this repository |
|---|---|
| Business analysis | Translating climate, retail, recruitment and fraud questions into measurable analytical outputs |
| Data engineering | API extraction, dataset ingestion, raw-data persistence, validation, transformation and database loading |
| SQL and data modelling | PostgreSQL schemas, analytical tables, reporting views, aggregations and reconciliation |
| Business intelligence | Streamlit dashboards, KPI presentation, filters, trend analysis and decision-support reporting |
| Data science and machine learning | Fairness metrics, logistic regression, Isolation Forest, graph analytics and persisted AutoML leaderboard results |
| Data quality and governance | Required-field checks, numeric-range validation, provenance, synthetic-data flags and documented limitations |
| Reproducible delivery | Docker Compose, environment bootstrap, direct Python execution and GitHub Actions CI |

## Technology stack

- **Python:** ingestion, transformation, validation, analytical logic and model execution.
- **PostgreSQL 16:** central analytics database with a separate schema for each project.
- **SQL:** project data models, analytical calculations and dashboard-facing tables.
- **Streamlit and Plotly:** interactive dashboards and AutoML leaderboard applications.
- **scikit-learn / NetworkX / H2O outputs:** selected modelling, fairness and graph-analysis methods; AutoML leaderboard snapshots are persisted for reporting.
- **Docker Compose:** repeatable development and Codespaces runtime.
- **GitHub Actions:** automated configuration, syntax, package-structure and test checks.
- **Portfolio presentation:** Streamlit dashboards and the companion historical AutoML leaderboard apps are the primary visual deliverables. Power BI Project (PBIP) source packages are retained as optional supporting assets; Power BI Desktop screenshots and rendering are not part of this showcase.

## Architecture

The active runtime is designed to be straightforward and directly executable. It does not require Airflow or another workflow orchestrator.

```text
External source data / synthetic generators
                  |
                  v
       Project Python pipelines
                  |
       validation and cleaning
                  |
                  v
             PostgreSQL
        (four project schemas)
                  |
             SQL models
                  |
          +-------+-------+
          |               |
          v               v
   Streamlit dashboards  AutoML result apps
```

The four projects execute independently through `scripts/run_pipelines.py`. PostgreSQL stores their source records and analytical outputs. Streamlit apps query the prepared tables using a read-only database role.

## Run in GitHub Codespaces or locally

### Prerequisites

- Git
- Docker Engine with Docker Compose
- Python 3.10+ for the environment bootstrap script

### 1. Get the repository

```bash
git clone https://github.com/BrianSagini/data-analytics-portfolio.git
cd data-analytics-portfolio
```

In Codespaces, open the repository in a Codespace instead of cloning it to a personal computer.

### 2. Generate a private environment file

```bash
python scripts/create_env.py
```

This creates a local `.env` with unique database credentials. The script refuses to overwrite an existing file. Do not commit or share `.env`.

### 3. Start PostgreSQL and synchronize credentials

```bash
docker compose up -d --build postgres
docker compose ps
bash scripts/sync_db_credentials.sh
```

Wait for PostgreSQL to report healthy before proceeding.

### 4. Run the pipelines

Run all four projects:

```bash
docker compose run --build --rm pipeline
```

Or run a project individually:

```bash
docker compose run --build --rm pipeline python scripts/run_pipelines.py --project climate
docker compose run --rm pipeline python scripts/run_pipelines.py --project dark-store
docker compose run --rm pipeline python scripts/run_pipelines.py --project hiring
docker compose run --rm pipeline python scripts/run_pipelines.py --project fraud
```

The direct runner applies the project table schemas, loads the documented AutoML leaderboard snapshots and executes the selected project pipeline. It reports project failures through a non-zero exit status.

### 5. Start the dashboards

```bash
docker compose up -d --build dashboard-climate dashboard-darkstore dashboard-hiring dashboard-fraud automl-climate automl-darkstore automl-hiring automl-fraud
```

| Application | Default local port |
|---|---:|
| Climate Risk dashboard | 8501 |
| Dark Store dashboard | 8502 |
| Hiring Bias dashboard | 8503 |
| Fraud Pattern dashboard | 8504 |
| Climate Risk AutoML results | 8505 |
| Dark Store AutoML results | 8506 |
| Hiring Bias AutoML results | 8507 |
| Fraud Pattern AutoML results | 8508 |

In GitHub Codespaces, open the forwarded ports from the Ports panel. The four AutoML leaderboard applications run as separate Streamlit services on ports 8505–8508 and read persisted historical leaderboard snapshots; they do not retrain models.

### 6. Stop services safely

```bash
docker compose down
```

This stops and removes containers but preserves the named PostgreSQL data volume. Do not add `-v` unless you deliberately intend to delete the database volume.

## Repository structure

```text
.
├── database/                 PostgreSQL first-boot initialization
├── docker/                   Shared Python / Streamlit image
├── projects/
│   ├── 01_climate_risk_business_impact/
│   ├── 02_dark_store_intelligence/
│   ├── 03_ai_hiring_bias_detector/
│   └── 04_fraud_pattern_evolution/
├── shared/                   Database, ingestion, transformation and validation helpers
├── scripts/                  Environment setup, pipeline runner and validation utilities
├── powerbi/                  Four PBIP report and semantic-model packages
├── docs/                     Architecture, methodology, data sources and case studies
└── profile/                  GitHub profile README draft and visual assets
```

## Data provenance and responsible interpretation

The portfolio deliberately distinguishes source observations from generated assumptions:

- **Climate Risk:** Open-Meteo weather observations are real; business exposure and financial values are synthetic.
- **Dark Store:** UCI Online Retail II transactions are real historical records; store allocation, inventory and cost assumptions are synthetic.
- **AI Hiring Bias:** all applicant records, group labels, funnel outcomes and injected disparities are synthetic.
- **Fraud Pattern:** all accounts, transactions, fraud rings and labels are synthetic.

Historical model results are identified as historical and are not presented as independently reproduced current performance. A passing CI run verifies only the checks included in that workflow; it does not establish live hosted-app availability, production readiness or Power BI Desktop rendering.

Read the [data-source register](docs/data_sources.md), [architecture](docs/architecture.md), [project case studies](docs/case_studies/) and project-specific methodology notes before interpreting the outputs.

## Quality assurance

GitHub Actions checks the repository's configured quality gates, including:
- Docker Compose configuration and shell syntax.
- Python source compilation and automated tests.
- PBIP package structure and required report/model assets.
- PostgreSQL integration, project schema initialization, AutoML snapshot loading and read-only database access.

See the [implementation plan and audit log](docs/implementation-plan.md) for recorded changes, validation evidence and outstanding checks. CI passing should not be interpreted as proof that all four full pipelines or all eight Streamlit apps have been manually exercised in every environment.

## Further documentation

- [Architecture and data flow](docs/architecture.md)
- [Data sources and provenance](docs/data_sources.md)
- [Database schema](docs/database_schema.md)
- [Deployment guide](docs/deployment.md)
- [How this portfolio was built](docs/how_i_built_this.md)
- [Climate Risk methodology](docs/methodology_climate_risk.md)
- [Dark Store methodology](docs/methodology_dark_store.md)
- [Hiring Bias methodology](docs/methodology_hiring_bias.md)
- [Fraud Pattern methodology](docs/methodology_fraud_pattern.md)
- [Power BI package inventory and validation boundary](powerbi/README.md)
- [External data analytics repository benchmark](docs/benchmark-review.md)
- [Analytical project standard](docs/analysis-project-standard.md)
- [Portfolio analytical roadmap](docs/portfolio-roadmap.md)
- [Implementation plan and audit record](docs/implementation-plan.md)

---

<p align="center">
  <strong>Finance · Business Intelligence · Data Analytics · Data Engineering · Data Science · Applied AI</strong><br/>
  <sub>Built to demonstrate practical analytical thinking, transparent assumptions and reproducible delivery.</sub>
</p>
