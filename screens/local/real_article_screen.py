from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class RealArticleScreen(BaseScreen):
    POPUP_1_CLOSE = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.View/android.widget.Button")

    POPUP_2_CLOSE = (AppiumBy.ID, "org.wikipedia.alpha:id/closeButton")

    ARTICLE_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Вашингтон, Дензел']")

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

        self.wait.until(EC.presence_of_element_located(self.ARTICLE_TITLE))
        return self.driver.find_element(*self.ARTICLE_TITLE).text