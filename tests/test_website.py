import re
from playwright.sync_api import Page, expect


def test_rec2_example(page: Page) -> None:
    page.goto("https://preview.crossclassify.com/6374ccdfc84fea8d3f2b3d32/")
    page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(4).click()
    page.get_by_role("button", name="Choose Action").click()
    page.locator("div").filter(has_text=re.compile(r"^Approve$")).first.click()
    page.goto("https://preview.crossclassify.com/6374ccdfc84fea8d3f2b3d32/")
    page.locator(".MuiDataGrid-row.MuiDataGrid-row--dynamicHeight.Mui-hovered > div:nth-child(4) > .MuiGrid-root.MuiGrid-container > .MuiGrid-root > a > .MuiButtonBase-root").click()
    page.get_by_role("button", name="Choose Action").click()
    page.locator("div").filter(has_text="Block").nth(2).click()
    page.get_by_role("button", name="Review").nth(2).click()
    page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(4).click()
    expect(page.get_by_role("heading", name="Ke***rt@example.com")).to_be_visible()
    page.goto("https://preview.crossclassify.com/6374ccdfc84fea8d3f2b3d32/account-opening/registrations/")
    page.get_by_role("button", name="Overview").first.click()
    page.goto("https://preview.crossclassify.com/6374ccdfc84fea8d3f2b3d32/")
    page.get_by_role("button", name="Add App").click()
    page.get_by_role("button", name="web app Android").click()
    page.locator("input[name=\"name\"]").click()
    page.locator("input[name=\"name\"]").fill("FirstWeb")
    page.locator("input[name=\"url\"]").click()
    page.locator("input[name=\"url\"]").fill("www.google.com")
    page.locator("div").filter(has_text=re.compile(r"^Create$")).click()

