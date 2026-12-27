from playwright.sync_api import Page

class InventoryPage:

    def __init__(self, page:Page):
        self.inventory_list = page.locator(".inventory_list")
        self.product_list = page.locator(".inventory_item")
        self.product_name = page.locator(".inventory_item_name")
        self.product_description = page.locator(".inventory_item_desc")
        self.product_price = page.locator(".inventory_item_price")
        self.product_image = page.locator("img.inventory_item_img")
        self.add_to_cart_button = page.locator("button.btn.btn_primary.btn_small.btn_inventory")



            
