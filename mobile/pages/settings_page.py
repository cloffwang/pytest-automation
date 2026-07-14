from appium.webdriver.common.appiumby import AppiumBy
from mobile.pages.base_page import BasePage

class SettingsPage(BasePage):
    login_menu_item = (AppiumBy.ACCESSIBILITY_ID, "LogOut-menu-item")

    def is_loaded(self) -> bool:
        return self.is_visible(self.login_menu_item)
    
    def click_logout(self) -> None:
        return self.click(self.login_menu_item)