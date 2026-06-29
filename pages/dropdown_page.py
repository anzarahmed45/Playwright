class DropdownPage:

    def __init__(self, page):

        self.page = page

        self.dropdown = page.locator("#dropdown")

    def open(self):

        self.page.goto(
            "https://practice.expandtesting.com/dropdown"
        )

    def select_option1(self):

        self.dropdown.select_option(value="1")

    def select_option2(self):

        self.dropdown.select_option(value="2")