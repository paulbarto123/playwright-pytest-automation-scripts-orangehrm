from playwright.sync_api import Page, expect
from .base_page import BasePage
import random

MENUS = [
    "Admin",
    "PIM",
    "Leave",
    "Time",
    "Recruitment",
    "My Info",
    "Performance",
    "Dashboard",
    "Directory",
    "Maintenance",
    "Buzz"
]

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.upgrade_button = page.get_by_role("button", name="Upgrade")
        self.dashboard_link = page.get_by_role("link", name="Dashboard")
        self.search_menu_box = page.get_by_role("textbox", name="Search")
        self.admin_submenu = page.get_by_role("link", name="Admin")
        self.pim_submenu = page.get_by_role("link", name="PIM")
        self.leave_submenu = page.get_by_role("link", name="Leave")
        self.time_submenu = page.get_by_role("link", name="Time")
        self.recruitment_submenu = page.get_by_role("link", name="Recruitment")
        self.my_info_submenu = page.get_by_role("link", name="My Info")
        self.performance_submenu = page.get_by_role("link", name="Performance")
        self.dashboard_submenu = page.get_by_role("link", name="Dashboard")
        self.directory_submenu = page.get_by_role("link", name="Directory")
        self.maintenance_submenu = page.get_by_role("link", name="Maintenance")
        self.claim_submenu = page.get_by_role("link", name="Claim")
        self.buzz_submenu = page.get_by_role("link", name="Buzz")
    
    def open_dashboard(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")

    def click_dashboard(self):
        self.dashboard_link.click()
    def click_admin_submenu(self):
        self.admin_submenu.click()
    def click_pim_submenu(self):
        self.pim_submenu.click()
    def click_leave_submenu(self):
        self.leave_submenu.click()
    def click_time_submenu(self):
        self.time_submenu.click()
    def click_recruitment_submenu(self):
        self.recruitment_submenu.click() 
    def click_my_info_submenu(self):
        self.my_info_submenu.click()
    def click_performance_submenu(self):
        self.performance_submenu.click()
    def click_directory_submenu(self):
        self.directory_submenu.click()
    def click_claim_submenu(self):
        self.claim_submenu.click()
    def click_buzz_submenu(self):
        self.buzz_submenu.click()
    
    def is_upgrade_button_visible(self):
        expect(self.upgrade_button).to_be_visible()
    
    def click_upgrade(self):
        self.upgrade_button.click()
    
    def search_random_menu(self, page: Page, timeout: int = 10000):
        menu_name = random.choice(MENUS)

        # Use first 2–3 characters as keyword
        keyword = menu_name[:2].lower()

        expect(self.search_menu_box).to_be_visible(timeout=timeout)
        self.search_menu_box.click()
        self.search_menu_box.fill("")
        self.search_menu_box.type(keyword)

        menu_item = page.get_by_role("link", name=menu_name)
        expect(menu_item).to_be_visible(timeout=timeout)
        menu_item.click()
        return menu_name
    
    # def find_menu(self, menu_hint: str):
    #     self.search_menu.fill(menu_hint)
    #     self.page.get_by_role("link", name=menu_name).click()



    # page.get_by_role("textbox", name="Search").click()
    # page.get_by_role("textbox", name="Search").fill("re")
    # page.get_by_role("link", name="Recruitment").click()
    # page.locator(".oxd-icon.bi-caret-down-fill.oxd-select-text--arrow").first.click()
    # page.get_by_role("option", name="Account Assistant").click()
    # page.locator("div").filter(has_text=re.compile(r"^-- Select --$")).nth(2).click()
    # page.get_by_role("listbox").get_by_text("Payroll Administrator").click()
    # page.locator("div").filter(has_text=re.compile(r"^-- Select --$")).nth(2).click()
    # page.get_by_role("option", name="Ranga Akunuri").click()
    # page.locator("div").filter(has_text=re.compile(r"^-- Select --$")).nth(2).click()
    # page.get_by_text("Shortlisted").click()