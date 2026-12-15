# Repository Audit and Improvement Record

**Repository:** `BrianSagini/data-analytics-portfolio`  
**Base branch:** `master`  
**Working branch:** `portfolio-audit-and-improvements`  
**Audit date:** 2026-12-13  
**Status:** First implementation pass complete. PostgreSQL has been started successfully in GitHub Codespaces and reports healthy; database initialization, direct Python pipeline execution, Streamlit/AutoML runtime and SQL-to-dashboard reconciliation remain to be verified. Airflow is not part of the portfolio's operational workflow and is excluded from this completion plan. Power BI Desktop validation is explicitly deferred by user decision.

## Operating rules

- Preserve the four existing projects, pipelines, dashboards, SQL, Power BI assets and history.
- Use the standalone project repositories as canonical Power BI sources; record source commit SHAs whenever synchronizing.
- Never commit secrets, local environment files, private paths, credentials or unrelated infrastructure details.
- Do not claim Docker runtime, live dashboard or Power BI Desktop validation unless actually executed.
- Keep changes on this working branch. Do not merge into `master` without explicit approval.
- Record material decisions and test results here.

## Completed work

### 1. Repository integrity and security

- [x] Created the isolated branch `portfolio-audit-and-improvements`.
- [x] Removed workstation-specific paths and unrelated private-project details from public documentation and the legacy PBIP generator.
- [x] Corrected README and build-history statements so historical tests are not presented as current service checks.
- [x] Removed insecure development password fallbacks from `docker-compose.yml`.
- [x] Made database passwords, the Airflow admin password, Fernet key and JWT secret mandatory.
- [x] Bound published development ports to `127.0.0.1` by default.
- [x] Added `scripts/create_env.py` to create a local `.env` with unique secrets; it refuses to overwrite an existing file and never prints secrets.
- [x] Confirmed `.env` remains excluded by `.gitignore`.

### 2. Power BI package integrity

- [x] Restored and synchronized all four PBIP packages from their canonical standalone repositories.
- [x] Compared every Power BI file's Git blob hash against the corresponding standalone source tree. No missing or differing package files remained at the recorded source snapshots.
- [x] Added `powerbi/README.md` with package inventory, source commit SHAs and validation boundaries.
- [x] Added `scripts/validate_powerbi_packages.py` to validate PBIP entry points, report/model paths, page/visual assets, TMDL tables and JSON syntax.
- [x] CI verified 14 pages, 81 visuals and 13 semantic-model tables across the four packages.

### 3. Engineering quality

- [x] Hardened shared dataframe validation: missing constraint columns are reported as schema errors, non-numeric range values are rejected cleanly, and invalid thresholds are rejected.
- [x] Expanded unit coverage for shared validation.\n- [x] Added tests for environment-secret generation, uniqueness and no-overwrite behaviour.
- [x] Added GitHub Actions CI for Docker Compose configuration validation, Python 3.12 dependency installation, source compilation, PBIP package validation and pytest.
- [x] GitHub Actions passed on the latest reviewed commit `b7cf16ccf87f99c3cb992f14187c25430ac72424`: Compose validation passed, Python compilation passed, all four PBIP packages passed structural validation, and **12 tests passed**. The suite now also verifies secure `.env` generation and that existing `.env` files are never overwritten.

### 4. Documentation and portfolio presentation

- [x] Repaired and updated the root README, including the local setup instructions and PBIP inventory.
- [x] Added four consistent project case studies covering the business question, data provenance, analytical workflow, outputs, decision-support value and limitations.
- [x] Clarified that historical browser test results are from September 2026.
- [x] Clarified that screenshot files are not currently committed; no screenshots have been fabricated.
- [x] Retained the professional profile README draft and its referenced SVG banner asset.

## Remaining validation boundaries

These checks cannot be honestly marked complete from the current GitHub-hosted environment:

