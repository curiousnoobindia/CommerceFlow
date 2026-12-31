from playwright.sync_api import Page , expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_cart_visibility(logged_in_standard_user):
    cart_page = CartPage(logged_in_standard_user)
    cart_page.open()
    expect(cart_page.cart_list).to_be_visible()
