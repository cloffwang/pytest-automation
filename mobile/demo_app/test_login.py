import allure
import pytest

@pytest.mark.mobile
@pytest.mark.parametrize("user_name, passwd", [(
    "bob@example.com", "10203040"
)])
def test_force_login(login_page, catalog_page, settings_page, user_name, passwd, attach_screenshot):
    with allure.step("Launch the app"):
        assert catalog_page.is_loaded()
        attach_screenshot(description="App Lauched")

    with allure.step("Tap on MORE button"):
        assert catalog_page.is_settings_visible()
        catalog_page.click_more_btn()
        assert settings_page.is_loaded()
        attach_screenshot(description="Settings page")

    with allure.step("Tap on Logout in Settings and Login page should be loaded"):
        settings_page.click_logout()
        assert login_page.is_loaded()
        attach_screenshot(description="Login page")

    with allure.step("Start Login in login page"):
        login_page.login(username=user_name, password=passwd)

    with allure.step("Verify the catalog page loaded"):
        assert catalog_page.is_loaded(), "Catalog page did not load after login"
        attach_screenshot(description="catalog_after_login")


@pytest.mark.mobile
@pytest.mark.skip("the error message is not implemented")
def test_invalid_login_shows_error(login_page, attach_screenshot):
    with allure.step("Log in with invalid credentials"):
        login_page.login("invalid_user", "wrong_password")

    with allure.step("Verify an error message is shown"):
        assert login_page.error_message_visible(), "Expected error message was not displayed"
        attach_screenshot(description="login_error")
