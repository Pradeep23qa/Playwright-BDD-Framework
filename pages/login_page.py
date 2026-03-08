class Login_page:
    def __init__(self, page):
        self.page = page
        self.error = page.locator('[data-test="error-button"]')

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)

    def click_login(self):
        self.page.click("#login-button")