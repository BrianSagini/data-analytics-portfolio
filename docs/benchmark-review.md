# External repository benchmark

**Reviewed:** 14 December 2026  
**Purpose:** Improve the discoverability, visual evidence, documentation and technical credibility of this finance- and business-focused analytics portfolio.

Star counts are approximate GitHub observations captured on the review date; they change over time. These projects are reference points, not direct substitutes for this portfolio. No external source code or branding is copied.

## Most relevant references

| Repository | Approx. stars | Why it is relevant | Practices to adapt |
|---|---:|---|---|
| [jrieke/best-of-streamlit](https://github.com/jrieke/best-of-streamlit) | 1.4k | Curated gallery of Streamlit apps, including machine-learning and business applications; includes a dedicated screenshots directory. | A visual gallery, concise project labels, screenshots that let visitors compare apps quickly, and category-based navigation. |
| [MarcSkovMadsen/awesome-streamlit](https://github.com/MarcSkovMadsen/awesome-streamlit) | 2.3k | Large community collection of Streamlit examples and components. | Treat the apps as distinct experiences; make the technology and purpose obvious; avoid a single undifferentiated wall of links. |
| [streamlit/streamlit](https://github.com/streamlit/streamlit) | 46.7k | The framework itself and its official documentation conventions. | Clear app identity, consistent navigation, readable visual hierarchy and accessible application descriptions. |
| [streamlit/llm-examples](https://github.com/streamlit/llm-examples) | 961 | Focused examples of interactive AI applications. | Explain the user task, show the interface, distinguish an example from a production service, and make setup expectations clear. |
| [streamlit/demo-uber-nyc-pickups](https://github.com/streamlit/demo-uber-nyc-pickups) | 371 | A focused data-visualization application with interactive exploration. | Lead with the analytical question, make filters and map/chart outputs central, and keep the app focused on a coherent use case. |
| [DataTalksClub/machine-learning-zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | 15.1k | Well-known ML engineering curriculum with modular topics, project material, deployment and supporting images. | Separate problem framing, data preparation, modelling, evaluation and deployment; document how a result was obtained. |
| [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | 15.7k | Practical ML lifecycle and operations reference. | Make experiment provenance, reproducibility, deployment and monitoring boundaries explicit. |
| [DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) | 47k | High-star end-to-end data engineering learning repository. | Modular project navigation, prerequisites, step-by-step execution, architecture diagrams and clearly scoped deliverables. |

## What this means for this portfolio

There are relatively few high-star repositories that are a direct match for a single personal portfolio containing finance/business analytics, data engineering, BI dashboards and machine-learning examples. The references above are therefore split into three useful groups:

1. **Visual presentation references:** best-of-streamlit, awesome-streamlit and Streamlit's official demos.
2. **Machine-learning delivery references:** machine-learning-zoomcamp and mlops-zoomcamp.
3. **Data engineering and reproducibility references:** data-engineering-zoomcamp.

The portfolio should borrow the repeatable presentation practices, not copy another repository's content or architecture.

## Adaptation checklist

| Reference practice | Portfolio implementation |
|---|---|
| Gallery-first discovery | Root README has a screenshot gallery covering each project's business dashboard and ML-results view. |
| Dedicated screenshot assets | All eight captures are stored in docs/screenshots with a timestamped capture manifest. |
| Project-specific navigation | Each project has a full README, a link back to the portfolio, direct hosted-app links and its own screenshots. |
| Business question before tooling | Project READMEs explain the business question, provenance, analytical workflow and interpretation before setup detail. |
| Results with context | Historical AutoML scores are tied to their notebook snapshot date and caveats; no current performance claim is inferred. |
| Reproducibility | Root setup guide and project-specific commands document the Python, PostgreSQL, Docker Compose and Streamlit workflow. |
| Technical credibility | CI, automated tests, schema checks and provenance records remain visible; CI scope is not overstated. |
| Responsible use | Synthetic data, fairness limitations, fraud-model caveats and climate heuristic limitations remain explicit. |

## Visual evidence policy

- Use genuine screenshots of the four published Streamlit business dashboards and four companion AutoML leaderboard applications.
- Do not use Power BI screenshots as the portfolio's primary visual evidence. PBIP source packages remain preserved as optional supporting assets.
- Do not fabricate a screenshot if a hosted app is asleep, unavailable, empty or showing a database error.
- Identify AutoML screenshots as archived leaderboard views, not live training sessions.
- Keep screenshots readable at normal desktop size and re-capture them when an app's layout changes materially.
