from appium.webdriver.common.appiumby import AppiumBy

from mobile.pages.base_page import BasePage


class LoginPage(BasePage):
    username_field = (AppiumBy.CLASS_NAME, "XCUIElementTypeTextField")
    password_field = (AppiumBy.CLASS_NAME, "XCUIElementTypeSecureTextField")
    login_button = (AppiumBy.XPATH, "//XCUIElementTypeButton[@name='Login']")
    error_message = (AppiumBy.ACCESSIBILITY_ID, "Error message")

    def is_loaded(self) -> bool:
        return self.is_visible(self.login_button)

    def login(self, username: str, password: str) -> None:
        self.send_keys(self.username_field, username)
        self.send_keys(self.password_field, password)
        self.driver.hide_keyboard() # hack to dismiss keyboard
        self.click(self.login_button)

    def error_message_visible(self) -> bool:
        return self.is_visible(self.error_message, timeout=5)
