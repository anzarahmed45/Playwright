class HomePage:

    def __init__(self, page):

        self.page = page

    def open(self):

        self.page.goto("https://practice.expandtesting.com")

    def get_title(self):

        return self.page.title()