import re
import sys

from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait

from pages.home_page import HomePage
from pages.navigation_page import NavigationPage
from utilities.config import SCREENSHOT_DIR, WAIT_SECONDS
from utilities.driver_factory import create_driver


def before_scenario(context, scenario):
    context.scenario_name = scenario.name
    context.driver = create_driver()
    context.wait = WebDriverWait(context.driver, WAIT_SECONDS)
    context.home_page = HomePage(context.driver)
    context.navigation_page = NavigationPage(context.driver)


def after_step(context, step):
    if step.status != "failed" or not hasattr(context, "driver"):
        return

    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    scenario_name = re.sub(r"[^A-Za-z0-9_-]+", "_", context.scenario_name).strip("_")
    screenshot_path = SCREENSHOT_DIR / f"FAILED_{scenario_name}.png"
    try:
        if not context.driver.save_screenshot(str(screenshot_path)):
            print(f"Could not save failure screenshot: {screenshot_path}", file=sys.stderr)
    except WebDriverException as error:
        print(f"Could not save failure screenshot: {error}", file=sys.stderr)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
