from pathlib import Path
from datetime import datetime
import time

# Create screenshots directory
SCREENSHOTS_DIR = Path("reports/screenshots")
SCREENSHOTS_DIR.mkdir(exist_ok=True)

counter = {"value": 0}


def take_screenshot(page, action_name):
    """Take a screenshot and save it with a timestamp and action name"""
    counter["value"] += 1
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]  # milliseconds
    screenshot_path = SCREENSHOTS_DIR / f"{counter['value']:03d}_{action_name}_{timestamp}.png"
    time.sleep(2)  # wait for 2 seconds before taking screenshot
    page.screenshot(path=str(screenshot_path))
    return screenshot_path


def setup_screenshot_handler(page):
    """Setup screenshot handler to capture screenshots on every action"""
    def on_before_action(action):
        take_screenshot(page, action.get('name', 'action'))
    
    page.on("before_action", on_before_action)
