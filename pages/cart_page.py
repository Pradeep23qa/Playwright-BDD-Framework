class Checkout_page:
    def __init__(self, page):
        self.page = page
        self.cart_checkout = page.locator("#checkout")
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.zip_code = page.locator("#postal-code")
        self.info_continue = page.locator("#continue")
        self.finish_button = page.locator('[data-test="finish"]')
        self.success_message = page.locator('[data-test="complete-header"]')
        self.checkout_info_page = page.locator('[data-test="title"]')
        self.checkout_overview_page = page.locator('[data-test="title"]')

    def checkout(self):
        self.cart_checkout.click()

    def checkout_details(self, firstname, lastname, zipcode):
        self.first_name.fill(firstname)
        self.last_name.fill(lastname)
        self.zip_code.fill(zipcode)
        self.info_continue.click()

    def final_step(self):
        self.finish_button.click()