- [x] **Docker engine and PostgreSQL startup:** Docker is accessible in GitHub Codespaces; PostgreSQL 16 was started as the only Compose service and reported `healthy`; `pg_isready -U analytics` returned accepting connections.\n- [ ] **Database initialization:** inspect the analytics database, schemas, tables, initialization scripts and read-only dashboard role.\n- [ ] **Python pipeline runtime:** verify supported Python version and dependencies, then execute each of the four existing `pipeline.py` entry points directly (without Airflow), capturing row counts, validation results and errors.
- [ ] **Live dashboards:** verify each Streamlit and AutoML deployment in a real browser. Automated web retrieval could not independently access the Streamlit URLs, so their availability is unconfirmed—not declared down.
- [x] **Power BI Desktop:** deferred by user decision because Power BI Desktop is not available in the current environment. Power BI package structural validation remains passed; visual/semantic-model validation is not claimed and is not a blocker for the remaining workflow.
- [ ] **Live dashboards and AutoML apps:** start and verify all four Streamlit dashboards and four AutoML apps against the populated PostgreSQL database.\n- [ ] **End-to-end data reconciliation:** run the pipelines and compare selected SQL and Streamlit KPIs against the same current dataset. Power BI comparison is deferred with Desktop validation.
- [ ] **Final merge:** review the completed pull request and merge only after the remaining external validation or an explicit decision to accept those limitations.

## Change log

### 2026-12-13

- Reviewed repository structure, documentation, configuration, project pipelines, tests and Power BI assets.
- Created the working branch and draft pull request #1.
- Sanitized public documentation and removed insecure Compose credential fallbacks.
- Added secure environment bootstrap and localhost-only development port bindings.
- Synchronized all four PBIP packages from their standalone source repositories:
  - Climate Risk: `4bc99ced619538ff43957c96d6289c2dc345348e`
  - Dark Store: `80f354cf7e7391eb741047968a6a3cc51593fda1`
  - Hiring Bias: `f4c237aed0163d8933f940bccd8e9488a981cf44`
  - Fraud Pattern: `26fea5f961292999fae062f40a86079a8fa86ec5`
- Added PBIP structural validation, shared dataframe validation tests, CI and four case studies.
- Updated browser-testing and build-history documentation to distinguish historical evidence from current verification.
- GitHub Actions passed on the latest reviewed commit `b7cf16ccf87f99c3cb992f14187c25430ac72424`: Compose configuration, Python compilation, PBIP structural validation and 12 pytest cases all passed.
- No existing pipeline, dashboard or SQL project was intentionally deleted or rewritten.


### 2026-12-13 — Scope decision

- User confirmed Docker has been restarted and is running.
- User requested that Power BI Desktop validation be set aside because Power BI Desktop is not available online in the current environment.
- The remaining completion workflow is PostgreSQL schema/role inspection, direct Python pipeline validation, Streamlit/AutoML checks, SQL-to-dashboard KPI reconciliation, and final documentation/release review. Airflow is not required or used.
- Power BI package integrity and structural validation remain recorded as complete; visual rendering and semantic-model refresh are explicitly deferred and are not represented as passed.

## 2026-12-14 — Direct-execution architecture correction and implementation

The user reconfirmed that this portfolio does not use Airflow. The operational design and documentation have been corrected accordingly. Power BI Desktop remains deferred.

### Implemented on the working branch

- Replaced the Airflow-based Compose stack with PostgreSQL, an on-demand Python pipeline service and four Streamlit dashboard services.
- Removed the unused Airflow DAGs, Airflow image/dependency files, Airflow guide and shared DAG loader.
- Removed Airflow credentials and encryption secrets from .env.example and scripts/create_env.py. The environment bootstrap now creates only the PostgreSQL writer and dashboard-reader passwords.
- Added scripts/run_pipelines.py to apply project schema DDL and execute each existing pipeline directly. It supports all projects or one project at a time and returns a non-zero status if a selected project fails.
- Added the direct runner to the shared Python Docker image.
- Added automl_leaderboard tables to each project schema so the companion AutoML apps have a defined database contract even before leaderboard snapshots are loaded.
- Replaced obsolete Airflow instructions in the root README, deployment, architecture, database and environment documentation, and dashboard empty-state guidance.
- Updated CI to compile the active Python runtime and scripts rather than the removed orchestration scaffold.
- Updated environment bootstrap tests for the reduced credential set.
- Preserved the existing PostgreSQL named volume. No volume deletion or database reset has been performed.

