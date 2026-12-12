
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        yield browser

        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()

    page.set_default_timeout(15000)
    page.set_default_navigation_timeout(60000)

    yield page

    context.close()
