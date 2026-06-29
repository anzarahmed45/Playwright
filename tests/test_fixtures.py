def test_home_page(page):

    page.goto("https://practice.expandtesting.com")

    print(page.title())

    page.wait_for_timeout(3000)



def test_login(page):

    page.goto("https://practice.expandtesting.com/login")

    page.locator("#username").fill("practice")

    page.locator("#password").fill("SuperSecretPassword!")

    page.get_by_role(
        "button",
        name="Login"
    ).click()

    page.wait_for_timeout(3000)



def test_home(page):

    page.goto("https://practice.expandtesting.com")

    page.wait_for_timeout(2000)


def test_login(page):

    page.goto("https://practice.expandtesting.com/login")

    page.wait_for_timeout(2000)


def test_checkbox(page):

    page.goto("https://practice.expandtesting.com/checkboxes")

    page.wait_for_timeout(2000)




