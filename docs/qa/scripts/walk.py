"""Walk the PitPulse golden path in Chrome and save screenshots + timings."""
import json, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
BASE = "http://localhost:5173"
times = {}
errors = []

def shot(page, name):
    page.wait_for_timeout(700)
    page.screenshot(path=str(OUT / f"{name}.png"), full_page=True)
    print("shot", name, page.url)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    page = b.new_page(viewport={"width": 1440, "height": 900})
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE); page.wait_for_load_state("networkidle")
    shot(page, "01_session_select")
    t = time.perf_counter()
    page.get_by_role("button", name="Load Analysis").first.click()
    page.get_by_text("Lap times").first.wait_for(timeout=20000)
    times["load_demo_to_overview_s"] = round(time.perf_counter() - t, 3)
    shot(page, "02_overview")
    page.get_by_role("link", name="Telemetry").first.click()
    page.get_by_text("Running time delta").first.wait_for(timeout=20000)
    shot(page, "03_telemetry")
    page.get_by_role("link", name="Tires & Stints").first.click()
    page.get_by_text("Stint timeline").first.wait_for(timeout=20000)
    shot(page, "04_tires_stints")
    page.get_by_role("link", name="Strategy Lab").first.click()
    page.get_by_role("button", name="Run Simulation").wait_for(timeout=20000)
    shot(page, "05_strategy_lab")
    grp = page.get_by_role("radiogroup", name="Strategy type")
    grp.get_by_text("Undercut").click()
    page.get_by_role("button", name="Run Simulation").click()
    page.get_by_text("Compare Actual vs Alternative").first.wait_for(timeout=20000)
    shot(page, "06_strategy_result")
    page.get_by_text("Compare Actual vs Alternative").first.click()
    page.get_by_text("Estimated delta breakdown").first.wait_for(timeout=20000)
    shot(page, "07_actual_vs_alternative")
    for w in (1024, 1366, 1920):
        page.set_viewport_size({"width": w, "height": 900})
        shot(page, f"layout_{w}_comparison")
    page.set_viewport_size({"width": 1440, "height": 900})
    b.close()

(OUT / "walk_result.json").write_text(json.dumps({"times": times, "page_errors": errors}, indent=2))
print(times, errors)
