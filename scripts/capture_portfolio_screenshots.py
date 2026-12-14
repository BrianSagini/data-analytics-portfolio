"""Capture genuine screenshots from the eight published Streamlit portfolio apps."""
from __future__ import annotations
import json, sys
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright
OUTPUT=Path("docs/screenshots")
VIEWPORT={"width":1440,"height":1100}
APPS=[
{"key":"climate-dashboard","project":"Climate Risk & Business Impact Analyzer","kind":"Streamlit business dashboard","url":"https://climate-risk-business-impact.streamlit.app/","expected":"Climate Risk & Business Impact Analyzer"},
{"key":"climate-automl","project":"Climate Risk & Business Impact Analyzer","kind":"H2O AutoML leaderboard","url":"https://climate-risk-automl.streamlit.app/","expected":"Climate Risk -- H2O AutoML Results"},
{"key":"dark-store-dashboard","project":"Dark Store Intelligence","kind":"Streamlit business dashboard","url":"https://dark-store-intelligence.streamlit.app/","expected":"Dark Store Intelligence Dashboard"},
{"key":"dark-store-automl","project":"Dark Store Intelligence","kind":"H2O AutoML leaderboard","url":"https://dark-store-automl.streamlit.app/","expected":"Dark Store Intelligence -- H2O AutoML Results"},
{"key":"hiring-dashboard","project":"AI Hiring Bias Detector","kind":"Streamlit fairness dashboard","url":"https://ai-hiring-bias-detector.streamlit.app/","expected":"AI Hiring Bias Detector"},
{"key":"hiring-automl","project":"AI Hiring Bias Detector","kind":"H2O AutoML leaderboard","url":"https://hiring-bias-automl.streamlit.app/","expected":"AI Hiring Bias Detector -- H2O AutoML Results"},
{"key":"fraud-dashboard","project":"Fraud Pattern Evolution Tracker","kind":"Streamlit fraud analytics dashboard","url":"https://fraud-pattern-evolution.streamlit.app/","expected":"Fraud Pattern Evolution Tracker"},
{"key":"fraud-automl","project":"Fraud Pattern Evolution Tracker","kind":"H2O AutoML leaderboard","url":"https://fraud-pattern-automl.streamlit.app/","expected":"Fraud Pattern Evolution -- H2O AutoML Results"}]
ERROR_TEXT=("could not connect to the analytics database","connection refused","internal server error","application error")
def capture_one(browser,spec):
 page=browser.new_page(viewport=VIEWPORT,device_scale_factor=1); errors=[]
 page.on("pageerror",lambda exc:errors.append(str(exc))); result={**spec,"status":"FAIL"}
 try:
  page.goto(spec["url"],wait_until="domcontentloaded",timeout=90000)
  page.wait_for_selector("h1",timeout=120000); page.wait_for_timeout(9000)
  body=page.locator("body").inner_text(timeout=15000); normalized=body.casefold()
  if spec["expected"].casefold() not in normalized: raise RuntimeError(f"Expected heading {spec['expected']!r} not visible")
  if len(body.strip())<250: raise RuntimeError("Page content too short; likely a loading shell")
  if any(marker in normalized for marker in ERROR_TEXT): raise RuntimeError("Application/database error visible")
  if page.locator('[data-testid="stException"]').count(): raise RuntimeError("Streamlit exception visible")
  if errors: raise RuntimeError("Browser page errors: "+" | ".join(errors[:3]))
  path=OUTPUT/f"{spec['key']}.png"
  page.screenshot(path=str(path),full_page=True,animations="disabled",timeout=60000)
  result.update({"status":"PASS","screenshot":path.as_posix(),"page_title":page.title(),"visible_text_characters":len(body),"browser_page_errors":errors})
 except Exception as exc: result["error"]=str(exc); result["browser_page_errors"]=errors
 finally: page.close()
 return result
def main():
 OUTPUT.mkdir(parents=True,exist_ok=True); results=[]
 with sync_playwright() as p:
  browser=p.chromium.launch()
  try:
   for spec in APPS:
    print(f"Capturing {spec['key']} from {spec['url']}",flush=True)
    result=capture_one(browser,spec); results.append(result)
    print(json.dumps({k:result.get(k) for k in ("key","status","error","screenshot")}),flush=True)
  finally: browser.close()
 manifest={"captured_at_utc":datetime.now(timezone.utc).isoformat(),"capture_method":"Playwright Chromium against published Streamlit Community Cloud apps","viewport":VIEWPORT,"results":results}
 (OUTPUT/"capture_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
 failures=[x for x in results if x["status"]!="PASS"]
 print(json.dumps({"passed":len(results)-len(failures),"failed":len(failures)},indent=2))
 return 1 if failures else 0
if __name__=="__main__": sys.exit(main())
