import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def sample_name():
    return "pytest"


@pytest.fixture
def page():

    print("\nSetup Started")

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        context = browser.new_context()

        page = context.new_page()

        yield page

        print("\nTeardown Started")

        context.close()

        browser.close()