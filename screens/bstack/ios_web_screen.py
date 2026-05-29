from appium.webdriver.common.appiumby import AppiumBy
from screens.base_screen import BaseScreen


class IOSWebScreen(BaseScreen):
    SEARCH_INPUT = (AppiumBy.NAME, "search")
    SUBMIT_BUTTON = (AppiumBy.XPATH, "//button[@type='submit']")

    def open(self):
        self.driver.get("https://www.wikipedia.org")

    def search(self, text):
        self.type(self.SEARCH_INPUT, text)
        self.click(self.SUBMIT_BUTTON)

    def contains(self, text):
        return text in self.driver.page_source