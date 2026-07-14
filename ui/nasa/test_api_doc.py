from playwright.sync_api import expect
import pytest
import allure

@pytest.mark.in_dev
def test_loading_page(chrome_page, base_url):
    page = chrome_page
    page.goto(base_url)
    browser_api_section = page.locator("section#browseAPI")
    expect(browser_api_section).to_be_visible(timeout=20000)
    allure.attach(
        page.screenshot(),
        name="homepage",
        attachment_type=allure.attachment_type.PNG
    )
    