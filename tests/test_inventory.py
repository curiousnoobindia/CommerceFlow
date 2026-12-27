from playwright.sync_api import Page , expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_verify_inventory_visibility(page : Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()


def test_product_count(page : Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory_page.product_list).to_have_count(6)
    

def test_add_to_cart_buttons(page : Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    for button in inventory_page.add_to_cart_button.all():
        expect(button).to_be_visible()
    expect(inventory_page.add_to_cart_button).to_have_count(6)

def test_backpack_price(page : Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    card = inventory_page.product_list.filter(has_text="Sauce Labs Backpack")
    expect(card).to_have_count(1)
    expect(card.locator(".inventory_item_price")).to_have_text("$29.99")


