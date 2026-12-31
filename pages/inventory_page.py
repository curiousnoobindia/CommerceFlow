from playwright.sync_api import Page , expect

class InventoryPage:

    def __init__(self, page:Page):
        self.page = page
        self.inventory_list = page.locator(".inventory_list")
        self.product_list = page.locator(".inventory_item")
        self.product_name = page.locator(".inventory_item_name")
        self.product_description = page.locator(".inventory_item_desc")
        self.product_price = page.locator(".inventory_item_price")
        self.product_image = page.locator("img.inventory_item_img")
        self.add_to_cart_button = page.locator("button.btn.btn_primary.btn_small.btn_inventory")
        self.shopping_cart_btn = page.locator("a.shopping_cart_link")

    def get_product_card(self, product_name):
        return self.product_list.filter(has_text=product_name)

    def get_product_name(self, product_name):
            card = self.get_product_card(product_name)
            return card.locator(".inventory_item_name")

    def get_product_price(self, product_name):
        card = self.get_product_card(product_name)
        return card.locator(".inventory_item_price")

    def get_product_description(self, product_name):
        card = self.get_product_card(product_name)
        return card.locator(".inventory_item_desc")

#Sorting functionality
    def sort_a2b(self):
         self.page.locator(".product_sort_container").select_option("az")
         

    def sort_b2a(self):
        self.page.locator(".product_sort_container").select_option("za")
        

    def sort_low2high(self):
        self.page.locator(".product_sort_container").select_option("lohi")
        

    def sort_high2low(self):
        self.page.locator(".product_sort_container").select_option("hilo")

# Verify sorting functionality
    
    def verify_sort_a2b(self):
        product_names = self.product_name.all_text_contents()
        sorted_names = sorted(product_names)
        return product_names == sorted_names

    def verify_sort_b2a(self):
        product_names = self.product_name.all_text_contents()
        sorted_names = sorted(product_names, reverse=True)
        return product_names == sorted_names

    def verify_sort_low2high(self):
        product_prices = [float(price[1:]) for price in self.product_price.all_text_contents()]
        sorted_prices = sorted(product_prices)
        return product_prices == sorted_prices

    def verify_sort_high2low(self):
        product_prices = [float(price[1:]) for price in self.product_price.all_text_contents()]
        sorted_prices = sorted(product_prices, reverse=True)
        return product_prices == sorted_prices



            
