import pytest
import allure


@pytest.mark.ios
@pytest.mark.platform("ios")
@allure.feature("Wikipedia iOS Web")
@allure.story("Search on Safari")
@allure.title("Search for The Equalizer on iOS Safari via BrowserStack")
def test_ios_search_equalizer(ios_web):
    with allure.step("Open Wikipedia website"):
        ios_web.open()

    with allure.step('Search for "The Equalizer"'):
        ios_web.search("The Equalizer")

    with allure.step('Verify page contains "Equalizer"'):
        assert ios_web.contains("Equalizer")