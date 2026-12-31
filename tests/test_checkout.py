from playwright.sync_api import Page , expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage , CheckoutOverviewPage

def test_input_checkout_info(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    checkout_page.first_name_input.fill("John")
    checkout_page.last_name_input.fill("Doe")
    checkout_page.postal_code_input.fill("12345")
    expect(checkout_page.first_name_input).to_have_value("John")
    expect(checkout_page.last_name_input).to_have_value("Doe")
    expect(checkout_page.postal_code_input).to_have_value("12345")

def test_empty_checkout_info(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    checkout_page.first_name_input.fill("")
    checkout_page.last_name_input.fill("")
    checkout_page.postal_code_input.fill("")
    checkout_page.continue_button.click()
    expect(checkout_page.first_name_input).to_have_value("")
    expect(checkout_page.last_name_input).to_have_value("")
    expect(checkout_page.postal_code_input).to_have_value("")
    expect(checkout_page.error_message).to_have_text("Error: First Name is required")

def test_empty_first_name(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    checkout_page.first_name_input.fill("")
    checkout_page.last_name_input.fill("Doe")
    checkout_page.postal_code_input.fill("12345")
    checkout_page.continue_button.click()
    expect(checkout_page.first_name_input).to_have_value("")
    expect(checkout_page.last_name_input).to_have_value("Doe")
    expect(checkout_page.postal_code_input).to_have_value("12345")
    expect(checkout_page.error_message).to_have_text("Error: First Name is required")

def test_empty_last_name(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    checkout_page.first_name_input.fill("John")
    checkout_page.last_name_input.fill("")
    checkout_page.postal_code_input.fill("12345")
    checkout_page.continue_button.click()
    expect(checkout_page.first_name_input).to_have_value("John")
    expect(checkout_page.last_name_input).to_have_value("")
    expect(checkout_page.postal_code_input).to_have_value("12345")
    expect(checkout_page.error_message).to_have_text("Error: Last Name is required")

def test_empty_postal_code(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    checkout_page.first_name_input.fill("John")
    checkout_page.last_name_input.fill("Doe")
    checkout_page.postal_code_input.fill("")
    checkout_page.continue_button.click()
    expect(checkout_page.first_name_input).to_have_value("John")
    expect(checkout_page.last_name_input).to_have_value("Doe")
    expect(checkout_page.postal_code_input).to_have_value("")
    expect(checkout_page.error_message).to_have_text("Error: Postal Code is required")

def test_checkout_buttons(logged_in_standard_user):
    checkout_page = CheckoutPage(logged_in_standard_user)
    checkout_page.open()
    expect(checkout_page.continue_button).to_be_visible()
    expect(checkout_page.cancel_button).to_be_visible()

def test_checkout_overview_buttons(logged_in_standard_user):
    checkout_overview_page = CheckoutOverviewPage(logged_in_standard_user)
    checkout_overview_page.open()
    expect(checkout_overview_page.finish_button).to_be_visible()
    expect(checkout_overview_page.cancel_button).to_be_visible()

def test_checkout_overview_visibility(logged_in_standard_user):
    checkout_overview_page = CheckoutOverviewPage(logged_in_standard_user)
    checkout_overview_page.open()
    expect(checkout_overview_page.checkout_overview).to_be_visible()

def test_checkout_overview_products(logged_in_standard_user):
    checkout_overview_page = CheckoutOverviewPage(logged_in_standard_user)
    inventory_page = InventoryPage(logged_in_standard_user)
    card = inventory_page.get_product_card("Sauce Labs Backpack")
    card2 = inventory_page.get_product_card("Sauce Labs Bike Light")
    add_button = card.locator("button.btn_inventory")
    add_button.click()
    add_button2 = card2.locator("button.btn_inventory")
    add_button2.click()
    checkout_overview_page.open()
    expect(checkout_overview_page.checkout_overview.locator(".cart_item")).to_have_count(2)

def test_checkout_overview_product_details(logged_in_standard_user):
    checkout_overview_page = CheckoutOverviewPage(logged_in_standard_user)
    inventory_page = InventoryPage(logged_in_standard_user)
    card = inventory_page.get_product_card("Sauce Labs Backpack")
    add_button = card.locator("button.btn_inventory")
    add_button.click()
    checkout_overview_page.open()
    product_name = checkout_overview_page.checkout_overview.locator(".inventory_item_name")
    product_price = checkout_overview_page.checkout_overview.locator(".inventory_item_price")
    expect(product_name).to_have_text("Sauce Labs Backpack")
    expect(product_price).to_have_text("$29.99")

def test_successful_checkout(logged_in_standard_user):
    checkout_overview_page = CheckoutOverviewPage(logged_in_standard_user)
    inventory_page = InventoryPage(logged_in_standard_user)
    card = inventory_page.get_product_card("Sauce Labs Backpack")
    add_button = card.locator("button.btn_inventory")
    add_button.click()
    checkout_overview_page.open()
    checkout_overview_page.finish_button.click()
    expect(checkout_overview_page.page.locator(".complete-header")).to_have_text("Thank you for your order!")