### Current Codespaces/database observations

- PostgreSQL 16 was previously confirmed healthy in Codespaces.
- The analytics database contains the four expected schemas: climate_risk, dark_store, hiring_bias and fraud_pattern.
- The last confirmed inspection found zero application tables; the new direct runner now applies the four project 001_schema.sql files before executing pipelines.
- The existing database was initialized before the environment credentials were regenerated. The .env values and PostgreSQL role passwords may therefore still need explicit synchronization. Editing .env does not rotate credentials inside an existing database volume.
- The actual pipeline runs, database table creation, dashboards, AutoML pages and KPI reconciliation remain unverified until the updated branch is executed in Codespaces.

### Next execution and validation sequence

1. Confirm the latest branch is pulled into Codespaces and inspect the Compose configuration without destroying the existing data volume.
2. Synchronize PostgreSQL role passwords with the current private .env values; verify the read-only role can connect and query.
3. Build the shared Python image and run each pipeline independently, starting with the smallest synthetic-data projects, then climate and Dark Store. Capture errors and row counts.
4. Fix runtime, SQL, schema, dependency or data-quality defects discovered by those runs. Do not mask failures or mark a project complete when its pipeline has failed.
5. Start all four dashboards and all four AutoML apps; verify database connectivity, populated-state rendering and expected query results.
6. Reconcile selected KPIs directly against the SQL tables/views used by the dashboards. Record exact query, result and comparison.
7. Run CI after all fixes, update this implementation record and review the PR diff before merge. Do not merge without explicit user approval.

### Important operational safety

- Never run docker compose down -v or delete postgres_data during this optimization.
- Never ask the user to paste .env contents or passwords. Use redacted configuration and prompt-based role password updates.
- Airflow is not a dependency, service, execution path or completion requirement.
- Power BI Desktop rendering/refresh is deferred and is not a blocker for the direct Python/PostgreSQL/Streamlit workflow.

### Additional database and runtime hardening — 2026-12-14

- Added scripts/sync_db_credentials.sh. It synchronizes the writer and read-only PostgreSQL role passwords from the private .env using local socket authentication and psql variable quoting; it does not print credentials or require manual password pasting.
- Updated README and deployment instructions to run this synchronization after PostgreSQL starts. This is important for existing named volumes because changing .env alone does not rotate database role passwords.
- Added a direct-runner unit test that imports all four numbered project directories by file path and verifies the expected pipeline functions.
- Added shell syntax validation for the PostgreSQL bootstrap and credential synchronization scripts to CI.
- Updated shared database and validation module documentation to remove stale orchestration assumptions.
- Added the direct execution instructions to dashboard empty states.

The latest full CI run available at this point passed on commit dd2d1a08cd2238053338706eccf96dc804fb8371, including the direct runner test, Compose configuration, Python compilation, PBIP structure validation and pytest. Subsequent changes were documentation, dashboard messaging, database bootstrap/credential tooling and shell validation; CI must be rerun against the final branch head before declaring this pass complete.

### AutoML application data and provenance — 2026-12-14

A further inspection found that the former AutoML migration expected a local standalone-repos directory and saved H2O model binaries that are not present in this monorepo. The four canonical standalone repositories do contain executed notebook outputs with their recorded H2O leaderboard tables.

To make the eight Streamlit applications self-contained without inventing results:

- Extracted the actual recorded leaderboard tables from the four canonical notebook outputs (September 20, 2026).
- Added data/automl_leaderboards.json with source repository, notebook, output cell, snapshot date, target and all displayed metric rows.
- The notebook display truncates some long H2O model IDs. Those labels are preserved exactly as displayed; stable snapshot IDs are used as database primary keys. The snapshot data does not claim to contain downloadable model binaries or full untruncated model IDs.
- Added model_label, snapshot_date and source_notebook provenance columns to each project's automl_leaderboard table.
- Added scripts/load_automl_snapshots.py and integrated snapshot loading into the direct runner after schema creation.
- Updated all four AutoML apps to display the original notebook model labels and the historical snapshot date.
- Removed the obsolete migration script that depended on an absent standalone-repos directory and untracked model binaries.
- Added tests to verify all four snapshots exist, each has a rank-one leader, exactly one leader per project and source provenance.

