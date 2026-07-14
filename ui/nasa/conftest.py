from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture
def chrome_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True
        )
        context = browser.new_context(
            viewport={"height": 1440, "width": 2560},
            locale="en-US"
        )
        page = context.new_page()
        yield page
        page.close()
        context.close()
        browser.close()

@pytest.fixture
def base_url():
    return "https://api.nasa.gov/"