from playwright.sync_api import sync_playwright

def test_browser_module():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        context = browser.new_context()

        page = context.new_page()

        page.goto("https://practice.expandtesting.com")

        print("\nPage Title :")
        print(page.title())

        print("\nCurrent URL :")
        print(page.url)

        page.wait_for_timeout(2000)

        page.goto("https://practice.expandtesting.com/login")

        print("\nLogin Page Title :")
        print(page.title())

        page.wait_for_timeout(2000)

        page.go_back()

        page.wait_for_timeout(2000)

        page.go_forward()

        page.wait_for_timeout(2000)

        page.reload()

        page.wait_for_timeout(2000)

        browser.close()