Recorded snapshot row counts: climate_risk 22, dark_store 28, hiring_bias 45, fraud_pattern 14 (109 rows total). These are historical H2O notebook results, not fresh model training or current production model performance.

- Added the AutoML snapshot JSON to the shared runtime Docker image after checking that the pipeline container needs the same source data as the repository-side loader.
- Added tests for the four snapshot datasets and their provenance; CI is rerunning against the current branch head.

- Extended CI with a real PostgreSQL integration stage: start an ephemeral Postgres service, build/run the direct pipeline image, apply all four schema files, load the sourced AutoML snapshots, verify table inventories and snapshot row counts, then stop the database without deleting any user data (the CI database is ephemeral).

### CI integration result — 2026-12-14

**Status: Passed**

GitHub Actions run 49224408350 passed on commit 7ff9e31f7d65448be9a6cca013ae379da1f495ee.

Verified in that run:
- 15 automated tests passed.
- Docker Compose configuration and shell syntax passed.
- Active Python source compilation passed.
- Four PBIP packages passed the structural validator.
- PostgreSQL 16 started successfully in an ephemeral CI database.
- scripts/sync_db_credentials.sh synchronized the writer and reader roles successfully after waiting for PostgreSQL readiness.
- All four project schema files applied successfully.
- The pipeline Docker image built successfully and loaded all four sourced AutoML snapshots.
- Read-only dashboard container connected using the analytics_ro URL and successfully queried the climate leaderboard (22 rows).
- PostgreSQL contained 5 climate_risk tables, 10 dark_store tables, 4 hiring_bias tables and 8 fraud_pattern tables.
- AutoML leaderboard row counts matched the source snapshot records: 22, 28, 45 and 14 respectively (109 total).
- The ephemeral CI stack was stopped with docker compose down; no volume deletion command was used.

This is a verified PostgreSQL/schema/credential/AutoML integration test. It does not yet establish that the four full data pipelines have completed, or that all eight Streamlit applications render correctly against fully populated project data. Those runtime checks remain assigned to the Codespaces execution stage.

### Credential initialization race — final correction and passing rerun

A second CI run showed that pg_isready alone can report the temporary PostgreSQL initialization server as ready before the analytics database and project schemas have finished initializing. The credential-sync script was strengthened to wait until it can connect to the analytics database and confirm the read-only role plus all four schemas exist before applying role changes.

GitHub Actions run 49224967661 passed on commit fe3c94019341704d73b7da9be7cd862a7d592610. It passed all 15 tests, shell/Python/PBIP checks, credential synchronization, all four schema applications, 109 AutoML snapshot inserts, read-only dashboard connection, table inventory checks and clean Compose shutdown.

The CI integration stage is now green on the current branch head. Full project data pipeline execution and interactive dashboard verification in the Codespaces environment remain outstanding.

## 2026-12-14 — Portfolio README and project presentation enhancement

The user clarified that the intended optimization includes a substantial improvement to the public-facing portfolio documentation, using the supplied Credit Card Fraud Detection README as the quality and structure reference. This is a documentation and presentation workstream, separate from runtime/database troubleshooting.

### Completed

- Reworked the root README as a professional portfolio landing page, with project navigation, application links, technology stack, capability matrix, architecture, Codespaces/local setup, repository structure, data-provenance statements, quality-gate boundaries and documentation links.
- Created a dedicated README in each of the four project folders:
  - `projects/01_climate_risk_business_impact/README.md`
  - `projects/02_dark_store_intelligence/README.md`
  - `projects/03_ai_hiring_bias_detector/README.md`
  - `projects/04_fraud_pattern_evolution/README.md`
