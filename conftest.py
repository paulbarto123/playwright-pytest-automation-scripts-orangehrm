import pytest
from playwright.sync_api import sync_playwright
from utils.screenshot_handler import setup_screenshot_handler

import pytest
from playwright.sync_api import Page
from pages.orangehrm_login_page import LoginPage

@pytest.fixture(scope="session")
def auth_storage(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    page = context.new_page()

    login = LoginPage(page)
    login.open()
    login.enter_username("Admin")
    login.enter_password("admin123")
    login.click_login()

    # Wait until dashboard visible
    # page.wait_for_selector("h6:has-text('Dashboard')")

    # Save login state
    context.storage_state(path="auth.json")

    browser.close()

    return "auth.json"

@pytest.fixture
def page(context, auth_storage):
    context = context.browser.new_context(storage_state=auth_storage)
    page = context.new_page()
    yield page
    context.close()


# @pytest.fixture(scope="session")
# def browser():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         yield browser
#         browser.close()

# @pytest.fixture
# def page(browser):
#     page = browser.new_page()
#     # page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#     # Setup screenshot handler to capture screenshots on every action
#     setup_screenshot_handler(page)
    
#     yield page
#     page.close()