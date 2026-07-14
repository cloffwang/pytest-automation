from appium.webdriver.common.appiumby import AppiumBy

from mobile.pages.base_page import BasePage


class CatalogPage(BasePage):
    product_list = (AppiumBy.ACCESSIBILITY_ID, "Products")
    # series elements can be located by locator or find all method
    first_product = (AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeOther[`name == 'ProductItem'`][1]")
    product_items = (AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeOther[`name == 'ProductItem'`]")
    cart_icon = (AppiumBy.ACCESSIBILITY_ID, "cart-BADGE")
    logo_header = (AppiumBy.ACCESSIBILITY_ID, "My Demo App")
    settings_btn = (AppiumBy.ACCESSIBILITY_ID, "More-tab-item")

    def is_loaded(self) -> bool:
        return self.is_visible(self.logo_header)

    def open_first_product(self) -> None:
        self.click(self.first_product)

    def open_first_product_from_list(self) -> None:
        self.find_all(self.product_items)[0].click()

    def open_cart(self) -> None:
        self.click(self.cart_icon)

    def is_settings_visible(self) -> bool:
        return self.is_visible(self.settings_btn)

    def click_more_btn(self) -> None:
        self.click(self.settings_btn)
