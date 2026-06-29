from playwright.sync_api import sync_playwright, expect

def test_checkboxes():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/checkboxes")

        checkbox1 = page.locator("#checkbox1")
        checkbox2 = page.locator("#checkbox2")

        checkbox1.check()
        expect(checkbox1).to_be_checked()

        page.wait_for_timeout(1000)

        checkbox2.uncheck()

        expect(checkbox2).not_to_be_checked()

        page.wait_for_timeout(2000)

        browser.close()


def test_dropdown():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://practice.expandtesting.com/dropdown")

        dropdown = page.locator("#dropdown")

        dropdown.select_option(value="1")

        page.wait_for_timeout(1000)

        dropdown.select_option(label="Option 2")

        page.wait_for_timeout(1000)

        dropdown.select_option(index=1)

        page.wait_for_timeout(2000)

        browser.close()


def test_radio_buttons():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://demoqa.com/radio-button")

        yes_radio = page.locator("label[for='yesRadio']")

        yes_radio.click()

        result = page.locator(".text-success")

        expect(result).to_have_text("Yes")

        page.wait_for_timeout(3000)

        browser.close()