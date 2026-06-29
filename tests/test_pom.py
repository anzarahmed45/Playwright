from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.dropdown_page import DropdownPage


def test_home(page):

    home = HomePage(page)

    home.open()

    print(home.get_title())


def test_login(page):

    login = LoginPage(page)

    login.open()

    login.login(
        "practice",
        "SuperSecretPassword!"
    )

    login.verify_login()

    page.wait_for_timeout(3000)


def test_dropdown(page):

    dropdown = DropdownPage(page)

    dropdown.open()

    dropdown.select_option1()

    page.wait_for_timeout(3000)

    dropdown.select_option2()

    page.wait_for_timeout(3000)