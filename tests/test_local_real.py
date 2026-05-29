import pytest
import allure


@pytest.mark.platform("android")
@allure.feature("Wikipedia Android Local")
@allure.story("Search on Real Device")
@allure.title("Search for Denzel Washington on real phone")
def test_real_phone_search(local, search, article):
    with allure.step("Skip onboarding"):
        local.skip_onboarding()

    with allure.step('Search for "Denzel Washington"'):
        search.search("Denzel Washington")

    with allure.step("Open first search result"):
        search.open_first_result()

    with allure.step("Get article title"):
        title = article.title()

    with allure.step('Verify article contains "Вашингтон"'):
        assert "Вашингтон" in title