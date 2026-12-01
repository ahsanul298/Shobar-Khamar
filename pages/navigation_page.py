from urllib.parse import urlparse

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.config import BASE_URL


EXPECTED_PUBLIC_LINKS = ("খামারি বাজার", "গবাদিপশু", "ইভেন্ট", "ব্লগ", "সংবাদ")


class NavigationPage(BasePage):
    def links(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "a")

    def labels(self):
        return {
            link.text.strip()
            for link in self.links()
            if link.text.strip()
        }

    def missing_destinations(self):
        return [
            link.text.strip() or link.get_attribute("aria-label") or "<unlabeled link>"
            for link in self.links()
            if not (link.get_attribute("href") or "").strip()
        ]

    def internal_links(self):
        current_host = urlparse(BASE_URL).hostname
        return [
            link
            for link in self.links()
            if urlparse(link.get_attribute("href") or "").hostname == current_host
        ]
