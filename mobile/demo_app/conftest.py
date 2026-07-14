import pytest, allure

from mobile.pages.catalog_page import CatalogPage
from mobile.pages.login_page import LoginPage
from mobile.pages.settings_page import SettingsPage
from mobile.pages.product_details_page import ProductDetailsPage

@pytest.fixture
def login_page(mobile_driver):
    return LoginPage(mobile_driver)


@pytest.fixture
def catalog_page(mobile_driver):
    return CatalogPage(mobile_driver)

@pytest.fixture
def settings_page(mobile_driver):
    return SettingsPage(mobile_driver)

@pytest.fixture
def attach_screenshot(mobile_driver):
    def _attach_screenshot(description: str = "screenshot"):
        allure.attach(
            mobile_driver.get_screenshot_as_png(),
            name=description,
            attachment_type=allure.attachment_type.PNG,
        )
    return _attach_screenshot

@pytest.fixture
def product_details_page(mobile_driver):
    return ProductDetailsPage(mobile_driver)