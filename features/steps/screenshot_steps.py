from behave import then, when

from utilities.config import SCREENSHOT_DIR


@when("I capture the desktop homepage screenshot")
def capture_homepage_screenshot(context):
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    context.screenshot_path = SCREENSHOT_DIR / "homepage-desktop.png"
    saved = context.home_page.save_desktop_screenshot(context.screenshot_path)
    assert saved, f"Could not save screenshot to {context.screenshot_path}"


@then("the homepage screenshot is saved")
def verify_homepage_screenshot(context):
    assert context.screenshot_path.is_file()
    assert context.screenshot_path.stat().st_size > 0
