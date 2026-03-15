from pages.login_page import LoginPage


class LoginActions:

    def __init__(self, page):
        self.page = page
        self.login_page = LoginPage(page)

    def open_login(self, url):

        self.login_page.open(url)

    def login_with_user(self, username, password):

        self.login_page.login(username, password)