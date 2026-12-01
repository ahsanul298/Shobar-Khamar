import os
import time
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = os.getenv("TEST_URL", "https://www.shobarkhamar.com/bn/")
WAIT_SECONDS = 20
PROJECT_ROOT = Path(__file__).resolve().parents[1]


class SeleniumTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions()
        if os.getenv("HEADLESS", "1").lower() not in {"0", "false", "no"}:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-gpu")
        cls.driver = webdriver.Chrome(options=options)
        cls.wait = WebDriverWait(cls.driver, WAIT_SECONDS)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "driver"):
            cls.driver.quit()

    def setUp(self):
        self.driver.get(BASE_URL)
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "main")))

    def scroll_through_page(self):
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
