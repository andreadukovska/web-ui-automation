from decimal import Decimal, ROUND_HALF_UP

import pytest
from playwright.sync_api import expect

from config import BASE_URL
from pages.cart_page import CartPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.checkout

PRODUCTS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
FIRST_NAME = "Alex"
LAST_NAME = "Example"
POSTAL_CODE = "12345"
TAX_RATE = Decimal("0.08")  # SauceDemo applies a flat 8% to the subtotal.
CENT = Decimal("0.01")


@pytest.fixture
def filled_cart(authenticated_inventory: InventoryPage) -> CartPage:
    for product in PRODUCTS:
        authenticated_inventory.add_product(product)
    return authenticated_inventory.open_cart()


def open_overview(cart: CartPage) -> CheckoutOverviewPage:
    information = cart.start_checkout()
    information.submit(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    return CheckoutOverviewPage(cart.page)


@pytest.mark.e2e
def test_complete_order(filled_cart: CartPage) -> None:
    overview = open_overview(filled_cart)
    expect(overview.page).to_have_url(f"{BASE_URL}checkout-step-two.html")

    complete = overview.finish()

    expect(complete.page).to_have_url(f"{BASE_URL}checkout-complete.html")
    expect(complete.confirmation).to_be_visible()
    expect(complete.confirmation).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_error"),
    [
        pytest.param("", LAST_NAME, POSTAL_CODE, "First Name", id="missing-first-name"),
        pytest.param(FIRST_NAME, "", POSTAL_CODE, "Last Name", id="missing-last-name"),
        pytest.param(FIRST_NAME, LAST_NAME, "", "Postal Code", id="missing-postal-code"),
        pytest.param("", "", "", "First Name", id="all-fields-empty"),
    ],
)
def test_checkout_requires_customer_information(
    filled_cart: CartPage,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
) -> None:
    information = filled_cart.start_checkout()
    information.submit(first_name, last_name, postal_code)

    expect(information.page).to_have_url(f"{BASE_URL}checkout-step-one.html")
    expect(information.error_message).to_be_visible()
    expect(information.error_message).to_have_text(f"Error: {expected_error} is required")


def test_overview_preserves_products_and_prices(filled_cart: CartPage) -> None:
    expect(filled_cart.product_names).to_have_text(PRODUCTS)
    expect(filled_cart.product_prices).to_have_count(len(PRODUCTS))
    prices = filled_cart.product_prices.all_text_contents()

    overview = open_overview(filled_cart)

    expect(overview.product_names).to_have_text(PRODUCTS)
    expect(overview.product_prices).to_have_text(prices)


def test_overview_calculates_subtotal_tax_and_total(filled_cart: CartPage) -> None:
    expect(filled_cart.product_prices).to_have_count(len(PRODUCTS))
    prices = filled_cart.product_prices.all_text_contents()
    subtotal = sum(Decimal(price.removeprefix("$")) for price in prices)
    tax = (subtotal * TAX_RATE).quantize(CENT, rounding=ROUND_HALF_UP)
    total = subtotal + tax

    overview = open_overview(filled_cart)

    expect(overview.subtotal).to_have_text(f"Item total: ${subtotal:.2f}")
    expect(overview.tax).to_have_text(f"Tax: ${tax:.2f}")
    expect(overview.total).to_have_text(f"Total: ${total:.2f}")


def test_cancel_checkout_preserves_cart(filled_cart: CartPage) -> None:
    expect(filled_cart.product_names).to_have_text(PRODUCTS)
    expect(filled_cart.product_prices).to_have_count(len(PRODUCTS))
    prices = filled_cart.product_prices.all_text_contents()
    information = filled_cart.start_checkout()

    information.cancel()

    expect(filled_cart.page).to_have_url(f"{BASE_URL}cart.html")
    expect(filled_cart.product_names).to_have_text(PRODUCTS)
    expect(filled_cart.product_prices).to_have_text(prices)
    expect(filled_cart.cart_badge).to_have_text(str(len(PRODUCTS)))
