# Database Schema

The portfolio uses one PostgreSQL database, analytics, with four project schemas:

- climate_risk — locations, daily climate observations, risk scores and scenario financial impact.
- dark_store — stores, products, orders, order items, inventory snapshots and operational analytics.
- hiring_bias — synthetic candidates, fairness metrics and audit-model coefficients.
- fraud_pattern — synthetic accounts and transactions, graph metrics, anomaly scores, evaluation, trends and explainable alerts.

Each project keeps its table definitions in sql/001_schema.sql. These idempotent schema files are applied by scripts/run_pipelines.py before a pipeline is executed.

Subsequent SQL files compute project-specific analytics. The direct pipeline runner invokes the SQL transformations after loading their source tables.

## Roles

- analytics is the pipeline and transformation role.
- analytics_ro is the read-only role used by Streamlit dashboards.

The bootstrap script grants schema usage and default SELECT privileges to analytics_ro. Existing PostgreSQL volumes are not reinitialized when bootstrap scripts change; update existing role credentials and grants explicitly where required.

## Reproducibility

The four synthetic-data projects use fixed random seeds. Pipeline loads use natural-key upserts so reruns refresh existing records rather than blindly appending duplicates. Data-source and synthetic-data assumptions are described in each methodology document.
