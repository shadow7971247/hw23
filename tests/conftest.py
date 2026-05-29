import pytest
from appium import webdriver
import allure
from allure_commons.types import AttachmentType
from config import config
from capabilities import build_bstack_options, build_local_android


def pytest_configure(config):
    config.addinivalue_line("markers", "android: Android tests")
    config.addinivalue_line("markers", "ios: IOS tests")
    config.addinivalue_line("markers", "platform(name): platform marker")


@pytest.fixture(scope="function")
def driver(request):
    marker = request.node.get_closest_marker("platform")
    if marker is None:
        raise RuntimeError("Use @pytest.mark.platform(...)")

    platform = marker.args[0].lower()

    if config.context == "bstack":
        options = build_bstack_options(platform)
        driver = webdriver.Remote(
            command_executor=config.browserstack_url,
            options=options
        )
    else:
        options = build_local_android()
        driver = webdriver.Remote(
            command_executor="http://127.0.0.1:4723",
            options=options
        )

    yield driver
    driver.quit()


@pytest.fixture
def ios_web(driver):
    from screens.bstack.ios_web_screen import IOSWebScreen
    return IOSWebScreen(driver)

@pytest.fixture
def onboarding(driver):
    from screens.local.onboarding_screen import OnboardingScreen
    return OnboardingScreen(driver)


@pytest.fixture
def local(driver):
    if config.context == "bstack":
        from screens.bstack.bstack_screen import BstackScreen
        return BstackScreen(driver)
    elif config.context == "local_emulator":
        from screens.local.emulator_screen import EmulatorScreen
        return EmulatorScreen(driver)
    else:
        from screens.local.real_screen import RealScreen
        return RealScreen(driver)


@pytest.fixture
def search(driver):
    if config.context == "bstack":
        from screens.bstack.bstack_search_screen import BstackSearchScreen
        return BstackSearchScreen(driver)
    elif config.context == "local_emulator":
        from screens.local.emulator_search_screen import EmulatorSearchScreen
        return EmulatorSearchScreen(driver)
    else:
        from screens.local.real_search_screen import RealSearchScreen
        return RealSearchScreen(driver)


@pytest.fixture
def article(driver):
    if config.context == "bstack":
        from screens.bstack.bstack_article_screen import BstackArticleScreen
        return BstackArticleScreen(driver)
    elif config.context == "local_emulator":
        from screens.local.emulator_article_screen import EmulatorArticleScreen
        return EmulatorArticleScreen(driver)
    else:
        from screens.local.real_article_screen import RealArticleScreen
        return RealArticleScreen(driver)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot",
                attachment_type=AttachmentType.PNG
            )
            allure.attach(
                driver.page_source,
                name="page_source",
                attachment_type=AttachmentType.XML
            )