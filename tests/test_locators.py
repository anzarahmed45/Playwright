from playwright.sync_api import sync_playwright

def test_locators():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        page.wait_for_timeout(2000)

        page.locator("#username").fill("Anzar")
        page.wait_for_timeout(1000)
        page.locator("#username").fill("")

        page.locator("input[name='username']").fill("Anzar")
        page.wait_for_timeout(1000)
        page.locator("input[name='username']").fill("")

        page.locator("//input[@id='username']").fill("Anzar")
        page.wait_for_timeout(1000)
        page.locator("//input[@id='username']").fill("")

        page.locator("#password").fill("StrongPassword")
        page.wait_for_timeout(1000)
        page.locator("#password").fill("")

        page.get_by_role("button", name="Login").click()

        page.wait_for_timeout(3000)

        browser.close()