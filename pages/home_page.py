import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from utilities.config import BASE_URL


EXPECTED_SECTIONS = (
    "সারা বাংলাদেশে আমাদের কভারেজ",
    "আমরা কী অফার করি",
    "খামারি বাজারের পণ্য",
    "রিসার্চ পেপার",
)


class HomePage(BasePage):
    def open(self):
        self.driver.get(BASE_URL)
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState")
            == "complete"
        )
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "main")))
        return self

    @property
    def title(self):
        return self.driver.title

    @property
    def language(self):
        return self.driver.find_element(By.TAG_NAME, "html").get_attribute("lang")

    def main_heading_is_visible(self):
        return self.driver.find_element(
            By.CSS_SELECTOR, "main h1"
        ).is_displayed()

    def load_lazy_sections(self):
        previous_height = -1
        for _ in range(20):
            height = self.driver.execute_script(
                "return document.documentElement.scrollHeight"
            )
            self.driver.execute_script("window.scrollTo(0, arguments[0]);", height)
            if height == previous_height:
                break
            previous_height = height
            time.sleep(0.1)
        self.driver.execute_script("window.scrollTo(0, 0);")

    def section_headings(self):
        headings = self.driver.execute_script(
            """
            return Array.from(document.querySelectorAll("main h2"))
                .map(heading => heading.innerText.trim())
                .filter(Boolean);
            """
        )
        return set(headings)

    def save_desktop_screenshot(self, path):
        self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "main h1"))
        )
        return self.driver.save_screenshot(str(path))
