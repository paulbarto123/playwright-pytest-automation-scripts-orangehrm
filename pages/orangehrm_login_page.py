from playwright.sync_api import Page
from .base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")
    
    def open(self):
        self.goto("/web/index.php/auth/login")
        # self.wait_for_load_state("networkidle")

    def enter_username(self, username: str):
        self.username_input.wait_for(state="visible")
        self.username_input.fill(username)

    def enter_password(self, password: str):
        self.password_input.wait_for(state="visible")
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.wait_for(state="visible")
        self.login_button.click()

    def login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        self.delay(2)  # wait for 2 seconds after login