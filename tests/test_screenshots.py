import os
from pathlib import Path

from selenium.webdriver.common.by import By

from tests.support import PROJECT_ROOT, SeleniumTestCase


class ScreenshotTests(SeleniumTestCase):
    def test_saves_desktop_homepage_screenshot(self):
        screenshot_dir = Path(
            os.getenv("SCREENSHOT_DIR", str(PROJECT_ROOT / "artifacts" / "screenshots"))
        )
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / "homepage-desktop.png"

        self.assertTrue(self.driver.find_element(By.CSS_SELECTOR, "main h1").is_displayed())
        self.assertTrue(self.driver.save_screenshot(str(screenshot_path)))
        self.assertGreater(screenshot_path.stat().st_size, 0)