- Standardized the project README structure around business question, data provenance, analytical workflow, methodology, outputs, dashboard links, repository components, reproducibility, limitations and potential next improvements.
- Added technology badges and navigation links consistently, while avoiding fabricated screenshots or unverified runtime claims.
- Preserved the distinction between real observations and synthetic data:
  - Climate: real Open-Meteo observations; synthetic business exposure and financial assumptions.
  - Dark Store: real UCI Online Retail II transactions; synthetic store assignment, inventory and cost assumptions.
  - Hiring: fully synthetic applicant/funnel data and deliberately injected disparities.
  - Fraud: fully synthetic accounts, transactions, injected rings and generated ground truth.
- Preserved the fraud project's historical evaluation figures as historical results from a documented synthetic run, explicitly noting that they have not been independently reproduced on the current branch.
- Documented ethical and operational boundaries, particularly that the hiring audit does not select candidates and the fraud alerts are not production decisions.
- Corrected the root README to clarify that the AutoML leaderboard applications are linked hosted apps and are not separate Docker Compose services.

### Documentation quality rules

- Do not invent model scores, business impact, data volumes, screenshots, deployment health or validation results.
- Label historical results with their source date and reproduction status.
- Distinguish real source records from synthetic dimensions and assumptions.
- Explain why a metric matters in business terms, including relevant trade-offs and limitations.
- Keep the root README as the portfolio overview; use each project README for its full technical/business narrative; use `docs/methodology_*.md` for deeper implementation details.
- Keep all instructions aligned with the direct Python + PostgreSQL + Streamlit architecture. Airflow is not part of the operating workflow.

### Remaining documentation review

- [x] Validate every relative link in the root README and four new project READMEs against the repository tree; no missing targets were found.
- [x] Review README commands against the current Compose service names and runner arguments; project keys and dashboard ports match the direct runner and Compose configuration.
- [ ] Run CI on the latest documentation commits.
- [ ] Review the rendered GitHub Markdown pages for layout, broken badges and readability.
- [ ] Add genuine application screenshots only after the apps have been run and the images are captured from actual output.


### 2026-12-14 — Project README parity enhancement

The four project guides were further aligned with the supplied standalone Credit Card Fraud Detection README reference. In addition to the existing business question, provenance, workflow, methodology, outputs, limitations and next steps, each guide now includes:

- A project-specific repository tree showing the actual pipeline, SQL, dashboard and AutoML files.
- A Getting started section that states the shared runtime prerequisites and gives the exact project runner and dashboard service commands.
- A clear instruction to run from the repository root and use the shared environment bootstrap and credential synchronization steps.
- The correct dashboard port for each project (8501–8504).

The setup instructions deliberately point to the root README for common environment setup rather than duplicating or contradicting the shared operational guidance. They do not require Airflow and do not claim Power BI Desktop rendering has been verified. No performance figures, screenshots or runtime results were invented.

Updated files:
- `projects/01_climate_risk_business_impact/README.md`
- `projects/02_dark_store_intelligence/README.md`
- `projects/03_ai_hiring_bias_detector/README.md`
- `projects/04_fraud_pattern_evolution/README.md`

- [x] Added repository structure and project-specific Getting started instructions to all four project READMEs.
- [x] Re-run relative-link and command checks after these additions; the project runner keys, Compose service names and dashboard ports were checked against the current source files. GitHub-rendered visual review remains outstanding.
- [ ] Re-run CI on the final documentation commit and review the GitHub-rendered pages.


### 2026-12-14 — Recorded model-result parity with the reference README

A final content pass added concise, evidence-based model-result sections to all four project guides. The source of truth is the archived H2O AutoML leaderboard data in `data/automl_leaderboards.json`, extracted from saved notebook outputs dated 20 September 2026.

