# Analytical project standard

This is the portfolio-wide standard for presenting an analytical project. It adapts the accessible project catalogue approach in AlexTheAnalyst/PortfolioProjects and the staged, reproducible SQL analysis approach in DataWithBaraa/sql-data-analytics-project. It is tailored to this repository's finance, business intelligence, data engineering, data science and applied AI focus.

## 1. Start with the decision, not the tool

Every project must state:

- The business problem and the decision or investigation it supports.
- The intended user or stakeholder.
- The primary analytical questions.
- The measures, outcomes or evidence needed to answer those questions.
- What the project does not claim to establish.

Avoid generic openings such as "This project uses Python and SQL." Lead with the problem and the value of the analysis.

## 2. Establish data provenance

Document each data source and distinguish:

- Original observations or public source records.
- Generated, simulated or synthetic records.
- Enrichment fields and assumptions.
- Data transformations and exclusions.
- Known quality limitations, licensing and attribution requirements.

Use a data dictionary for important fields. Never present generated financial, operational or demographic assumptions as observed facts.

## 3. Follow a traceable analytical workflow

Use the stages that fit the project; do not add irrelevant stages just to make every project look identical.

| Stage | Questions to answer | Expected evidence |
|---|---|---|
| 01 — Problem framing | What decision or analytical question is being explored? | Business question, scope, definitions and success criteria. |
| 02 — Source and ingestion | Where does the data come from and how is it acquired? | Source register, extraction code, data files or API references. |
| 03 — Profiling and quality | What is missing, invalid, duplicated, inconsistent or unusual? | Quality checks, validation output and treatment decisions. |
| 04 — Transformation and modelling | How are records cleaned, joined, structured and measured? | Python transformations, SQL scripts, schema/model documentation. |
| 05 — Exploration and analysis | What patterns, comparisons, trends or segments answer the question? | Ordered SQL/notebook analyses, descriptive statistics and charts. |
| 06 — Predictive or advanced methods | Is a model or advanced method justified? What is the baseline and evaluation design? | Feature/target definitions, validation design, metrics, error analysis and caveats. |
| 07 — Communication | What should a stakeholder notice and what action or further investigation follows? | Dashboard, report, recommendations and limitations. |
| 08 — Reproduction and assurance | Can another person reproduce the work and understand its boundaries? | Setup instructions, run commands, tests, provenance and known issues. |

## 4. Organise source assets for discovery

Recommended pattern for new projects:

    project-name/
    ├── README.md
    ├── data/
    │   ├── raw/                 # only where redistribution is permitted
    │   └── processed/
    ├── notebooks/               # exploratory and explanatory work
    ├── sql/                     # ordered SQL analysis and data models
    ├── src/                     # reusable production-style Python modules
    ├── app/                     # Streamlit or other presentation layer
    ├── tests/
    └── docs/
        ├── data-dictionary.md
        ├── methodology.md
        └── roadmap.md

This is a guide, not a mandate to restructure existing working projects. The current portfolio uses its established shared, projects, database, scripts and docs layout. Preserve that architecture unless a measured engineering reason justifies a change.

## 5. Explain results as evidence

For every reported metric:

- Identify the dataset, target, date/snapshot and evaluation split.
- State the metric definition and whether higher or lower is better.
- Include a business interpretation, not just a score.
- Describe class imbalance, leakage, threshold selection, uncertainty or other relevant caveats.
- Distinguish training results, validation results, test results and historical snapshots.
- Never infer business value or operational readiness from a model metric alone.

For descriptive analytics, explain the population, time window, units, denominators and any assumptions behind the result.

## 6. Make the README useful to three audiences

- **Recruiter / hiring manager:** can understand the problem, your contribution, tools and outcome in under a minute.
- **Business stakeholder:** can understand the decision question, key findings, assumptions and limitations.
- **Technical reviewer:** can find the architecture, source data, scripts, setup, validation, tests and reproduction steps.

The opening of the README should provide a concise project summary, the business question, key deliverables and links to the application and case study. Deeper technical detail follows.

## 7. Portfolio quality checklist

- [ ] Business problem and audience are explicit.
- [ ] Dataset provenance and synthetic assumptions are unambiguous.
- [ ] Analytical workflow is ordered and traceable to source files.
- [ ] Important fields, measures and targets are defined.
- [ ] Methods and evaluation design are appropriate to the question.
- [ ] Results have context, units and limitations.
- [ ] Genuine screenshots show the actual application and useful data.
- [ ] Setup and run instructions match the current repository.
- [ ] Tests and validation evidence are documented accurately.
- [ ] No unsupported claims of production readiness or real-world performance.
