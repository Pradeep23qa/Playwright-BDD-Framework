class inventory_page:
    def __init__(self, page):
        self.page = page
        self.bike_light = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.fleece_jacket = page.locator('[data-test="add-to-cart-sauce-labs-fleece-jacket"]')
        self.product_count = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_icon = page.locator('.shopping_cart_link')

    def add_products(self):
        self.bike_light.click()
        self.fleece_jacket.click()

    def click_cart(self):
        self.cart_icon.click()