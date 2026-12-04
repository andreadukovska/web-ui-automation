from playwright.sync_api import Page

from pages.checkout_information_page import CheckoutInformationPage


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.items = page.locator('[data-test="cart-list"] [data-test="inventory-item"]')
        self.product_names = self.items.locator('[data-test="inventory-item-name"]')
        self.product_prices = self.items.locator('[data-test="inventory-item-price"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    def remove_product(self, name: str) -> None:
        item = self.items.filter(has=self.page.get_by_text(name, exact=True))
        item.get_by_role("button", name="Remove", exact=True).click()

    def start_checkout(self) -> CheckoutInformationPage:
        self.page.get_by_role("button", name="Checkout", exact=True).click()
        return CheckoutInformationPage(self.page)
