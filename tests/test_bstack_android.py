import pytest
import allure


@pytest.mark.android
@pytest.mark.platform("android")
@allure.feature("Wikipedia Android BrowserStack")
@allure.story("Search on BrowserStack")
@allure.title("Search for Denzel Washington on BrowserStack Android")
class TestBstackAndroid:

    @allure.step("Search and verify results")
    def test_bstack_search(self, local, search):
        with allure.step("Skip onboarding (not present on BrowserStack)"):
            local.skip()

        with allure.step('Search for "Denzel Washington"'):
            search.search("Denzel Washington")

        with allure.step("Verify search results exist"):
            assert search.has_results()