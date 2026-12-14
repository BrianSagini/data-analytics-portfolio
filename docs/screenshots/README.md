# Portfolio application screenshots

This folder contains genuine screenshots captured from the published Streamlit Community Cloud applications. Streamlit screenshots are the portfolio's visual evidence; Power BI Desktop screenshots are intentionally not used.

## Screenshot set

Each project has two screenshots: a dashboard PNG showing the interactive business or analytical application, and an AutoML PNG showing the companion H2O AutoML leaderboard application.

The AutoML pages display archived leaderboard snapshots from the original notebooks. They are not live H2O model-training sessions. Their dates and methodology caveats are documented in the project READMEs.

## Capture and verification

The screenshots are produced by scripts/capture_portfolio_screenshots.py through the GitHub Actions workflow named Capture portfolio screenshots. The capture job uses Chromium at a 1440 × 1100 viewport and checks that the expected project heading and meaningful page content are visible, and that the page does not show a database/application error, before saving an image.

The workflow uploads a run artifact for inspection and commits successful captures plus a capture manifest to this folder on the working branch. If an app is unavailable or fails its content checks, the workflow fails and does not commit a misleading screenshot set.

Screenshots are time-stamped in the manifest. They document the app state at capture time and do not guarantee ongoing hosted-app availability.

## Re-capture

From the repository root, with Python and Playwright Chromium installed:

    python -m pip install playwright
    python -m playwright install chromium
    python scripts/capture_portfolio_screenshots.py

Do not replace these images with mockups, generated dashboard artwork, or screenshots from unrelated projects.
