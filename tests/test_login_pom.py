import re  # regular expression module (not used in this script)
import pytest
import time
from playwright.sync_api import Page, expect
from utils.screenshot_handler import take_screenshot
from utils.data_handler import get_json_data
from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import HomePage

# Run the test multiple times using data from the json file
# @pytest.mark.test_login_pom
# @pytest.fixture
# @pytest.mark.parametrize(
#     "username,password",
#     [("Admin", "admin123")]
# )
@pytest.mark.parametrize("username,password", get_json_data())
def test_using_login_pom(page: Page, username, password) -> None:

    # login = LoginPage(page)
    # login.open()
    # login.enter_username(username)
    # login.enter_password(password)
    # login.click_login()
    # take_screenshot(page, "afterLoginClicked")

    dashboard = HomePage(page)
    dashboard.click_dashboard()
    take_screenshot(page, "afterDashboardClicked")

    dashboard.search_random_menu(page)
    take_screenshot(page, "afterSearchRandomMenuClicked")