from selenium import webdriver

from utilities.config import HEADLESS


def create_driver():
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    return webdriver.Chrome(options=options)
