# External data analytics repository benchmark

**Reviewed:** 15 December 2026  
**Purpose:** Improve the discoverability, analytical storytelling, visual evidence, documentation and technical credibility of this finance- and business-focused portfolio.

Star counts are GitHub API observations made on the review date. They change over time. These repositories are reference points, not direct substitutes for this portfolio. No source code, datasets, branding or written material is copied.

## Primary data-analysis references

| Repository | Stars checked 15 Dec 2026 | Why it is relevant | Practices to adapt |
|---|---:|---|---|
| [AlexTheAnalyst/PortfolioProjects](https://github.com/AlexTheAnalyst/PortfolioProjects) | 1,626 | A recognisable data analyst portfolio with practical SQL, Python, data-cleaning, API and visualisation projects. | Clear project catalogue, accessible project entry points, breadth across analyst tools, and a repository that is easy for recruiters to browse. |
| [DataWithBaraa/sql-data-analytics-project](https://github.com/DataWithBaraa/sql-data-analytics-project) | 316 | A well-structured end-to-end SQL analytics project with ordered scripts, datasets, setup documentation, a roadmap and links from analysis chapters to the corresponding code. | Numbered workflow stages, explicit separation of setup/data/docs/scripts, analysis progression from exploration to advanced analytics, and traceability from question to query to report. |
| [CICIFLY/Data-Analytics-Projects](https://github.com/CICIFLY/Data-Analytics-Projects) | 591 | A broad collection of projects covering wrangling, exploratory analysis, statistical testing, visualisation and written findings. | A mix of project types, supporting notebooks and datasets, and visual outputs that help readers understand the analysis. |

## Supporting references

| Repository | Stars checked 15 Dec 2026 | Relevant pattern |
|---|---:|---|
| [jrieke/best-of-streamlit](https://github.com/jrieke/best-of-streamlit) | Approx. 1.4k | Gallery-first Streamlit app discovery and dedicated screenshot assets. |
| [MarcSkovMadsen/awesome-streamlit](https://github.com/MarcSkovMadsen/awesome-streamlit) | Approx. 2.3k | Clear categorisation and discovery of Streamlit examples. |
| [DataTalksClub/data-engineering-zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) | 47,439 | Reproducible, modular data-engineering learning materials and end-to-end workflow documentation. |
| [DataTalksClub/machine-learning-zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) | Approx. 15.1k | Separation of problem framing, data preparation, model development, evaluation and deployment. |
| [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) | Approx. 15.7k | Experiment reproducibility, deployment and monitoring concepts. |

The star counts above are popularity indicators, not quality scores. The best fit for this repository is not one single project: AlexTheAnalyst is a strong model for the overall analyst portfolio catalogue, while DataWithBaraa is the stronger model for how an individual analytical project is structured and explained.

## What is being adopted

### From AlexTheAnalyst: portfolio-level presentation

- Make the four projects discoverable immediately from the root README.
- Show the different analytical tools and business problems without making the reader inspect folders first.
- Keep each project independently navigable with a direct README, code, methodology and application entry point.
- Present a coherent range of SQL, Python, BI, data engineering and modelling capabilities.

### From DataWithBaraa: project-level analytical storytelling

- Organise the analysis into ordered stages rather than an unstructured list of scripts.
- Explain the dataset, data model, assumptions and setup before asking a reader to execute code.
- Progress from data exploration to descriptive, trend, comparative, segmentation and reporting analysis where the project warrants it.
- Link analytical questions and outputs to the corresponding source files.
- Include a roadmap that explains how raw inputs become a report or decision-support view.
- Make the project reproducible from documented prerequisites and commands.

### From CICIFLY: evidence and breadth

- Retain notebooks and analysis artifacts as supporting evidence.
- Make the outputs of analysis visible, not just the code.
- Clearly distinguish exploratory work, statistical methods and final communication.

## Implementation in this portfolio

| Reference practice | Portfolio adaptation |
|---|---|
| Curated portfolio catalogue | Root README now identifies each business problem, data provenance, project guide, live Streamlit dashboard and companion ML-results app. |
| Individual project guides | Each project has a standalone README, methodology note and case study. |
| Ordered analytical stages | Each project documents ingestion, validation, transformation, analysis/model evaluation and dashboard delivery. |
| Reproducibility | Root setup and project-specific run commands describe the actual Python, PostgreSQL, Docker Compose and Streamlit workflow. |
| Visual evidence | Eight genuine Streamlit screenshots are captured from the local applications after all project pipelines run; failed or empty pages are rejected. |
| Results with context | Historical AutoML scores are tied to their saved snapshot date and notebook source; they are not described as newly reproduced results. |
| Responsible interpretation | Synthetic data, generated assumptions, fairness limits, climate heuristic caveats and fraud-model limitations remain explicit. |
| Quality controls | CI, tests, schema checks and provenance records remain visible, with no claim that CI proves production readiness. |

## Visual evidence policy

- Use genuine screenshots of the four Streamlit dashboards and four companion AutoML leaderboard applications.
- Capture the repository's own apps locally against a freshly provisioned database. Do not depend on Streamlit Community Cloud being awake or connected to a working database.
- Do not use Power BI screenshots as the portfolio's primary visual evidence. PBIP source packages remain preserved as optional supporting assets.
- Do not fabricate a screenshot if an app is empty, unavailable or showing an exception.
- Identify AutoML screenshots as archived leaderboard views, not live training sessions.
- Re-capture images when an app layout changes materially.
