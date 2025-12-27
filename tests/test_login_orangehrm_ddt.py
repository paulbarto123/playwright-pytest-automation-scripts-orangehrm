import re  # regular expression module (not used in this script)
import pytest
import time
from playwright.sync_api import Page, expect
from utils.screenshot_handler import take_screenshot


# Function to read test data from a CSV file
def get_csv_data():
    import csv
    data = []
    with open("./test_data/data.csv", newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            data.append(row)  # add each row to the list
    return data  # return all CSV data as a list

# Function to read test data from a JSON file
def get_json_data() -> list:
    import json
    with open("./test_data/data2.json") as file:
        json_data = json.load(file)  # load JSON into a Python list
    return[ (item["username"], item["password"]) for item in json_data ]  # return list of tuples

# Run the test multiple times using data from the CSV file
@pytest.mark.parametrize("username,password", get_json_data())
def test_example(page: Page, username, password) -> None:
    
    # Open the login page
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    take_screenshot(page, "filledUsernamePassword")
    
    # Click the Login button
    page.get_by_role("button", name="Login").click()

    # Click Upgrade button after login (if available)
    # page.get_by_role("button", name="Upgrade").click()

    # Navigate to Dashboard
    page.get_by_role("link", name="Dashboard").click()
    take_screenshot(page,"dashboardClicked")