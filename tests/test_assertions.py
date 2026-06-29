from playwright.sync_api import sync_playwright, expect

def test_assertions():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        page.wait_for_load_state("load")

        expect(page).to_have_title("Test Login Page for Automation Testing Practice")

        expect(page).to_have_url(
            "https://practice.expandtesting.com/login"
        )

        username = page.locator("#username")

        expect(username).to_be_visible()

        expect(username).to_be_enabled()

        expect(username).to_have_attribute(
            "name",
            "username"
        )

        username.fill("practice")

        expect(username).to_have_value("practice")

        password = page.locator("#password")

        expect(password).to_be_visible()

        expect(password).to_be_enabled()

        password.fill("SuperSecretPassword!")

        expect(password).to_have_value(
            "SuperSecretPassword!"
        )

        login_button = page.get_by_role(
            "button",
            name="Login"
        )

        expect(login_button).to_be_visible()

        expect(login_button).to_be_enabled()

        expect(login_button).to_have_text("Login")

        login_button.click()

        page.wait_for_url(
            "**/secure"
        )

        message = page.locator("#flash")

        message.wait_for()

        expect(message).to_be_visible()

        expect(message).to_contain_text(
            "You logged into a secure area!"
        )

        page.wait_for_timeout(3000)

        browser.close()