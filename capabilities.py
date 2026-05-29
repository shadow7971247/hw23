from pathlib import Path
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from config import config


def build_local_android():
    app_path = Path(__file__).parent / "resources" / "app-alpha-universal-release.apk"

    options = UiAutomator2Options()
    options.set_capability("platformName", "Android")
    options.set_capability("appium:automationName", "UiAutomator2")
    options.set_capability("appium:deviceName", config.local_device_name)
    options.set_capability("appium:udid", config.local_device_name)
    options.set_capability("appium:app", str(app_path.resolve()))
    options.set_capability("appium:appPackage", "org.wikipedia.alpha")
    options.set_capability("appium:appActivity", "org.wikipedia.main.MainActivity")
    options.set_capability("appium:ignoreHiddenApiPolicyError", True)

    return options


def build_bstack_options(platform):
    bstack_options = {
        "projectName": "Wikipedia",
        "buildName": "hw23",
        "sessionName": platform,
        "userName": config.browserstack_username,
        "accessKey": config.browserstack_access_key,
        "appiumVersion": "2.0.0",
    }

    if platform == "android":
        options = UiAutomator2Options()
        options.set_capability("platformName", "Android")
        options.set_capability("appium:deviceName", config.bstack_android_device)
        options.set_capability("appium:platformVersion", config.bstack_android_version)
        options.set_capability("appium:app", config.bstack_android_app)
        options.set_capability("appium:automationName", "UiAutomator2")
    else:
        bstack_options["deviceName"] = config.bstack_ios_device
        bstack_options["osVersion"] = config.bstack_ios_version

        options = XCUITestOptions()
        options.set_capability("platformName", "iOS")
        options.set_capability("appium:automationName", "XCUITest")
        options.set_capability("browserName", "Safari")

    options.set_capability("bstack:options", bstack_options)

    return options