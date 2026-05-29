from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class EmulatorArticleScreen(BaseScreen):
    POPUP_1_CLOSE = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.View/android.widget.Button")

    POPUP_2_CLOSE = (AppiumBy.ID, "org.wikipedia.alpha:id/closeButton")

    WEB_VIEW = (AppiumBy.ID, "org.wikipedia.alpha:id/page_web_view")

    def close_all_popups(self):
        try:
            close_button = self.wait.until(EC.element_to_be_clickable(self.POPUP_1_CLOSE))
            close_button.click()
        except:
            pass

        try:
            close_button = self.wait.until(EC.element_to_be_clickable(self.POPUP_2_CLOSE))
            close_button.click()
        except:
            pass

    def title(self):
        self.close_all_popups()

        import time
        time.sleep(2)

        try:
            web_view = self.wait.until(EC.presence_of_element_located(self.WEB_VIEW))
            web_view.click()
        except:
            pass

        time.sleep(3)

        elements = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")

        for elem in elements:
            text = elem.text
            if "Equalizer" in text or "Великий" in text:
                return text

        texts = [elem.text for elem in elements if elem.text]
        print("Found texts:", texts)

        return texts[0] if texts else ""