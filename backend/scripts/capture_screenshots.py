"""
Capture app screenshots for the PDF report (Playwright + system Chrome).
Run: venv/Scripts/python.exe scripts/capture_screenshots.py
"""
import asyncio
import os

from playwright.async_api import async_playwright

BASE = "http://localhost:3001"
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "screenshots")
os.makedirs(OUT, exist_ok=True)


async def shot(page, name, wait=1500):
    await page.wait_for_timeout(wait)
    path = os.path.join(OUT, f"{name}.png")
    await page.screenshot(path=path, full_page=False)
    print(f"  saved {name}.png")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()

        # Public pages
        await page.goto(f"{BASE}/", wait_until="networkidle")
        await shot(page, "01_landing")

        await page.goto(f"{BASE}/login", wait_until="networkidle")
        await shot(page, "02_login")

        await page.goto(f"{BASE}/register", wait_until="networkidle")
        await shot(page, "03_register")

        # Login
        await page.goto(f"{BASE}/login", wait_until="networkidle")
        await page.fill('input[type="text"]', "admin")
        await page.fill('input[type="password"]', "AdminPass123!")
        await page.click('button[type="submit"]')
        await page.wait_for_url("**/dashboard**", timeout=15000)
        await page.wait_for_timeout(2500)
        await shot(page, "04_dashboard_overview")

        # Tabs: sensors, predictions, alerts, map, chatbot
        for tab_id, name in [
            ("sensors", "05_dashboard_sensors"),
            ("predictions", "06_dashboard_predictions"),
            ("alerts", "07_dashboard_alertes"),
            ("map", "08_dashboard_carte"),
        ]:
            await page.click(f'button:has-text("{"Capteurs" if tab_id=="sensors" else "Prédictions" if tab_id=="predictions" else "Alertes" if tab_id=="alerts" else "Carte"}")')
            await shot(page, name, wait=2500 if tab_id == "map" else 1500)

        # Chatbot tab + send a message
        await page.click('button:has-text("Chatbot")')
        await page.wait_for_timeout(1000)
        await page.fill('input[placeholder*="question"]', "Quels sont les risques actuels ?")
        await page.click('button:has(svg)')
        await page.wait_for_timeout(12000)  # LLM response time
        await shot(page, "09_dashboard_chatbot", wait=500)

        # Admin page
        await page.goto(f"{BASE}/admin", wait_until="networkidle")
        await page.wait_for_timeout(2000)
        await shot(page, "10_admin_overview")
        await page.click('button:has-text("Utilisateurs")')
        await page.wait_for_timeout(1200)
        await shot(page, "11_admin_users")
        await page.click('button:has-text("Santé système")')
        await page.wait_for_timeout(1200)
        await shot(page, "12_admin_health")

        await browser.close()
        print("Done.")


asyncio.run(main())
