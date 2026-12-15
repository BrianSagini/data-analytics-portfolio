# Dark Store Intelligence

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![UCI Dataset](https://img.shields.io/badge/Dataset-UCI%20Online%20Retail%20II-2D6A4F)](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

[← Back to the complete analytics portfolio](../../README.md) · [Case study](../../docs/case_studies/02-dark-store-intelligence.md) · [Methodology](../../docs/methodology_dark_store.md) · [Data sources](../../docs/data_sources.md)

A retail and fulfilment analytics prototype built around historical online retail transactions. The project enriches observed order activity with a hypothetical six-location dark-store network and simulated inventory and cost assumptions to demonstrate operational reporting.

> **Interpretation note:** The source transactions are real historical records, but the dark stores, inventory history and profitability assumptions are synthetic. Results describe the analytical simulation, not the actual operations or financial performance of the source retailer.

## Application screenshots

The images below are genuine browser captures of the local Streamlit retail dashboard and its companion historical H2O AutoML leaderboard, populated by the project's documented pipeline. Store allocation and financial assumptions remain synthetic, as explained below.

| Business dashboard | Machine-learning results |
|---|---|
| ![Dark Store Streamlit dashboard](../../docs/screenshots/dark-store-dashboard.png) | ![Dark Store H2O AutoML leaderboard](../../docs/screenshots/dark-store-automl.png) |

## Business question

How might an online retailer explore demand patterns, fulfilment activity, inventory coverage and indicative store economics when transaction-level data is mapped to a hypothetical multi-location fulfilment network?

The project demonstrates how transactional data can be transformed into operational measures and reporting tables that support exploratory retail decisions.

## Data and provenance

| Component | Source / treatment | Interpretation |
|---|---|---|
| Online retail transactions | UCI Online Retail II, `Year 2010-2011` sheet | Real historical transaction line items |
| Invoice, product, quantity, price, date and country | Original dataset fields | Observed source attributes |
| Store network and store metadata | Six project-defined fulfilment locations | Synthetic |
| Order-to-store assignment | Deterministic rules using country and customer/invoice identifiers | Simulated allocation |
| Inventory snapshots and restocking | Generated from selected product demand | Synthetic simulation |
| Cost of goods and operating expense | Explicit project assumptions | Synthetic financial assumptions |

The selected UCI sheet contains approximately 541,000 transaction line items from a UK-based online retailer during 2010–2011. The source dataset does not include a dark-store network, store-level inventory history or the cost dimensions needed for the profitability simulation.

The cleaning process excludes cancelled invoices and rows with non-positive quantities or prices. See the [data-source register](../../docs/data_sources.md) for attribution and licensing details.

## Analytical workflow

1. Download the UCI Online Retail II source archive.
2. Read the `Year 2010-2011` worksheet and standardise field names.
3. Exclude cancelled invoices and invalid quantity / price records.
4. Validate transaction fields and build product, order and order-item records.
5. Assign orders to a hypothetical six-location fulfilment network using deterministic country/customer rules.
6. Simulate inventory snapshots for selected high-volume products.
7. Calculate daily store performance, inventory indicators, indicative profitability and cross-store revenue correlations.
8. Publish reporting tables for Streamlit and the retained Power BI package.

## Analytical outputs

| Area | Measures / analysis | Business question |
|---|---|---|
| Trading performance | Daily revenue, orders and units by store | Where is observed demand concentrated in the simulation? |
| Product activity | Product and order-item records | Which products contribute to transaction activity? |
| Inventory | Stock coverage, days of supply, turnover and stockout proxies | Which simulated products may require replenishment? |
| Store economics | Monthly profitability estimates | How sensitive are indicative store results to cost assumptions? |
| Network comparison | Weekly revenue correlations | Which assigned store demand series move together? |

The Streamlit dashboard presents total revenue, total orders and store count, a fulfilment-network map, weekly revenue trends, inventory analysis, profitability and cross-store comparisons.

## Recorded demand-forecasting results

The archived H2O AutoML leaderboard dated **20 September 2026** contains 28 candidate models for the target `units_demanded`. The rank-one entry is a Deep Learning model.

| Recorded measure | Leaderboard result |
|---|---:|
| Model family | Deep Learning |
| Mean absolute error (MAE) | 12.7503 units |
| Root mean squared error (RMSE) | 51.2797 units |
| Mean squared error (MSE) | 2,629.6097 units² |

These figures are historical metrics from the saved output of the [original demand-forecasting notebook](https://github.com/BrianSagini/dark-store-intelligence-dashboard/blob/master/demand_forecast_model.ipynb). They have not been reproduced through a fresh training run on the current branch. The relatively large gap between MAE and RMSE indicates that some prediction errors were substantially larger than the typical absolute error. Forecast usefulness would need to be assessed against a simple baseline, a clearly defined time-based holdout, product-level demand variability and the operational cost of over- or under-forecasting.

The target and fulfilment network are part of a simulation built on historical retail transactions. These scores are not evidence of forecast accuracy for a real retailer or live dark-store network. The companion AutoML page presents the archived leaderboard; it does not retrain the models.

## Simulation assumptions

The current build uses six hypothetical fulfilment locations. UK orders are assigned among three UK locations using a deterministic customer/invoice hash; Ireland/EIRE orders are assigned to Dublin; selected European countries are assigned to Amsterdam; other countries use a fallback location.

Inventory is simulated for a selected group of high-volume products using starting stock and a restock-to-par assumption. The current cost assumptions include a 42% cost-of-goods rate and operating expense of $4 per square foot per month. These assumptions are illustrative and should not be interpreted as actual retailer costs.

Cross-store revenue correlation is a descriptive comparison of the simulated store series. It is not evidence of cannibalisation, causal substitution or optimal warehouse placement.

## Dashboard and companion assets

- [Dark Store Intelligence dashboard](https://dark-store-intelligence.streamlit.app/)
- [Dark Store AutoML results](https://dark-store-automl.streamlit.app/)
- [Power BI project package](../../powerbi/02_dark_store_intelligence/DarkStoreIntelligence.pbip)

Deployment links are included for portfolio navigation; their current availability is not guaranteed by repository CI.

## Repository components

| Path | Purpose |
|---|---|
| `pipeline.py` | Source download, cleaning, validation, store assignment, inventory simulation and loading |
| `sql/` | PostgreSQL schema, store metrics, inventory, profitability and correlation models |
| `dashboard/app.py` | Streamlit operational dashboard |
| `automl/app.py` | Persisted AutoML leaderboard presentation |

## Reproducibility

From the repository root, after creating the private environment file and starting PostgreSQL as described in the root README:

```bash
docker compose run --build --rm pipeline python scripts/run_pipelines.py --project dark-store
```

Then start the dashboard:

```bash
docker compose up -d --build dashboard-darkstore
```

The local dashboard port is 8502 by default. In GitHub Codespaces, use the forwarded port shown in the Ports panel.

## Repository structure

```text
02_dark_store_intelligence/
├── pipeline.py              # Source ingestion, simulation and loading
├── data_raw/                # Downloaded source-data storage location
├── sql/
│   ├── 001_schema.sql
│   ├── 002_store_daily_metrics.sql
│   ├── 003_inventory_analysis.sql
│   ├── 004_store_profitability.sql
│   ├── 005_cross_store_correlation.sql
│   └── 006_powerbi_views.sql
├── dashboard/app.py         # Streamlit operations dashboard
└── automl/app.py            # Historical AutoML leaderboard view
```

## Getting started

The project runs through the shared portfolio environment; execute commands from the repository root rather than treating `pipeline.py` as a standalone script.

**Requirements:** GitHub Codespaces or a machine with Docker Engine and the Docker Compose plugin. Python 3.10+ is needed for the environment bootstrap script.

1. Create the private environment file with `python scripts/create_env.py`.
2. Start PostgreSQL with `docker compose up -d --build postgres`.
3. Synchronize database credentials with `bash scripts/sync_db_credentials.sh`.
4. Run the project pipeline:

```bash
docker compose run --build --rm pipeline python scripts/run_pipelines.py --project dark-store
```

5. Start the dashboard:

```bash
docker compose up -d --build dashboard-darkstore
```

The dashboard is available on local port **8502** by default. In Codespaces, open the forwarded port from the Ports panel. See the [root setup guide](../../README.md#run-in-github-codespaces-or-locally) for environment details and safe shutdown instructions.

## Limitations and responsible interpretation

- The source data is historical and represents one online retailer; it is not a current market-wide demand sample.
- The source data has no actual store or inventory dimensions. These are simulated.
- Store assignment is deterministic and does not optimise delivery time, capacity, distance or fulfilment cost.
- The inventory simulation uses simplified restocking assumptions and does not model supplier lead times, purchase orders, shrinkage, substitutions or capacity constraints.
- Cost of goods and operating expenses are illustrative; profitability is not actual retailer financial performance.
- Correlation is not causation and does not establish store cannibalisation.
- The project is an analytical demonstration, not a live warehouse-management or replenishment system.

## Potential next improvements

- Add delivery distance, service-area and fulfilment-capacity constraints.
- Model supplier lead times, safety stock, demand variability and service levels.
- Compare deterministic assignment with optimisation-based allocation.
- Run sensitivity analysis on cost, rent and inventory assumptions.
- Add out-of-stock and lost-sales scenarios using explicitly labelled simulated demand.

---

**Focus areas:** Retail Analytics · Supply Chain Analytics · Inventory Management · Commercial Performance · Python · SQL · PostgreSQL · Streamlit

*Educational and portfolio use only. Synthetic store and financial assumptions are not operational recommendations or audited financial results.*
