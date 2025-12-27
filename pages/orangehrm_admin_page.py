from playwright.sync_api import Page, expect
import re
class AdminPage:
    def __init__(self, page: Page):
        self.page = page
        self.table_body = page.locator(".oxd-table-body")
        self.rows = page.locator(".oxd-table-body .oxd-table-row")
        self.username_search_input = page.get_by_role("textbox").nth(1)
        self.empty_table_box = page.locator(".orangehrm-bottom-container")        
        self.norecords_text = page.get_by_text("InfoNo Records Found×")

        # Filters
        # self.user_role_dropdown = page.locator("label:has-text('User Role')").locator("..").get_by_role("combobox")
        self.user_role_dropdown = page.locator("div").filter(has_text=re.compile(r"^-- Select --$")).nth(2)
        self.search_button = page.get_by_role("button", name="Search")

        # Table
        # self.table_rows = page.locator("div.orangehrm-container tbody tr")
        # self.table_rows = page.get_by_role("table")

    def open_admin_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers")

    def input_username_search(self, username: str):
        self.username_search_input.fill(username)

    def click_search(self):
        self.search_button.click()

    def filter_by_user_role(self, role: str):
        self.user_role_dropdown.click()
        self.page.get_by_role("option", name=role).click()

    def validate_filtered_username(self, expected_username: str):
        data = self.get_all_table_data()
        # Get list of usernames only
        usernames = [row["username"] for row in data]

        print(usernames)
        assert expected_username in usernames, f"Expected username {expected_username} not found in the filtered results"
    
    def validate_empty_table(self):
        self.empty_table_box.wait_for()
        assert self.empty_table_box.is_visible(), "Expected empty table message not displayed"
    
    def validate_no_records_found(self):
        self.norecords_text.wait_for()
        assert self.norecords_text.is_visible(), "No Records Found message not displayed"

    def get_all_table_data(self):
        """Return all rows as list of dicts"""
        self.rows.first.wait_for()

        data = []
        row_count = self.rows.count()

        for i in range(row_count):
            cells = self.rows.nth(i).locator(".oxd-table-cell")

            row_data = {
                "username": cells.nth(1).inner_text().strip(),
                "role": cells.nth(2).inner_text().strip(),
                "employee_name": cells.nth(3).inner_text().strip(),
                "status": cells.nth(4).inner_text().strip(),
            }
            data.append(row_data)

        return data

    def get_all_user_roles(self):
        """Return list of all user roles"""
        self.rows.first.wait_for()

        roles = []
        for i in range(self.rows.count()):
            role = (
                self.rows
                .nth(i)
                .locator(".oxd-table-cell")
                .nth(2)
                .inner_text()
                .strip()
            )
            roles.append(role)

        return roles

# def test_example(page: Page) -> None:
#     page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#     page.get_by_role("textbox", name="Username").click()
#     page.get_by_role("textbox", name="Username").fill("Admin")
#     page.get_by_role("textbox", name="Username").press("Tab")
#     page.get_by_role("textbox", name="Password").fill("admin123")
#     page.get_by_role("button", name="Login").click()
#     page.get_by_role("link", name="Admin").click()
#     page.get_by_role("textbox").nth(1).click()
#     page.get_by_role("textbox").nth(1).fill("Admin")
#     page.get_by_role("button", name="Search").click()
#     expect(page.get_by_role("table")).to_contain_text("Admin")
#     page.get_by_role("button", name="Reset").click()
#     page.get_by_role("textbox").nth(1).click()
#     page.get_by_role("textbox").nth(1).fill("adm")
#     page.get_by_role("button", name="Search").click()
#     expect(page.locator(".orangehrm-bottom-container")).to_be_visible()
#     page.get_by_role("button", name="Reset").click()
#     page.get_by_role("textbox", name="Type for hints...").click()
#     page.get_by_role("textbox", name="Type for hints...").fill("akun")
#     page.get_by_role("button", name="Search").click()
#     page.get_by_role("textbox", name="Type for hints...").click()
#     page.get_by_role("textbox", name="Type for hints...").fill("man")
