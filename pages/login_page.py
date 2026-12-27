from playwright.sync_api import Page

class  LoginPage:

    def __init__(self, page : Page):

        self.page = page

        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.loginbtn = page.locator("#login-button")
        self.errormsg = page.locator("[data-test='error']")

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username , password):
        self.username.fill(username)
        self.password.fill(password)
        self.loginbtn.click() 