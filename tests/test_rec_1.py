import re
from playwright.sync_api import Page, expect


def test_rec_example(page: Page) -> None:
    page.goto("about:blank")
    page.locator("body").click()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name="Admin").click()
    page.locator("span").filter(has_text="ram Tester").click()
    page.get_by_role("menuitem", name="Logout").click()
    expect(page.get_by_text("Password", exact=True)).to_be_visible()
    page.get_by_text("Password", exact=True).click()
    expect(page.locator("form")).to_contain_text("Password")