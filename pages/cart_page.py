from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_list = page.locator(".cart_list")
        self.cart_item = page.locator(".cart_item")
        self.remove_button = page.locator("button.cart_button")

    def open(self):
        self.page.goto("https://www.saucedemo.com/cart.html")

    