from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class OnboardingScreen(BaseScreen):
    NEXT_BUTTON = (AppiumBy.XPATH, "//android.widget.Button")
    SKIP_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@text='Skip']")

    SCREEN_1 = (AppiumBy.XPATH, "//android.widget.TextView[@text=\"All the world's knowledge\"]")
    SCREEN_2 = (AppiumBy.XPATH, "//android.widget.TextView[@text='Data & Privacy']")
    SCREEN_3 = (AppiumBy.XPATH, "//android.widget.TextView[@text='Read in more than 300 languages']")
    SCREEN_4 = (AppiumBy.XPATH, "//android.widget.TextView[@text='Follow your curiosity']")

    def click_next(self):
        elements = self.wait.until(EC.presence_of_all_elements_located(self.NEXT_BUTTON))
        if elements:
            elements[0].click()

    def click_skip(self):
        self.click(self.SKIP_BUTTON)

    def is_screen_displayed(self, screen_locator):
        try:
            self.wait.until(EC.presence_of_element_located(screen_locator))
            return True
        except:
            return False