from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.inventory_list = page.locator('[data-test="inventory-list"]')
