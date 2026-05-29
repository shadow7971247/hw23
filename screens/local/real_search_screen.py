from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class RealSearchScreen(BaseScreen):

    SEARCH_TAB = (AppiumBy.ID, "org.wikipedia.alpha:id/nav_tab_search")
    SEARCH_TEXT_VIEW = (AppiumBy.ID, "org.wikipedia.alpha:id/search_text_view")
    SEARCH_INPUT = (AppiumBy.ID, "org.wikipedia.alpha:id/search_src_text")
    RESULT_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Вашингтон, Дензел']")

    def open_search(self):
        self.click(self.SEARCH_TAB)

    def search(self, text):
        self.open_search()
        self.wait.until(EC.presence_of_element_located(self.SEARCH_TEXT_VIEW))
        self.click(self.SEARCH_TEXT_VIEW)
        self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        self.type(self.SEARCH_INPUT, text)
        self.driver.press_keycode(66)

    def open_first_result(self):
        self.wait.until(EC.presence_of_element_located(self.RESULT_TITLE))
        self.click(self.RESULT_TITLE)

    def has_results(self):
        elements = self.driver.find_elements(*self.RESULT_TITLE)
        return len(elements) > 0