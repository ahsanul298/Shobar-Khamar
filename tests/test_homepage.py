from selenium.webdriver.common.by import By

from tests.support import SeleniumTestCase


class HomepageTests(SeleniumTestCase):
    def test_homepage_title_language_and_main_heading(self):
        self.assertIn("Shobar Khamar", self.driver.title)
        language = self.driver.find_element(By.TAG_NAME, "html").get_attribute("lang")
        self.assertTrue(language and language.lower().startswith("bn"))
        self.assertTrue(self.driver.find_element(By.CSS_SELECTOR, "main h1").is_displayed())

    def test_key_sections_are_present(self):
        self.scroll_through_page()
        headings = {
            heading.text.strip()
            for heading in self.driver.find_elements(By.CSS_SELECTOR, "main h2")
            if heading.text.strip()
        }
        expected_headings = (
            "সারা বাংলাদেশে আমাদের কভারেজ",
            "আমরা কী অফার করি",
            "খামারি বাজারের পণ্য",
            "রিসার্চ পেপার",
        )
        for expected in expected_headings:
            with self.subTest(section=expected):
                self.assertIn(expected, headings)
