from playwright.sync_api import sync_playwright


def test_hover():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/hovers")

        image = page.locator(".figure").first

        image.hover()

        page.wait_for_timeout(3000)

        browser.close()


def test_keyboard_actions():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        username = page.locator("#username")

        username.click()

        page.keyboard.type("practice")

        page.keyboard.press("Tab")

        page.keyboard.type("SuperSecretPassword!")

        page.wait_for_timeout(2000)

        browser.close()


def test_keyboard_shortcuts():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/login")

        username = page.locator("#username")

        username.fill("Playwright")

        username.press("Control+A")

        username.press("Backspace")

        username.fill("Automation")

        page.wait_for_timeout(3000)

        browser.close()


def test_mouse_move():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com")

        page.mouse.move(300, 300)

        page.wait_for_timeout(2000)

        page.mouse.move(600, 300)

        page.wait_for_timeout(2000)

        browser.close()


