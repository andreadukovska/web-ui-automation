from playwright.sync_api import Page

from config import BASE_URL


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_field = page.get_by_placeholder("Username", exact=True)
        self.password_field = page.get_by_placeholder("Password", exact=True)
        self.login_button = page.get_by_role("button", name="Login", exact=True)
        self.error_message = page.locator('[data-test="error"]')

    def open(self) -> None:
        self.page.goto(BASE_URL)

    def login(self, username: str, password: str) -> None:
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()
