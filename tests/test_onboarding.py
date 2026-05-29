import pytest
import allure


@pytest.mark.android
@pytest.mark.platform("android")
@allure.feature("Wikipedia Android")
@allure.story("Onboarding")
@allure.title("Complete onboarding flow through 4 screens")
def test_onboarding_flow(onboarding):
    screens = [
        ("Screen 1", onboarding.SCREEN_1),
        ("Screen 2", onboarding.SCREEN_2),
        ("Screen 3", onboarding.SCREEN_3),
        ("Screen 4", onboarding.SCREEN_4)
    ]

    for i, (name, screen) in enumerate(screens):
        with allure.step(f"Check {name}"):
            assert onboarding.is_screen_displayed(screen), f"{name} not displayed"

        if i < 3:
            with allure.step(f"Click Next on {name}"):
                onboarding.click_next()
        else:
            with allure.step("Click Skip on final screen"):
                onboarding.click_skip()

    with allure.step("Verify onboarding completed"):
        assert not onboarding.is_screen_displayed(onboarding.SCREEN_1)