"""Read-only Selenium smoke tests for the Shobar Khamar Bengali homepage.

Run:
    python -m pip install selenium
    python selenium_shobarkhamar_test.py

Chrome must be installed. Selenium Manager will locate/download a compatible
ChromeDriver. Set HEADLESS=0 to show the browser, or set TEST_URL to override
the target URL.
"""

import os
import time
import unittest
from urllib.parse import urlparse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = os.getenv("TEST_URL", "https://www.shobarkhamar.com/bn/")
TIMEOUT_SECONDS = 20


class ShobarKhamarHomepageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions()
        if os.getenv("HEADLESS", "1").lower() not in {"0", "false", "no"}:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-gpu")
        cls.driver = webdriver.Chrome(options=options)
        cls.wait = WebDriverWait(cls.driver, TIMEOUT_SECONDS)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "driver"):
            cls.driver.quit()

    def setUp(self):
        self.driver.get(BASE_URL)
        self.wait.until(lambda driver: driver.execute_script(
            "return document.readyState"
        ) == "complete")
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "main")))
        self._scroll_through_page()

    def test_homepage_loads_in_bengali(self):
        self.assertIn("Shobar Khamar", self.driver.title)
        language = self.driver.find_element(By.TAG_NAME, "html").get_attribute("lang")
        self.assertTrue(language and language.lower().startswith("bn"),
                        f"Expected Bengali lang attribute, got {language!r}")
        self.assertTrue(self.driver.find_element(By.CSS_SELECTOR, "main h1").is_displayed())

    def test_key_homepage_sections_are_present(self):
        expected_headings = (
            "সারা বাংলাদেশে আমাদের কভারেজ",
            "আমরা কী অফার করি",
            "খামারি বাজারের পণ্য",
            "রিসার্চ পেপার",
        )
        headings = {
            heading.text.strip()
            for heading in self.driver.find_elements(By.CSS_SELECTOR, "main h2")
            if heading.text.strip()
        }
        for heading in expected_headings:
            with self.subTest(section=heading):
                self.assertIn(heading, headings)

    def test_homepage_links_have_destinations(self):
        links = self.driver.find_elements(By.CSS_SELECTOR, "a")
        self.assertGreater(len(links), 0, "No links found on the homepage")

        missing_destinations = [
            link.text.strip() or link.get_attribute("aria-label") or "<unlabeled link>"
            for link in links
            if not (link.get_attribute("href") or "").strip()
        ]
        self.assertEqual(
            missing_destinations,
            [],
            f"Links without destinations: {missing_destinations}",
        )

        current_host = urlparse(BASE_URL).hostname
        internal_links = [
            link for link in links
            if urlparse(link.get_attribute("href")).hostname == current_host
        ]
        self.assertGreater(len(internal_links), 0, "No links point to the site itself")

    def _scroll_through_page(self):
        y = 0
        for _ in range(100):
            page_height = self.driver.execute_script(
                "return document.documentElement.scrollHeight"
            )
            if y >= page_height:
                break
            self.driver.execute_script("window.scrollTo(0, arguments[0]);", y)
            y += 600
            time.sleep(0.12)
        self.driver.execute_script("window.scrollTo(0, 0);")


if __name__ == "__main__":
    unittest.main(verbosity=2)
