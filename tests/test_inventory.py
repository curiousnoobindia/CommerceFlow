import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage

def test_verify_inventory_visibility(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    expect(inventory_page.inventory_list).to_be_visible()


def test_product_count(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    expect(inventory_page.product_list).to_have_count(6)
    

def test_add_to_cart_buttons(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    for button in inventory_page.add_to_cart_button.all():
        expect(button).to_be_visible()
    expect(inventory_page.add_to_cart_button).to_have_count(6)


@pytest.mark.parametrize("product_name, description, price", [
    ("Sauce Labs Backpack", "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.", "$29.99"),
    ("Sauce Labs Bike Light", "A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included.", "$9.99"),
    ("Sauce Labs Bolt T-Shirt", "Get your testing superhero on with the Sauce Labs bolt T-shirt. From American Apparel, 100% ringspun combed cotton, heather gray with red bolt.", "$15.99"),
    ("Sauce Labs Fleece Jacket", "It's not every day that you come across a midweight quarter-zip fleece jacket capable of handling everything from a relaxing day outdoors to a busy day at the office.", "$49.99"),
    ("Sauce Labs Onesie", "Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel.", "$7.99"),
    ("Test.allTheThings() T-Shirt (Red)", "This classic Sauce Labs t-shirt is perfect to wear when cozying up to your keyboard to automate a few tests. Super-soft and comfy ringspun combed cotton.", "$15.99")
])
def test_inventory_product_details(logged_in_standard_user, product_name, description, price):
    inventory_page = InventoryPage(logged_in_standard_user)
    card = inventory_page.product_list.filter(has_text=product_name)
    expect(card).to_have_count(1)
    expect(inventory_page.get_product_name(product_name)).to_have_text(product_name)
    expect(inventory_page.get_product_description(product_name)).to_have_text(description)
    expect(inventory_page.get_product_price(product_name)).to_have_text(price)

# Inventory Sorting Tests


def test_sort_a2b(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    inventory_page.sort_a2b()
    assert inventory_page.verify_sort_a2b() == True


def test_sort_b2a(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    inventory_page.sort_b2a()
    assert inventory_page.verify_sort_b2a() == True


def test_sort_low2high(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    inventory_page.sort_low2high()
    assert inventory_page.verify_sort_low2high() == True


def test_sort_high2low(logged_in_standard_user):
    inventory_page = InventoryPage(logged_in_standard_user)
    inventory_page.sort_high2low()
    assert inventory_page.verify_sort_high2low() == True


