from playwright.sync_api import expect
import pytest
from pytest_bdd import given, scenarios, when, then

from pages.login_page import Login_page
from pages.inventory_page import inventory_page
from pages.cart_page import Checkout_page


scenarios("../features/login.feature")
scenarios("../features/inventory.feature")
scenarios("../features/cart.feature")


@pytest.fixture
def login_page(page):
    return Login_page(page)


@given("user is on login page")
def open_login_page(login_page):
    login_page.open()


@when("user enters valid credentials")
def valid_credentials(login_page):
    login_page.login("standard_user", "secret_sauce")


@when("user clicks on login button")
def click(login_page):
    login_page.click_login()


@then("user should see the inventory page")
def display_inventory(page):
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


@when("user enters invalid credentals")
def invalid_cred(login_page):
    login_page.login("dfsg", "ersty")


@then("error message should be displayed")
def error(login_page):
    expect(login_page.error).to_be_visible()


@pytest.fixture
def inventory_access(page):
    return inventory_page(page)


@when("user clicks on add to cart button")
def products_to_cart(inventory_access):
    inventory_access.add_products()


@then("user should see the number of items added to cart")
def cart_items_count(inventory_access):
    expect(inventory_access.product_count).to_have_text("2")


@when("user clicks on cart icon")
def click_cart_icon(inventory_access):
    inventory_access.click_cart()


@then("user should see the cart page")
def cartpage_visible(inventory_access):
    expect(inventory_access.page).to_have_url("https://www.saucedemo.com/cart.html")


@pytest.fixture
def checkout_cart(page):
    return Checkout_page(page)


@when("user click on checkout button")
def checkout_button(checkout_cart):
    checkout_cart.checkout()


@then("user should see the info page")
def info_page(checkout_cart):
    expect(checkout_cart.checkout_info_page).to_have_text("Checkout: Your Information")


@when("user adds the details and clicks on continue button")
def adding_details(checkout_cart):
    checkout_cart.checkout_details("Jay", "pradeep", "500072")


@then("user should see the checkout overview")
def overview_page(checkout_cart):
    expect(checkout_cart.checkout_overview_page).to_have_text("Checkout: Overview")


@when("user clicks on finish button")
def click_finish(checkout_cart):
    checkout_cart.final_step()


@then("user should see the confirmation message")
def confirmation_msg(checkout_cart):
    expect(checkout_cart.success_message).to_have_text("Thank you for your order!")