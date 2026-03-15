class LoginPage:

    def __init__(self, page):
        self.page = page

    username = "#username"
    password = "#password"
    login_btn = "button[type=submit]"

    def open(self, url):
        self.page.goto(url)

    def login(self, user, pwd):

        self.page.fill(self.username, user)
        self.page.fill(self.password, pwd)
        self.page.click(self.login_btn)