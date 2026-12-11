"""Screenshot user-visible error / partial-data states."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    page = b.new_page(viewport={"width": 1440, "height": 900})
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto("http://localhost:5173"); page.wait_for_load_state("networkidle")
    # E05: qualifying on demo
    page.select_option("#session", "Q")
    page.get_by_role("button", name="Load Analysis").first.click()
    page.wait_for_timeout(1500)
    page.screenshot(path=str(OUT / "err_E05_qualifying.png"), full_page=True)
    # Limited data demo -> telemetry
    page.select_option("#session", "R")
    page.select_option("#event", "2")
    page.wait_for_timeout(800)
    page.get_by_role("button", name="Load Analysis").first.click()
    page.get_by_text("Lap times").first.wait_for(timeout=20000)
    page.get_by_role("link", name="Telemetry").first.click()
    page.wait_for_timeout(2000)
    page.screenshot(path=str(OUT / "err_E06_limited_telemetry.png"), full_page=True)
    page.get_by_role("link", name="Tires & Stints").first.click()
    page.wait_for_timeout(1500)
    page.screenshot(path=str(OUT / "err_F13_limited_tires.png"), full_page=True)
    # F15: real race falls back to labelled demo (source offline here)
    page.goto("http://localhost:5173"); page.wait_for_load_state("networkidle")
    page.get_by_role("button", name="Try real race: 2023 Bahrain").click()
    page.wait_for_timeout(4000)
    page.screenshot(path=str(OUT / "err_F15_fallback_notice.png"), full_page=True)
    b.close()
print("page errors:", errors)
