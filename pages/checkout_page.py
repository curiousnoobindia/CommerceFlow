from playwright.sync_api import Page , expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_info_form = page.locator(".checkout_info")
        self.first_name_input = page.locator("#first-name")
        self.last_name_input = page.locator("#last-name")
        self.postal_code_input = page.locator("#postal-code")
        self.continue_button = page.locator("input.btn_primary.cart_button")
        self.cancel_button = page.locator("button.cart_cancel_link")
        self.error_message = page.locator('[data-test="error-button"]')

    def open(self):
        self.page.goto("https://www.saucedemo.com/checkout-step-one.html")

class CheckoutOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_overview = page.locator(".checkout_summary_container")
        self.finish_button = page.locator("button.btn_action.cart_button")
        self.cancel_button = page.locator("button.cart_cancel_link")

    def open(self):
        self.page.goto("https://www.saucedemo.com/checkout-step-two.html")  