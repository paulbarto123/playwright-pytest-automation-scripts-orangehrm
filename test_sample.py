"""Playwright pytest test.

Usage (PowerShell):

    # run test using the project's venv Python
    .\venv1\Scripts\python.exe -m pytest -q

If you see errors about missing browser binaries, install Chromium:

    .\venv1\Scripts\python.exe -m playwright install chromium

This test uses Playwright's synchronous API and launches a temporary Chromium instance.
"""

from playwright.sync_api import sync_playwright


def test_google_title_contains_google():
        """Launch Chromium, go to google.com and assert the page title contains 'Google'."""
        with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto("https://www.google.com")

                title = page.title()
                # Basic assertion — Google title is usually 'Google', but may vary with locale/consent pages
                assert "Google" in title

                browser.close()