# Portfolio application screenshots

This folder contains genuine browser captures from the repository's own Streamlit applications. Streamlit is the portfolio's primary visual evidence; Power BI Desktop screenshots are intentionally not used.

## Screenshot set

Each of the four projects has two screenshots:

- dashboard PNG — the interactive business, operational or fairness dashboard.
- AutoML PNG — the companion H2O AutoML leaderboard application.

The AutoML pages display archived leaderboard snapshots from the original notebooks. They are not live H2O model-training sessions. Their dates and methodology caveats are documented in the project READMEs.

## Capture and verification

The GitHub Actions workflow named Capture portfolio screenshots provisions an isolated PostgreSQL database, generates temporary credentials, runs all four project pipelines, starts the eight Streamlit applications locally through Docker Compose, and captures them with Playwright Chromium at a 1440 × 1100 viewport.

Each capture checks the expected application heading, meaningful page content, absence of database/empty-data errors, absence of Streamlit exceptions and absence of browser page errors before accepting the PNG. The workflow uploads a review artifact and commits the eight PNGs plus a timestamped capture manifest to the working branch only when every capture passes.

This local capture method avoids relying on a sleeping or externally unavailable hosted Streamlit instance. It exercises the actual application code against a freshly populated database rather than substituting mockups.

## Re-capture

From the repository root, with Docker Compose and Python installed:

    python scripts/create_env.py
    docker compose up -d postgres
    bash scripts/sync_db_credentials.sh
    docker compose run --build --rm pipeline
    docker compose up -d --build dashboard-climate dashboard-darkstore dashboard-hiring dashboard-fraud automl-climate automl-darkstore automl-hiring automl-fraud
    python -m pip install playwright
    python -m playwright install chromium
    python scripts/capture_portfolio_screenshots.py
    docker compose down

Do not replace these images with mockups, generated dashboard artwork, or screenshots from unrelated projects. docker compose down preserves the named database volume; do not use -v unless you intentionally want to delete local data.
