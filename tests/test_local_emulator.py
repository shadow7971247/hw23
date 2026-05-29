import pytest
import allure


@pytest.mark.platform("android")
@allure.feature("Wikipedia Android Local")
@allure.story("Search on Emulator")
@allure.title("Search for The Equalizer 3 on emulator")
def test_emulator_search(local, search, article):
    with allure.step("Skip onboarding"):
        local.skip_onboarding()

    with allure.step(f'Search for "The Equalizer 3"'):
        search.search("The Equalizer 3")

    with allure.step("Open first search result"):
        search.open_first_result()

    with allure.step("Get article title"):
        title = article.title()

    with allure.step('Verify article contains "Equalizer"'):
        assert "Equalizer" in title