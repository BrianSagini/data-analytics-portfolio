<p align="center">
  <img src="profile/assets/profile-banner.svg" alt="Brian Sagini Nyakonu — Finance, Business Intelligence, Data Science and AI" width="100%" />
</p>

<p align="center">
  <strong>Finance &amp; Business Intelligence | Data Science | Applied AI</strong><br/>
  A portfolio of practical analytical systems built around real business questions, transparent methods and decision support.
</p>

<p align="center">
  <a href="profile/README.md">View the professional GitHub profile README draft</a>
</p>

---

# Data Analytics Portfolio

Four analytics projects, one shared Airflow + Postgres stack, a genuinely different problem in
each: climate risk scoring, retail fulfillment economics, hiring-fairness auditing, and fraud
detection with graph analytics. Every pipeline ingests data (real where I could get it, honestly
labeled synthetic where I couldn't), validates and transforms it, loads it into Postgres, computes
its analytics in SQL, and serves both a Streamlit dashboard and a Power BI report from the same
underlying views.

| # | Project | Data | Dashboard | H2O AutoML |
|---|---|---|---|---|
| 1 | [Climate Risk & Business Impact](projects/01_climate_risk_business_impact/) | Real (Open-Meteo) + synthetic business exposure | [Dashboard app](https://climate-risk-business-impact.streamlit.app/) | [AutoML results](https://climate-risk-automl.streamlit.app/) |
| 2 | [Dark Store Intelligence](projects/02_dark_store_intelligence/) | Real (UCI Online Retail II) + synthetic store/inventory | [Dashboard app](https://dark-store-intelligence.streamlit.app/) | [AutoML results](https://dark-store-automl.streamlit.app/) |
| 3 | [AI Hiring Bias Detector](projects/03_ai_hiring_bias_detector/) | 100% synthetic (documented bias injection) | [Dashboard app](https://ai-hiring-bias-detector.streamlit.app/) | [AutoML results](https://ai-hiring-bias-automl.streamlit.app/) |
| 4 | [Fraud Pattern Evolution Tracker](projects/04_fraud_pattern_evolution/) | 100% synthetic (documented fraud-ring injection) | [Dashboard app](https://fraud-pattern-evolution.streamlit.app/) | [AutoML results](https://fraud-pattern-automl.streamlit.app/) |

*Deployment links are provided as portfolio endpoints; current availability is not verified by the repository CI.*

Each is also published as its own self-contained repo if you want to see one in isolation:
[climate-risk-business-impact-analyzer](https://github.com/BrianSagini/climate-risk-business-impact-analyzer),
[dark-store-intelligence-dashboard](https://github.com/BrianSagini/dark-store-intelligence-dashboard),
[ai-hiring-bias-detector](https://github.com/BrianSagini/ai-hiring-bias-detector),
[fraud-pattern-evolution-tracker](https://github.com/BrianSagini/fraud-pattern-evolution-tracker).
This repo is where I actually built and ran them together, sharing one Airflow instance.

Explore the [project case studies](docs/case_studies/) for the business questions, data provenance,
analytical workflow, outputs and limitations. See `docs/data_sources.md` and the methodology guides
for detailed source attribution, formulas, assumptions and responsible interpretation.

## Project case studies

| Project | Case study |
|---|---|
| Climate Risk & Business Impact | [Business question, risk scoring and scenario analysis](docs/case_studies/01-climate-risk-business-impact.md) |
| Dark Store Intelligence | [Retail demand, inventory simulation and operational analytics](docs/case_studies/02-dark-store-intelligence.md) |
| AI Hiring Bias Detector | [Fairness metrics and responsible-AI audit](docs/case_studies/03-ai-hiring-bias-detector.md) |
| Fraud Pattern Evolution Tracker | [Graph analytics, anomaly detection and evaluation](docs/case_studies/04-fraud-pattern-evolution.md) |

## Running it

```bash
python scripts/create_env.py
# Creates .env with unique passwords and Airflow encryption/JWT secrets.
# It refuses to overwrite an existing .env and never prints secret values.

docker compose up -d --build postgres airflow-init airflow-apiserver airflow-scheduler airflow-dag-processor
docker compose ps   # airflow-init should exit 0; the other services should become healthy
```

Airflow is available at http://localhost:8081. You can manage the DAGs there or through the CLI:

```bash
docker compose exec airflow-scheduler airflow dags unpause climate_risk_pipeline
docker compose exec airflow-scheduler airflow dags trigger climate_risk_pipeline
```

DAG ids: `climate_risk_pipeline`, `dark_store_pipeline`, `hiring_bias_pipeline`,
`fraud_pattern_pipeline`. Once a DAG's completed at least one run, bring up its dashboard:

```bash
docker compose up -d --build dashboard-climate     # :8501
docker compose up -d --build dashboard-darkstore    # :8502
docker compose up -d --build dashboard-hiring       # :8503
docker compose up -d --build dashboard-fraud        # :8504
```

`docker compose down` shuts everything down without touching the data.

## How it's laid out

```
airflow/dags/            one DAG per project
database/init/           first-boot Postgres bootstrap (roles, schemas)
shared/                  ingestion/validation/database helpers used by every DAG
projects/0N_*/           each project's pipeline.py, sql/, dashboard/app.py, data_raw/
powerbi/0N_*/            each project's .pbip report, mirrored from its standalone repo
docs/                    architecture, data sources, methodology, case studies, build log
```

The stack is intentionally isolated from other applications: it has its own PostgreSQL service,
Airflow deployment, and configurable development ports. The design rationale and local setup
assumptions are documented in `docs/environment_audit.md` and `docs/architecture.md`.

## Power BI

Every project's Postgres schema exposes read-only `*.powerbi_*` views for reporting.
The four text-based PBIP report packages and semantic models are now tracked in this repository.
The package inventory and standalone source snapshots are documented in
[`powerbi/README.md`](powerbi/README.md). The report structures have been restored and their
relative report-to-model paths checked; opening, refreshing and rendering every report in Power BI
Desktop remains a separate validation step and is not claimed as completed here.

```
powerbi/01_climate_risk_business_impact/  ClimateRisk.pbip + report + semantic model
powerbi/02_dark_store_intelligence/       DarkStoreIntelligence.pbip + report + semantic model
powerbi/03_ai_hiring_bias_detector/       HiringBiasDetector.pbip + report + semantic model
powerbi/04_fraud_pattern_evolution/       FraudPatternEvolution.pbip + report + semantic model
```

All four PBIP entry points and report/semantic-model source trees are now tracked in this monorepo.
The canonical standalone sources, source snapshots, packaging inventory, validation boundary, and
safe synchronization rules are documented in [`powerbi/README.md`](powerbi/README.md). Full design
reasoning and build history are documented in `docs/how_i_built_this.md` and the project-specific guides.

## Everything else I verified

The repository includes historical records of Airflow runs, headless-browser testing, and KPI
reconciliation in `docs/how_i_built_this.md` and `scripts/browser_test_results.json`. These records
describe checks performed in September 2026; they are historical evidence, not a current health
check. Live dashboard availability and current pipeline execution have not been independently
verified as part of this repository review.

## If something breaks

- **Airflow apiserver crashes with `api_auth/jwt_secret must be set!`**: `AIRFLOW_FERNET_KEY` /
  `AIRFLOW_JWT_SECRET` are empty in `.env` — generate real values (see Running it above).
- **`permission denied for schema public` during `airflow db migrate`**: only comes up if you
  changed `database/init/01_init.sh` and recreated the `postgres_data` volume — Postgres 15+
  stopped granting `CREATE` on `public` by default; the init script already handles it.
- **A dashboard shows "No data yet"**: its DAG hasn't completed a run — trigger it and wait;
  Dark Store in particular takes 30–40 minutes because it parses a real ~45MB spreadsheet.
