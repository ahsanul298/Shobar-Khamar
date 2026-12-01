import os
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.support import PROJECT_ROOT, SeleniumTestCase


class ScreenshotTests(SeleniumTestCase):
    def test_saves_desktop_homepage_screenshot(self):
        screenshot_dir = Path(
            os.getenv("SCREENSHOT_DIR", str(PROJECT_ROOT / "artifacts" / "screenshots"))
        )
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / "homepage-desktop.png"

        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "main h1")))
        self.assertTrue(self.driver.save_screenshot(str(screenshot_path)))
        self.assertGreater(screenshot_path.stat().st_size, 0)
