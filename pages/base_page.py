from playwright.sync_api import Page, expect
from typing import Optional
from config import BASE_URL

class BasePage:
    """Base page class with common methods and wait handling for all page objects"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def goto(self, path: str):
        self.page.goto(f"{BASE_URL}{path}", wait_until="load")

    def wait_for_element(self, locator, timeout: int = 5000):
        """Wait for an element to be visible"""
        return self.page.locator(locator).wait_for(state="visible", timeout=timeout)
    
    def wait_for_load_state(self, state: str = "networkidle", timeout: int = 120000):
        """Wait for page load state (load, domcontentloaded, networkidle)"""
        self.page.wait_for_load_state(state, timeout=timeout)
    
    def navigate_to(self, url: str):
        """Navigate to a URL"""
        self.page.goto(url)
    
    def click_element(self, locator):
        """Click an element"""
        element = self.page.locator(locator)
        element.wait_for(state="visible")
        element.click()
    
    def fill_input(self, locator, text: str):
        """Fill an input field"""
        element = self.page.locator(locator)
        element.wait_for(state="visible")
        element.click()
        element.fill(text)
    
    def get_text(self, locator: str) -> str:
        """Get text from an element"""
        element = self.page.locator(locator)
        element.wait_for(state="visible")
        return element.text_content()
    
    def is_element_visible(self, locator: str) -> bool:
        """Check if an element is visible"""
        try:
            expect(self.page.locator(locator)).to_be_visible()
            return True
        except AssertionError:
            return False
    
    def is_element_enabled(self, locator: str) -> bool:
        """Check if an element is enabled"""
        try:
            expect(self.page.locator(locator)).to_be_enabled()
            return True
        except AssertionError:
            return False
    
    def get_current_url(self) -> str:
        """Get the current page URL"""
        return self.page.url
    
    def get_page_title(self) -> str:
        """Get the page title"""
        return self.page.title()
    
    def take_screenshot(self, name: str = "screenshot"):
        """Take a screenshot of the current page"""
        self.page.screenshot(path=f"reports/screenshots/{name}.png")
    
    def wait_for_page_load(self):
        self.page.wait_for_load_state("networkidle")
    
    def delay(self, seconds: int):
        """Delay execution for a given number of seconds"""
        self.page.wait_for_timeout(seconds * 1000)
