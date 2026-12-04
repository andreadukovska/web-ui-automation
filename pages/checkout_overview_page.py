from playwright.sync_api import Page

from pages.checkout_complete_page import CheckoutCompletePage


class CheckoutOverviewPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.items = page.locator('[data-test="cart-list"] [data-test="inventory-item"]')
        self.product_names = self.items.locator('[data-test="inventory-item-name"]')
        self.product_prices = self.items.locator('[data-test="inventory-item-price"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')

    def finish(self) -> CheckoutCompletePage:
        self.page.get_by_role("button", name="Finish", exact=True).click()
        return CheckoutCompletePage(self.page)
