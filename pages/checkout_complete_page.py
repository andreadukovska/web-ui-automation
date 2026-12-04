from playwright.sync_api import Page


class CheckoutCompletePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.confirmation = page.locator('[data-test="complete-header"]')