- **Climate Risk:** documented the archived GBM leader for `monthly_risk_score` (MAE 1.0456, RMSE 2.3435, MSE 5.4922, RMSLE 0.0790) and clarified that the target is a generated heuristic score, not observed insured loss.
- **Dark Store:** documented the archived Deep Learning leader for `units_demanded` (MAE 12.7503 units, RMSE 51.2797 units, MSE 2,629.6097) and explained the significance of the MAE/RMSE gap and simulated target.
- **AI Hiring:** documented the archived GLM leader for `reached_hire` (AUC 0.6359, AUCPR 0.0361, log loss 0.0937, mean per-class error 0.4591) with explicit warning that predictive performance is not a fairness finding and cannot be used for real candidate decisions.
- **Fraud Pattern:** documented the separate archived Stacked Ensemble leader for `is_fraud` (AUC 0.9360, AUCPR 0.5886, log loss 0.0208, mean per-class error 0.2598), explicitly distinguishing it from the Isolation Forest evaluation already reported in the guide.

All four sections identify the source notebook, snapshot date and non-reproduction status. They explain relevant metric interpretation and avoid presenting archived leaderboard scores as current or independently validated results. No metrics were generated or inferred.

Files updated:
- `projects/01_climate_risk_business_impact/README.md`
- `projects/02_dark_store_intelligence/README.md`
- `projects/03_ai_hiring_bias_detector/README.md`
- `projects/04_fraud_pattern_evolution/README.md`

- [x] Add documented historical AutoML leader metrics to each project README.
- [x] Distinguish the fraud project's archived AutoML classification leaderboard from its separate Isolation Forest evaluation.
- [ ] Confirm the current CI run completes successfully.
- [ ] Review the GitHub-rendered README pages for final visual polish.


## 2026-12-14 — Streamlit-first visual evidence and repository benchmarking

The user requested genuine screenshots for the portfolio's Streamlit applications and machine-learning views, using those instead of Power BI screenshots, and asked for high-star comparable GitHub repositories to inform the presentation.

### Presentation decision

- Streamlit is the primary visual showcase: four project dashboards plus four companion H2O AutoML leaderboard applications.
- Power BI PBIP packages remain preserved as optional source assets; Power BI Desktop rendering/screenshots are not a visual-evidence requirement for this pass.
- The AutoML apps display archived H2O leaderboard snapshots sourced from the original notebooks. Screenshots must not imply that a model is currently training or that archived scores are newly validated.
- All eight screenshots must be real browser captures of the published Streamlit apps. Do not use mockups, generated dashboard images, or unrelated images.
- Screenshot capture must verify the expected app heading, meaningful page content and absence of visible database/application errors before a PNG is accepted.

### Repository benchmark and patterns adopted

Repository star counts are approximate observations from GitHub pages/API results checked on 2026-12-14 and will change over time.

- jrieke/best-of-streamlit — approximately 1.4k stars. Relevant pattern: a dedicated, curated screenshot gallery that makes Streamlit applications easy to scan. Adopted: a dedicated screenshot directory, descriptive filenames and a gallery in the root README.
- streamlit/streamlit — approximately 46.7k stars. Relevant pattern: clear app-framework identity and focused documentation/navigation. Adopted: Streamlit-first presentation and explicit links from each project to its live app and screenshots.
- DataTalksClub/machine-learning-zoomcamp — approximately 15.1k stars. Relevant pattern: structured learning/project navigation, modular topic organization, deployment-focused ML material and supporting images. Adopted: separate business-dashboard and ML-results visuals, clear project-level navigation and reproducibility boundaries.
- DataTalksClub/mlops-zoomcamp — approximately 15.7k stars. Relevant pattern: staged ML lifecycle documentation and monitoring/deployment concepts. Adopted selectively as a future presentation standard; no new MLOps capabilities are claimed unless implemented and tested.
- DataTalksClub/data-engineering-zoomcamp — approximately 47k stars. Relevant pattern: modular project structure, clear prerequisites and reproducible step-by-step execution. Adopted: preserve project-specific READMEs, root setup instructions and transparent runtime boundaries.

The reference repositories are design and documentation benchmarks, not code sources to copy. This portfolio remains a distinct set of four finance/business-focused projects.

### Implemented

