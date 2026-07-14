import json
import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

CONFIG_DIR = Path(__file__).parent / "config"
APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")

ENV_OVERRIDES = {
    "android": {
        "appium:deviceName": "APPIUM_ANDROID_DEVICE_NAME",
        "appium:platformVersion": "APPIUM_ANDROID_PLATFORM_VERSION",
        "appium:app": "APPIUM_ANDROID_APP_PATH",
        "appium:udid": "APPIUM_ANDROID_UDID",
    },
    "ios": {
        "appium:deviceName": "APPIUM_IOS_DEVICE_NAME",
        "appium:platformVersion": "APPIUM_IOS_PLATFORM_VERSION",
        "appium:app": "APPIUM_IOS_APP_PATH",
        "appium:udid": "APPIUM_IOS_UDID",
    },
}

OPTIONS_CLASSES = {
    "android": UiAutomator2Options,
    "ios": XCUITestOptions,
}


def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        choices=["android", "ios"],
        help="Mobile platform to run tests against: android or ios",
    )


def _load_capabilities(target_platform: str) -> dict:
    caps = json.loads((CONFIG_DIR / f"{target_platform}.caps.json").read_text())

    for cap_name, env_var in ENV_OVERRIDES[target_platform].items():
        value = os.environ.get(env_var)
        if value:
            caps[cap_name] = value

    return caps


@pytest.fixture(scope="session")
def platform(request) -> str:
    return request.config.getoption("--platform")


@pytest.fixture
def mobile_driver(platform):
    caps = _load_capabilities(platform)
    options = OPTIONS_CLASSES[platform]().load_capabilities(caps)

    driver = webdriver.Remote(APPIUM_SERVER_URL, options=options)
    yield driver
    driver.quit()
