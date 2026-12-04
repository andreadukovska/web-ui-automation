import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.cart

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_add_one_product_to_cart(authenticated_inventory: InventoryPage) -> None:
    authenticated_inventory.add_product(BACKPACK)
    expect(authenticated_inventory.cart_badge).to_have_text("1")

    cart = authenticated_inventory.open_cart()

    expect(cart.items).to_have_count(1)
    expect(cart.product_names).to_have_text([BACKPACK])


def test_add_multiple_products_to_cart(authenticated_inventory: InventoryPage) -> None:
    authenticated_inventory.add_product(BACKPACK)
    authenticated_inventory.add_product(BIKE_LIGHT)
    expect(authenticated_inventory.cart_badge).to_have_text("2")

    cart = authenticated_inventory.open_cart()

    expect(cart.items).to_have_count(2)
    expect(cart.product_names).to_have_text([BACKPACK, BIKE_LIGHT])


def test_remove_product_from_inventory_updates_cart(
    authenticated_inventory: InventoryPage,
) -> None:
    authenticated_inventory.add_product(BACKPACK)
    authenticated_inventory.add_product(BIKE_LIGHT)

    authenticated_inventory.remove_product(BACKPACK)
    expect(authenticated_inventory.cart_badge).to_have_text("1")
    cart = authenticated_inventory.open_cart()

    expect(cart.items).to_have_count(1)
    expect(cart.product_names).to_have_text([BIKE_LIGHT])


def test_remove_product_from_cart(authenticated_inventory: InventoryPage) -> None:
    authenticated_inventory.add_product(BACKPACK)
    cart = authenticated_inventory.open_cart()
    expect(cart.product_names).to_have_text([BACKPACK])

    cart.remove_product(BACKPACK)

    expect(cart.items).to_have_count(0)
    expect(cart.cart_badge).to_be_hidden()
