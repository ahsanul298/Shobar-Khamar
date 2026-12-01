from selenium.webdriver.support.ui import WebDriverWait

from utilities.config import WAIT_SECONDS


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)
