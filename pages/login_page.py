from playwright.sync_api import expect


class LoginPage:

    def __init__(self, page):

        self.page = page

        self.username = page.locator("#username")

        self.password = page.locator("#password")

        self.login_button = page.locator("#submit-login")

        self.flash_message = page.locator("#flash")

    def open(self):

        self.page.goto(
            "https://practice.expandtesting.com/login"
        )

    def login(self, username, password):

        self.username.fill(username)

        self.password.fill(password)

        self.login_button.click()

    def verify_login(self):

        expect(self.flash_message).to_contain_text(
            "You logged into a secure area!"
        )