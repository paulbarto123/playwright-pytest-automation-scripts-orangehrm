from playwright.sync_api import Page
from pages.user_management_page import UserManagementPage


def test_edit_random_user(page: Page):
    # Assume already logged in and navigated to User Management page
    user_page = UserManagementPage(page)

    username = user_page.edit_random_user()
    print(f"Editing user: {username}")

    # Assertion
    page.wait_for_url("**/saveSystemUser")
    assert page.locator("h6").inner_text() == "Edit User"