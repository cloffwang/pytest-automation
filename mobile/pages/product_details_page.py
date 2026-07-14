from mobile.pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class ProductDetailsPage(BasePage):
    product_details_header = (AppiumBy.ACCESSIBILITY_ID, "ProductDetails-screen")

    def is_loaded(self) -> bool:
        return self.is_visible(self.product_details_header)