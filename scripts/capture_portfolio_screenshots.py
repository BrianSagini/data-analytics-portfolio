"""Capture genuine screenshots from the locally provisioned Streamlit portfolio apps."""
from __future__ import annotations
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

OUTPUT = Path("docs/screenshots")
VIEWPORT = {"width": 1440, "height": 1100}
APPS = [
    {"key":"climate-dashboard","project":"Climate Risk & Business Impact Analyzer","kind":"Business dashboard","url":"http://127.0.0.1:8501","expected":"Climate Risk & Business Impact Analyzer"},
    {"key":"climate-automl","project":"Climate Risk & Business Impact Analyzer","kind":"H2O AutoML results","url":"http://127.0.0.1:8505","expected":"Climate Risk -- H2O AutoML Results"},
    {"key":"dark-store-dashboard","project":"Dark Store Intelligence","kind":"Business dashboard","url":"http://127.0.0.1:8502","expected":"Dark Store Intelligence Dashboard"},
    {"key":"dark-store-automl","project":"Dark Store Intelligence","kind":"H2O AutoML results","url":"http://127.0.0.1:8506","expected":"Dark Store Intelligence -- H2O AutoML Results"},
    {"key":"hiring-dashboard","project":"AI Hiring Bias Detector","kind":"Fairness audit dashboard","url":"http://127.0.0.1:8503","expected":"AI Hiring Bias Detector"},
    {"key":"hiring-automl","project":"AI Hiring Bias Detector","kind":"H2O AutoML results","url":"http://127.0.0.1:8507","expected":"AI Hiring Bias Detector -- H2O AutoML Results"},
    {"key":"fraud-dashboard","project":"Fraud Pattern Evolution Tracker","kind":"Fraud analytics dashboard","url":"http://127.0.0.1:8504","expected":"Fraud Pattern Evolution Tracker"},
    {"key":"fraud-automl","project":"Fraud Pattern Evolution Tracker","kind":"H2O AutoML results","url":"http://127.0.0.1:8508","expected":"Fraud Pattern Evolution -- H2O AutoML Results"},
]
ERROR_TEXT = ("could not connect to the analytics database","connection refused","internal server error","application error","no data yet","no automl results yet")

def capture_one(browser, spec: dict) -> dict:
    page = browser.new_page(viewport=VIEWPORT, device_scale_factor=1)
    errors: list[str] = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    result = {**spec, "status": "FAIL"}
    try:
        page.goto(spec["url"], wait_until="domcontentloaded", timeout=30000)
        page.wait_for_selector("h1", timeout=90000)
        page.wait_for_timeout(3500)
        body = page.locator("body").inner_text(timeout=15000)
        normalized = body.casefold()
        if spec["expected"].casefold() not in normalized:
            raise RuntimeError(f"Expected app heading not found. Visible page text: {body[:1200]!r}")
        if len(body.strip()) < 250:
            raise RuntimeError(f"Page content too short. Visible page text: {body[:1200]!r}")
        errors_found = [marker for marker in ERROR_TEXT if marker in normalized]
        if errors_found:
            raise RuntimeError(f"Application/data state is not ready ({errors_found}). Visible text: {body[:1200]!r}")
        if page.locator('[data-testid="stException"]').count():
            raise RuntimeError("Streamlit exception is visible.")
        if errors:
            raise RuntimeError("Browser page errors: " + " | ".join(errors[:3]))
        output_path = OUTPUT / f"{spec['key']}.png"
        page.screenshot(path=str(output_path), full_page=True, animations="disabled", timeout=60000)
        result.update({"status":"PASS","screenshot":output_path.as_posix(),"page_title":page.title(),"visible_text_characters":len(body),"browser_page_errors":errors})
    except Exception as exc:
        result["error"] = str(exc)
        result["visible_page_text"] = ""
        try:
            result["visible_page_text"] = page.locator("body").inner_text(timeout=3000)[:1600]
        except Exception:
            pass
        result["browser_page_errors"] = errors
    finally:
        page.close()
    return result

def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for spec in APPS:
                print(f"Capturing {spec['key']} from {spec['url']}", flush=True)
                result = capture_one(browser, spec)
                results.append(result)
                print(json.dumps({k:result.get(k) for k in ("key","status","error","visible_page_text","screenshot")}), flush=True)
        finally:
            browser.close()
    manifest = {"captured_at_utc":datetime.now(timezone.utc).isoformat(),"capture_method":"Playwright Chromium against locally provisioned Docker Compose Streamlit apps after project pipeline execution","viewport":VIEWPORT,"results":results}
    (OUTPUT / "capture_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    failures = [item for item in results if item["status"] != "PASS"]
    print(json.dumps({"passed":len(results)-len(failures),"failed":len(failures)}, indent=2))
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
