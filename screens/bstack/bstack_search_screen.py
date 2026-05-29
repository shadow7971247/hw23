from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class BstackSearchScreen(BaseScreen):
    SEARCH_ICON = (AppiumBy.ACCESSIBILITY_ID, "Search Wikipedia")
    SEARCH_INPUT = (AppiumBy.ID, "org.wikipedia.alpha:id/search_src_text")
    RESULT_TITLE = (AppiumBy.ID, "org.wikipedia.alpha:id/page_list_item_title")

    def search(self, text):
        self.click(self.SEARCH_ICON)
        self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        self.type(self.SEARCH_INPUT, text)

    def has_results(self):
        elements = self.driver.find_elements(*self.RESULT_TITLE)
        return len(elements) > 0