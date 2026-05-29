from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class EmulatorSearchScreen(BaseScreen):
    SEARCH_TAB = (AppiumBy.ID, "org.wikipedia.alpha:id/nav_tab_search")
    SEARCH_TEXT_VIEW = (AppiumBy.ID, "org.wikipedia.alpha:id/search_text_view")
    SEARCH_INPUT = (AppiumBy.ID, "org.wikipedia.alpha:id/search_src_text")
    RESULT_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='The Equalizer 3']")

    def open_search(self):
        self.click(self.SEARCH_TAB)

    def search(self, text):
        self.open_search()
        self.wait.until(EC.presence_of_element_located(self.SEARCH_TEXT_VIEW))
        self.click(self.SEARCH_TEXT_VIEW)
        self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        self.type(self.SEARCH_INPUT, text)
        self.driver.press_keycode(66)

        import time
        time.sleep(2)

    def open_first_result(self):
        elements = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        for elem in elements:
            if "The Equalizer 3" in elem.text:
                elem.click()
                return

        if elements:
            elements[0].click()