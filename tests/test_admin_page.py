import pytest
from playwright.sync_api import Page, expect
from pages.orangehrm_admin_page import AdminPage
from utils.screenshot_handler import take_screenshot

# @pytest.mark.regression
# def test_filter_user_role_ess(page):
#     system_users = SystemUsersPage(page)

#     system_users.open_admin_page()
#     take_screenshot(page, "adminPageOpened")
#     system_users.filter_by_user_role("ESS")
#     take_screenshot(page, "userRoleFilteredToESS")

#     roles = system_users.get_all_user_roles()

#     assert roles, "No rows displayed in the table"
#     assert all(role == "ESS" for role in roles)

# @pytest.mark.regression
# def test_filter_user_role_admin(page):
#     system_users = SystemUsersPage(page)

#     system_users.open_admin_page()
#     take_screenshot(page, "adminPageOpened")
#     system_users.filter_by_user_role("Admin")
#     system_users.click_search()
#     take_screenshot(page, "userRoleFilteredToAdmin")

#     roles = system_users.get_all_user_roles()

#     assert roles, "No rows displayed in the table"
#     assert all(role == "Admin" for role in roles)

@pytest.mark.regression
def test_filter_valid_username(page: Page):
    username= "Admin"
    adminpage = AdminPage(page)

    adminpage.open_admin_page()
    take_screenshot(page, "adminPageOpened")
    adminpage.input_username_search(username)
    adminpage.click_search()
    take_screenshot(page, "usernameFilteredToAdmin")

    adminpage.validate_filtered_username(username)
    take_screenshot(page, "validatedFilteredUsernameAdmin")

@pytest.mark.regression
def test_filter_invalid_username(page: Page):
    username= "adm"
    adminpage = AdminPage(page)

    adminpage.open_admin_page()
    take_screenshot(page, "adminPageOpened")
    adminpage.input_username_search(username)
    adminpage.click_search()
    take_screenshot(page, "usernameFiltered")

    adminpage.validate_empty_table()
    adminpage.validate_no_records_found()
    # take_screenshot(page, "validatedEmptyTableForInvalidUsername")

    take_screenshot(page, "validatedNoRecordsFoundMessage")


# @pytest.mark.regression
# def test_filter_user_role_ess(page: Page):
#     system_users = SystemUsersPage(page)

#     system_users.open_admin_page()
#     # Apply filter
#     system_users.filter_by_user_role("ESS")

#     # Fetch all roles from table
#     roles = system_users.get_all_user_roles_from_table()

#     for index, role in enumerate(roles):
#         print(f"Row {index + 1} User Role: {role}")
#         assert role == "ESS"


#     assert len(roles) > 0, "No records found for ESS role"

#     for role in roles:
#         assert role == "ESS", f"Expected ESS but found {role}"