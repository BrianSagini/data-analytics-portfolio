# Climate Risk & Business Impact Analyzer

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Open-Meteo](https://img.shields.io/badge/Data-Open--Meteo-2D6A4F)](https://open-meteo.com/)

[← Back to the complete analytics portfolio](../../README.md) · [Case study](../../docs/case_studies/01-climate-risk-business-impact.md) · [Methodology](../../docs/methodology_climate_risk.md) · [Data sources](../../docs/data_sources.md)

A climate-risk analytics prototype that combines observed historical weather with explicitly synthetic business exposure assumptions. It converts selected climate indicators into transparent location-level risk scores and scenario-based estimates of potential asset impact.

> **Interpretation note:** This is a portfolio demonstration using a heuristic score and illustrative financial assumptions. It is not an actuarial model, catastrophe model, insurance pricing tool or validated estimate of expected loss.

## Application screenshots

The images below are genuine browser captures of the repository's Streamlit applications, run locally against a freshly populated project database. They are not mockups. The AutoML view is a historical leaderboard snapshot rather than a live training session.

| Business dashboard | Machine-learning results |
|---|---|
| ![Climate Risk Streamlit dashboard](../../docs/screenshots/climate-dashboard.png) | ![Climate Risk H2O AutoML leaderboard](../../docs/screenshots/climate-automl.png) |

## Business question

How can an organisation compare selected climate-related indicators across locations and explore how different severity assumptions change an illustrative estimate of asset exposure?

The project demonstrates a data workflow for bringing environmental observations and business-context assumptions into one analytical model. It is intended to support exploration and identify where more detailed exposure data or specialist modelling would be required.

## Data and provenance

| Component | Source / treatment | Interpretation |
|---|---|---|
| Daily maximum and minimum temperature | Open-Meteo Historical Weather API | Real historical observations |
| Daily precipitation | Open-Meteo Historical Weather API | Real historical observations |
| Maximum wind speed | Open-Meteo Historical Weather API | Real historical observations |
| Location coordinates | Defined for ten US cities in the project | Geographic reference points |
| Industry, annual revenue and asset value | Generated project assumptions | Synthetic; not actual company disclosures |

The pipeline requests approximately three years of daily weather history for ten locations. Open-Meteo's historical archive is keyless for this request volume. Attribution and licensing information are recorded in the [data-source register](../../docs/data_sources.md).

**Synthetic-data boundary:** Industry labels, annual revenue and asset values are illustrative placeholders. They are flagged in the database and must not be represented as real company or client financial information.

## Analytical workflow

1. Extract daily weather observations from the Open-Meteo historical archive.
2. Persist raw API responses for traceability.
3. Validate required fields, nullability and plausible numeric ranges.
4. Load weather observations and synthetic location exposures into PostgreSQL.
5. Aggregate selected indicators into annual location-level risk scores.
6. Apply mild, moderate and severe scenario multipliers to estimate illustrative financial impact.
7. Serve the resulting SQL-backed measures through the Streamlit dashboard and retained Power BI report package.

## Risk methodology

The current demonstration score is a capped, transparent heuristic:

```text
risk_score = min(100,
    extreme_heat_days × 1.5
  + heavy_precip_days × 2.0
  + max(temp_anomaly_c, 0) × 10.0
)
```

Illustrative financial impact is calculated as:

```text
estimated_impact_usd =
    (risk_score / 100) × asset_value_usd × scenario_multiplier
```

| Scenario | Multiplier |
|---|---:|
| Mild | 2% |
| Moderate | 5% |
| Severe | 12% |

These weights and multipliers are demonstration assumptions, not parameters calibrated to observed insured losses, engineering damage functions or actuarial experience. See the [full methodology note](../../docs/methodology_climate_risk.md).

## Dashboard and analytical outputs

The Streamlit dashboard reads the prepared PostgreSQL tables rather than recalculating metrics in the presentation layer. Its current views include:

- Highest and average risk score for the latest available year.
- A geographic view of location-level risk.
- Annual risk-score trends by location.
- Scenario-based estimated financial impact by location.
- Location and scenario filters.

The dashboard's business exposure caption explicitly identifies the financial assumptions as synthetic. The application is designed to make the scoring and assumptions inspectable rather than conceal them behind a black-box prediction.

- [Climate Risk dashboard](https://climate-risk-business-impact.streamlit.app/)
- [Climate Risk AutoML results](https://climate-risk-automl.streamlit.app/)
- [Power BI project package](../../powerbi/01_climate_risk_business_impact/ClimateRisk.pbip)

Deployment links are provided for portfolio navigation; their current availability is not guaranteed by repository CI.

## Recorded AutoML model results

The archived H2O AutoML leaderboard from **20 September 2026** contains 22 candidate models for the target `monthly_risk_score`. Its rank-one model was a Gradient Boosting Machine (GBM).

| Recorded measure | Leaderboard result |
|---|---:|
| Model family | GBM |
| Mean absolute error (MAE) | 1.0456 |
| Root mean squared error (RMSE) | 2.3435 |
| Mean squared error (MSE) | 5.4922 |
| Root mean squared log error (RMSLE) | 0.0790 |

These are historical leaderboard metrics copied from the saved output of the [original climate-risk modelling notebook](https://github.com/BrianSagini/climate-risk-business-impact-analyzer/blob/master/climate_risk_model.ipynb). They are not a new training run or an independent validation on the current monorepo branch. The target is a project-generated monthly risk score, not observed insured loss or verified physical damage. Consequently, low prediction error against this target does not establish that the heuristic risk score is scientifically valid or that the model predicts real-world climate losses.

The companion AutoML page displays the archived leaderboard snapshot; it does not retrain the models.

## Repository components

| Path | Purpose |
|---|---|
| `pipeline.py` | Weather extraction, validation, loading and analytical task orchestration |
| `sql/` | PostgreSQL schema and risk / financial-impact transformations |
| `dashboard/app.py` | Streamlit decision-support dashboard |
| `automl/app.py` | Persisted AutoML leaderboard presentation |

Shared database and validation utilities are located in the repository's `shared/` directory. Run instructions are maintained in the [root README](../../README.md).

## Reproducibility

From the repository root, after creating the private environment file and starting PostgreSQL as described in the root README:

```bash
docker compose run --build --rm pipeline python scripts/run_pipelines.py --project climate
```

Then start the dashboard service:

```bash
docker compose up -d --build dashboard-climate
```

The local dashboard port is 8501 by default. In GitHub Codespaces, use the forwarded port shown in the Ports panel.

## Repository structure

```text
01_climate_risk_business_impact/
├── pipeline.py              # Weather extraction, validation and loading
├── data_raw/                # Raw source-response storage location
├── sql/
│   ├── 001_schema.sql
│   ├── 002_risk_scores.sql
│   ├── 003_financial_impact.sql
│   └── 004_powerbi_views.sql
├── dashboard/app.py         # Streamlit dashboard
└── automl/app.py            # Historical AutoML leaderboard view
```

## Getting started

The project is executed from the portfolio repository root so it can use the shared database, validation utilities and Docker environment. It is not a standalone notebook.

**Requirements:** GitHub Codespaces or a machine with Docker Engine and the Docker Compose plugin. Python 3.10+ is needed for the environment bootstrap script.

1. Create the private environment file with `python scripts/create_env.py`.
2. Start PostgreSQL with `docker compose up -d --build postgres`.
3. Synchronize database credentials with `bash scripts/sync_db_credentials.sh`.
4. Run this project:

```bash
docker compose run --build --rm pipeline python scripts/run_pipelines.py --project climate
```

5. Start the dashboard:

```bash
docker compose up -d --build dashboard-climate
```

The dashboard is available on local port **8501** by default. In Codespaces, open the forwarded port from the Ports panel. See the [root setup guide](../../README.md#run-in-github-codespaces-or-locally) for environment details and safe shutdown instructions.

## Limitations and responsible interpretation

- The risk score is a heuristic, not a scientifically validated climate-risk model.
- The model has not been back-tested against real asset damage or insurance loss events.
- The temperature anomaly baseline uses the earliest year in a short history window; it is not a 30-year climate normal.
- The latest calendar year may be incomplete and should be treated as year-to-date.
- Scenario multipliers are illustrative and are not derived from claims, reinsurance pricing or validated damage functions.
- Synthetic business exposures must never be described as actual company or client data.
- A production assessment would require asset-level geospatial data, hazard-specific vulnerability functions, credible climate scenarios, uncertainty analysis and specialist review.

## Potential next improvements

- Compare a longer historical baseline with recognised climate normals.
- Add hazard-specific exposure and vulnerability dimensions.
- Quantify uncertainty and sensitivity to score weights and scenario multipliers.
- Back-test indicators against documented historical loss events where suitable data is available.
- Add provenance and freshness metadata to every reporting layer.

---

**Focus areas:** Climate Analytics · Risk Modelling · Geospatial Analysis · Financial Impact Scenarios · Python · PostgreSQL · Streamlit

*Educational and portfolio use only. Not an actuarial opinion, financial forecast, insurance quote or production risk-control system.*