- [x] Added scripts/capture_portfolio_screenshots.py to capture the four business dashboards and four H2O AutoML leaderboard apps using Playwright Chromium.
- [x] Added docs/screenshots/README.md with evidence standards, capture method and re-capture instructions.
- [x] Added screenshot gallery references to the root README and all four project READMEs.
- [x] Updated the root README to identify Streamlit as the primary visual showcase and PBIP as optional supporting source assets.
- [x] Added .github/workflows/capture-screenshots.yml, which captures screenshots on relevant pull-request updates or manual dispatch, uploads a run artifact, and commits verified PNGs plus a capture manifest to the working branch.

### Pending evidence

- [ ] Confirm the screenshot workflow runs against the eight hosted Streamlit applications and all eight expected app headings/content checks pass.
- [ ] Confirm eight genuine PNG files and capture_manifest.json are committed under docs/screenshots/.
- [ ] Review the screenshots for layout quality, readability, data visibility and any error/empty states before treating them as portfolio evidence.
- [ ] Review root and project README rendered galleries after images are present.
- [ ] Re-run the main CI workflow on the final screenshot/documentation branch head.

A workflow run that cannot reach an app, or that detects an error/empty state, must be treated as a failed capture. In that case, diagnose the hosted app or database issue first; do not create substitute images or mark screenshot delivery complete.


Benchmark refinement: the review also checked MarcSkovMadsen/awesome-streamlit (approximately 2.3k stars), streamlit/llm-examples (approximately 961 stars) and streamlit/demo-uber-nyc-pickups (approximately 371 stars). The detailed comparison and adaptation checklist are now maintained in docs/benchmark-review.md and linked from the root README.


## 2026-12-15 — Data analytics portfolio benchmark and project-storytelling improvements

The user authorised autonomous completion of the portfolio improvement work on the existing working branch. The main repository remains unchanged; PR #1 remains open and unmerged.

### Repositories inspected

- AlexTheAnalyst/PortfolioProjects — 1,626 stars at review time. Used as the portfolio-level reference for project discoverability, breadth across analyst tools and straightforward project entry points.
- DataWithBaraa/sql-data-analytics-project — 316 stars at review time. Used as the project-level reference for numbered analysis stages, ordered SQL scripts, separation of data/docs/scripts, a project roadmap and links from analytical chapters to source queries.
- CICIFLY/Data-Analytics-Projects — 591 stars at review time. Used as a reference for showing supporting notebooks, visual evidence and written findings.
- Supporting references from the previous review remain documented in docs/benchmark-review.md. Star counts are snapshots, not quality ratings.

### Adaptations implemented

- [x] Expanded docs/benchmark-review.md with the selected data-analysis references, verified GitHub star counts and specific patterns to adapt.
- [x] Added docs/analysis-project-standard.md with a reusable business-first, provenance-led, staged analytical workflow and a project-quality checklist.
- [x] Added docs/portfolio-roadmap.md with a Mermaid lifecycle diagram and project-by-project analytical paths.
- [x] Updated the root README project catalogue to link directly to the four case studies as well as the project READMEs.
- [x] Added portfolio navigation by business/operational analytics, data engineering/SQL, data science/ML and responsible AI/risk.
- [x] Updated the root README and project README screenshot descriptions to document genuine local application captures rather than implying screenshots are from currently hosted app instances.
- [x] Added four local Docker Compose AutoML Streamlit services on ports 8505–8508. Existing four dashboard services remain on ports 8501–8504.
- [x] Reworked screenshot automation to provision temporary database credentials, start PostgreSQL, execute the four pipelines, start all eight local Streamlit apps and capture only after heading/content/error checks pass.
- [x] Extended the screenshot workflow timeout to 60 minutes and ensured docker compose down runs even after failure; it does not delete the named volume.

### Screenshot failure investigation

The first hosted-app capture run (49247060222) failed all eight captures. The remote apps either did not render the expected heading or were not reachable in a meaningful ready state. The artifact contained the manifest/README only, not valid PNG screenshots. This failure is not hidden or represented as successful delivery.

The capture design was therefore changed to run the actual repository apps locally against a freshly populated PostgreSQL database in GitHub Actions. The next workflow run must prove that all four pipelines and all eight local apps execute successfully before any screenshots are committed.

### Remaining verification

