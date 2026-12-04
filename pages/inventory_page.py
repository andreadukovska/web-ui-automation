from playwright.sync_api import Locator, Page

from pages.cart_page import CartPage


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.inventory_list = page.locator('[data-test="inventory-list"]')
        self.products = self.inventory_list.locator('[data-test="inventory-item"]')
        self.product_names = self.products.locator('[data-test="inventory-item-name"]')
        self.product_prices = self.products.locator('[data-test="inventory-item-price"]')
        self.sort_menu = page.locator('[data-test="product-sort-container"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = self.cart_link.locator('[data-test="shopping-cart-badge"]')

    def product(self, name: str) -> Locator:
        return self.products.filter(
            has=self.page.get_by_text(name, exact=True),
        )

    def sort_by(self, option: str) -> None:
        self.sort_menu.select_option(value=option)

    def add_product(self, name: str) -> None:
        self.product(name).get_by_role("button", name="Add to cart", exact=True).click()

    def remove_product(self, name: str) -> None:
        self.product(name).get_by_role("button", name="Remove", exact=True).click()

    def open_cart(self) -> CartPage:
        self.cart_link.click()
        return CartPage(self.page)
