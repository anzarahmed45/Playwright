from playwright.sync_api import sync_playwright

def test_actions():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        username = page.locator("#username")
        password = page.locator("#password")

        username.fill("Anzar")
        password.fill("StrongPassword")

        page.wait_for_timeout(1000)

        username.fill("")
        password.fill("")

        page.wait_for_timeout(1000)

        username.fill("Anzar")
        password.fill("StrongPassword")

        page.wait_for_timeout(1000)

        username.focus()

        page.keyboard.press("Control+A")

        page.keyboard.press("Backspace")

        username.fill("Anzar")

        page.keyboard.press("Tab")

        page.keyboard.type("StrongPassword")

        page.keyboard.press("Enter")

        page.wait_for_timeout(3000)

        browser.close()


def test_checkbox():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/checkboxes")

        checkbox1 = page.locator("#checkbox1")
        checkbox2 = page.locator("#checkbox2")

        checkbox1.check()

        page.wait_for_timeout(1000)

        checkbox2.uncheck()

        page.wait_for_timeout(2000)

        browser.close()


def test_dropdown():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/dropdown")

        dropdown = page.locator("#dropdown")

        dropdown.select_option("1")

        page.wait_for_timeout(1000)

        dropdown.select_option("2")

        page.wait_for_timeout(2000)

        browser.close()


def test_hover():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://playwright.dev")

        page.get_by_text("Docs").hover()

        page.wait_for_timeout(3000)

        browser.close()


def test_drag_drop():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/drag-and-drop")

        page.drag_and_drop("#column-a", "#column-b")

        page.wait_for_timeout(3000)

        browser.close()