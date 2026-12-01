from urllib.parse import urlparse

from selenium.webdriver.common.by import By

from tests.support import BASE_URL, SeleniumTestCase


class NavigationTests(SeleniumTestCase):
    def test_footer_navigation_links_have_destinations(self):
        links = self.driver.find_elements(By.CSS_SELECTOR, "a")
        self.assertGreater(len(links), 0, "No links found on the homepage")

        missing_destinations = [
            link.text.strip() or link.get_attribute("aria-label") or "<unlabeled link>"
            for link in links
            if not (link.get_attribute("href") or "").strip()
        ]
        self.assertEqual(missing_destinations, [])

        link_labels = {link.text.strip() for link in links}
        expected_labels = ("খামারি বাজার", "গবাদিপশু", "ইভেন্ট", "ব্লগ", "সংবাদ")
        for expected in expected_labels:
            with self.subTest(link=expected):
                self.assertIn(expected, link_labels)

        current_host = urlparse(BASE_URL).hostname
        internal_links = [
            link for link in links
            if urlparse(link.get_attribute("href")).hostname == current_host
        ]
        self.assertGreater(len(internal_links), 0, "No links point to the site itself")
