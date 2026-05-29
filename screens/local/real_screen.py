from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class RealScreen(BaseScreen):
    SKIP_BUTTONS = (AppiumBy.CLASS_NAME, "android.widget.Button")
    SKIP_TEXT_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@text='Пропустить']")

    def skip_onboarding(self):
        for i in range(3):
            self.wait.until(EC.presence_of_element_located(self.SKIP_BUTTONS))
            self.click(self.SKIP_BUTTONS)

        self.wait.until(EC.presence_of_element_located(self.SKIP_TEXT_BUTTON))
        self.click(self.SKIP_TEXT_BUTTON)