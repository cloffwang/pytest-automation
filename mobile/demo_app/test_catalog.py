import allure
import pytest


@pytest.mark.mobile
def test_open_first_product(catalog_page, product_details_page, attach_screenshot):
    with allure.step("Open the first product in the catalog"):
        catalog_page.open_first_product()

    with allure.step("Capture the product detail screen"):
        assert product_details_page.is_loaded()
        attach_screenshot("The product details screen")


@pytest.mark.mobile
@pytest.mark.in_dev
def test_open_cart(logged_in_driver, catalog_page):
    with allure.step("Open the cart from the catalog page"):
        catalog_page.open_cart()

    with allure.step("Capture the cart screen"):
        allure.attach(
            logged_in_driver.get_screenshot_as_png(),
            name="cart_screen",
            attachment_type=allure.attachment_type.PNG,
        )