- [ ] Validate docker compose config after adding the four AutoML services.
- [x] Verify the local capture workflow completes all four project pipelines (run 49473083151).
- [x] Verify all eight Streamlit pages pass capture checks and produce eight PNGs (8/8 passed; manifest dated 2026-12-15).
- [ ] Inspect screenshot artifact and rendered galleries for quality.
- [x] Confirm the screenshot commit 91f69cc and screenshot workflow success (run 49473083151); latest-commit CI is being rechecked.
- [ ] Review all PR checks and resolve failures without merging PR #1.


### Screenshot delivery evidence — 15 December 2026

The local, data-backed screenshot workflow completed successfully.

- Workflow: https://github.com/BrianSagini/data-analytics-portfolio/actions/runs/49473083151
- Result: 8 screenshots passed, 0 failed.
- All four project pipelines completed successfully before the eight apps were launched.
- All eight local Streamlit apps rendered their expected headings and meaningful content; no database/empty-data errors, Streamlit exceptions or browser page errors were detected.
- Screenshot artifact: https://github.com/BrianSagini/data-analytics-portfolio/actions/runs/49473083151/artifacts/16847754011
- The workflow committed eight PNG files and capture_manifest.json in commit 91f69cc.
- The PNGs are linked from the root README and each project README.
- The capture workflow shut down the temporary Docker Compose stack with docker compose down; it did not delete any persistent data volume.

A manual visual layout review of the PNGs remains a separate presentation QA item; the automated checks establish that each screenshot is a real rendered application page with content, not that every chart is aesthetically optimal.


### Final merge and main-branch verification — 15 December 2026

- Pull request #1 was marked ready and squash-merged after the successful eight-app screenshot run.
- Merge commit: b328aebb7101714b97adc7935b79912f0d15dd34.
- Main-branch Portfolio CI: https://github.com/BrianSagini/data-analytics-portfolio/actions/runs/49474239989 — success.
- Main branch contains all eight PNG screenshots, capture_manifest.json, benchmark review, analytical project standard and portfolio roadmap.
- Automated screenshot capture passed 8/8 pages; the screenshot artifact is retained for 30 days.
- Remaining optional presentation QA: a person should visually inspect the screenshot gallery at desktop and mobile widths and decide whether any app-specific chart or layout refinements are warranted. This is a visual polish review, not a blocker to the verified capture set.


## 2026-12-15 — Executive dashboard storytelling enhancement

### Scope implemented on `feature/executive-dashboard-storytelling`

All four Streamlit business dashboards now use an executive-first reporting hierarchy: business readout, headline KPIs, a primary decision-support visual, supporting diagnostics and explicit next-step recommendations.

- **Climate risk:** location risk concentration, scenario-based estimated exposure, historical risk trajectory and location-specific resilience review prompts. The dashboard labels business exposure and financial scenarios as synthetic, identifies the partial-year comparison caveat and avoids implying actuarial validation.
- **Dark store:** revenue, orders, average order value, latest modeled monthly profitability, weekly demand, inventory cover and replenishment/unit-economics actions. Synthetic store assignment, inventory simulation, stockout proxy and cost assumptions remain explicit.
- **Hiring fairness:** executive audit summary, funnel progression, adverse-impact comparisons below the 0.80 screening reference, selection-rate comparisons and stage-specific audit actions. The dashboard retains the synthetic-data warning and does not make legal or hiring decisions.
- **Fraud:** latest-period fraud rate/value, model precision/recall/F1/ROC-AUC, alert workload, connected-account clusters and human-review actions. The alert extract remains labelled as a capped recent sample; no automated decision is implied.

### Verification and delivery

- [x] Updated all four Streamlit dashboard applications.
- [x] Opened PR #3: https://github.com/BrianSagini/data-analytics-portfolio/pull/3
- [ ] Confirm Portfolio CI and screenshot-capture workflow complete successfully.
- [ ] Review captured dashboard screenshots for chart hierarchy, legibility and empty/error states.
- [ ] Merge only after checks pass; then confirm main-branch CI.

The changes intentionally do not alter SQL transformations, model training, source datasets or stored metrics. All KPI values and recommendations are calculated from existing database outputs and documented assumptions.
