from playwright.sync_api import sync_playwright, expect

def test_waits():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        page.wait_for_load_state("load")

        username = page.locator("#username")

        username.wait_for()

        username.fill("practice")

        password = page.locator("#password")

        password.wait_for()

        password.fill("SuperSecretPassword!")

        page.get_by_role("button", name="Login").click()

        page.wait_for_url("**/secure")

        success = page.locator("#flash")

        success.wait_for()

        expect(success).to_be_visible()

        expect(success).to_contain_text(
            "You logged into a secure area!"
        )

        page.wait_for_timeout(3000)

        browser.close()



def test_wait_for_selector():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        page.wait_for_selector("#username")

        page.locator("#username").fill("practice")

        page.wait_for_timeout(2000)

        browser.close()



def test_wait_for_timeout():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com")

        page.wait_for_timeout(5000)

        browser.close()



def test_wait_for_response():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        with page.expect_response(
            lambda response: response.status == 200
        ):

            page.goto("https://practice.expandtesting.com")

        print("Response Received")

        browser.close()



def test_wait_for_request():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        with page.expect_request(
            lambda request: "practice.expandtesting.com" in request.url
        ):

            page.goto("https://practice.expandtesting.com")

        print("Request Captured")

        browser.close()

