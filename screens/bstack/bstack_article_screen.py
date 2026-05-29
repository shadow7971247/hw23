from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from screens.base_screen import BaseScreen


class BstackArticleScreen(BaseScreen):
    ARTICLE_TITLE = (AppiumBy.ID, "org.wikipedia.alpha:id/view_page_title_text")

    def title(self):
        self.wait.until(EC.presence_of_element_located(self.ARTICLE_TITLE))
        return self.get_text(self.ARTICLE_TITLE)