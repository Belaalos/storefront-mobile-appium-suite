import os

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

APK_PATH = os.environ.get(
    "APK_PATH", os.path.join(os.path.dirname(__file__), "apps", "my-demo-app.apk")
)
APPIUM_SERVER = os.environ.get("APPIUM_SERVER", "http://127.0.0.1:4723")


@pytest.fixture()
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = os.environ.get("DEVICE_NAME", "Android Emulator")
    options.app = APK_PATH
    options.app_package = "com.saucelabs.mydemoapp.android"
    options.app_activity = "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
    options.no_reset = False
    driver = webdriver.Remote(APPIUM_SERVER, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
