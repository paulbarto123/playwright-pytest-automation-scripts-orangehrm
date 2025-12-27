import random
from playwright.sync_api import Page
from pages.base_page import BasePage


class UserManagementPage(BasePage):

    # Locators
    TABLE_ROWS = ".oxd-table-body .oxd-table-row"
    USERNAME_CELL = ".oxd-table-cell:nth-child(2)"
    EDIT_BUTTON = "button:has(i.bi-pencil-fill)"

    def __init__(self, page: Page):
        super().__init__(page)

    def wait_for_table(self):
        self.page.locator(self.TABLE_ROWS).first.wait_for()

    def get_random_row(self):
        rows = self.page.locator(self.TABLE_ROWS)
        row_count = rows.count()

        if row_count == 0:
            raise Exception("No users found in table")

        random_index = random.randint(0, row_count - 1)
        return rows.nth(random_index)

    def get_username_from_row(self, row):
        return row.locator(self.USERNAME_CELL).inner_text()

    def click_edit_from_row(self, row):
        row.locator(self.EDIT_BUTTON).click()

    def edit_random_user(self) -> str:
        self.wait_for_table()
        row = self.get_random_row()
        username = self.get_username_from_row(row)
        self.click_edit_from_row(row)
        return username