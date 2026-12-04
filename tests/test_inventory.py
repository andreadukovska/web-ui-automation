from decimal import Decimal

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.inventory

BACKPACK = "Sauce Labs Backpack"


def test_inventory_displays_products(authenticated_inventory: InventoryPage) -> None:
    expect(authenticated_inventory.inventory_list).to_be_visible()
    expect(
        authenticated_inventory.product(BACKPACK).get_by_text(BACKPACK, exact=True)
    ).to_be_visible()


@pytest.mark.parametrize(
    ("option", "reverse"),
    [
        pytest.param("az", False, id="name-a-to-z"),
        pytest.param("za", True, id="name-z-to-a"),
    ],
)
def test_inventory_sorts_by_name(
    authenticated_inventory: InventoryPage, option: str, reverse: bool
) -> None:
    names = authenticated_inventory.product_names
    expect(names.first).to_be_visible()
    original_names = names.all_text_contents()

    if option == "az":
        # A–Z is the default. Start from Z–A to exercise a change.
        authenticated_inventory.sort_by("za")
        expect(names).to_have_text(sorted(original_names, key=str.casefold, reverse=True))

    authenticated_inventory.sort_by(option)

    expect(names).to_have_text(sorted(original_names, key=str.casefold, reverse=reverse))


@pytest.mark.parametrize(
    ("option", "reverse"),
    [
        pytest.param("lohi", False, id="price-low-to-high"),
        pytest.param("hilo", True, id="price-high-to-low"),
    ],
)
def test_inventory_sorts_by_price(
    authenticated_inventory: InventoryPage, option: str, reverse: bool
) -> None:
    prices = authenticated_inventory.product_prices
    expect(prices.first).to_be_visible()
    original_prices = prices.all_text_contents()
    expected_prices = sorted(
        original_prices, key=lambda price: Decimal(price.removeprefix("$")), reverse=reverse
    )

    authenticated_inventory.sort_by(option)

    expect(prices).to_have_text(expected_prices)
