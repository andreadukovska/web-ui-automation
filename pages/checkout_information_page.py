from playwright.sync_api import Page


class CheckoutInformationPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name = page.get_by_placeholder("First Name", exact=True)
        self.last_name = page.get_by_placeholder("Last Name", exact=True)
        self.postal_code = page.get_by_placeholder("Zip/Postal Code", exact=True)
        self.error_message = page.locator('[data-test="error"]')

    def submit(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.page.get_by_role("button", name="Continue", exact=True).click()

    def cancel(self) -> None:
        self.page.get_by_role("button", name="Cancel", exact=True).click()
