import re  # regular expression module (not used in this script)
import pytest
import time
from playwright.sync_api import Page, expect
from utils.screenshot_handler import take_screenshot
from utils.data_handler import get_json_data
from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import HomePage

def test_dashboard_pom(page: Page) -> None:
    dashboard = HomePage(page)
    dashboard.open_dashboard()

    dashboard.click_admin_submenu()
    take_screenshot(page, "afterAdminClicked")
    dashboard.click_pim_submenu()
    take_screenshot(page, "afterPIMClicked")
    dashboard.click_leave_submenu()
    take_screenshot(page, "afterLeaveClicked")
    dashboard.click_performance_submenu()
    take_screenshot(page, "afterPerformanceClicked")
    dashboard.click_claim_submenu()
    take_screenshot(page, "afterClaimClicked")
    dashboard.click_directory_submenu()
    take_screenshot(page, "afterDirectoryClicked")
    dashboard.click_my_info_submenu()
    take_screenshot(page, "afterMyInfoClicked")
    dashboard.click_buzz_submenu()
    take_screenshot(page, "afterBuzzClicked")
    dashboard.click_dashboard()
    take_screenshot(page, "afterDashboardClicked")
    dashboard.click_time_submenu()
    take_screenshot(page, "afterTimeClicked")
    dashboard.click_recruitment_submenu()
    take_screenshot(page, "afterRecruitmentClicked")

    dashboard.search_random_menu(page)
    take_screenshot(page, "afterSearchRandomMenuClicked")
