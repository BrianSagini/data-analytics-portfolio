# Portfolio analytical roadmap

This roadmap shows the common lifecycle demonstrated across the four projects. Individual projects use only the stages that are appropriate to their business question.

```mermaid
flowchart TD
    A["Business problem and stakeholder question"] --> B["Source data and provenance"]
    B --> C["Ingestion and raw-data capture"]
    C --> D["Data profiling and validation"]
    D --> E["Cleaning and transformation"]
    E --> F["PostgreSQL project schema and analytical models"]
    F --> G["Exploratory and descriptive analysis"]
    G --> H{"Predictive or advanced method justified?"}
    H -- Yes --> I["Model development and evaluation"]
    H -- No --> J["Business measures and comparisons"]
    I --> K["Interpretation, caveats and business implications"]
    J --> K
    K --> L["Streamlit dashboard and ML-results view"]
    L --> M["Case study, reproducibility and quality checks"]
```

## How the four projects apply the lifecycle

| Project | Primary analytical path | Main communication output |
|---|---|---|
| Climate Risk & Business Impact Analyzer | Weather ingestion → climate indicators → heuristic risk scores → scenario-based financial impact → historical AutoML comparison | Location-level climate exposure and scenario dashboard |
| Dark Store Intelligence | Retail transaction ingestion → cleaning → order/product models → demand and inventory simulation → forecasting comparison | Store, demand, fulfilment and profitability dashboard |
| AI Hiring Bias Detector | Synthetic applicant generation → recruitment funnel analysis → group selection rates → fairness measures → separate predictive model comparison | Fairness-audit dashboard; not a candidate-selection tool |
| Fraud Pattern Evolution Tracker | Synthetic transaction generation → anomaly detection → graph relationships → explainable alerts → model evaluation | Fraud trends, account clusters and alert investigation dashboard |

## Execution model

The active workflow is direct Python execution, PostgreSQL and Streamlit. It does not require Airflow.

- Run one project using scripts/run_pipelines.py with its documented project key.
- Run all four projects with Docker Compose using the root README instructions.
- Keep dashboard database access read-only.
- Use CI to validate configured quality gates; do not interpret a passing CI run as proof of production readiness or live hosted-app availability.

For the implementation details, see [Architecture](architecture.md), [Database schema](database_schema.md), [Data sources](data_sources.md) and the four [project case studies](case_studies/).
