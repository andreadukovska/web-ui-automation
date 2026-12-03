from playwright.sync_api import Page

from config import BASE_URL


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_field = page.get_by_placeholder("Username", exact=True)
        self.password_field = page.get_by_placeholder("Password", exact=True)
        self.login_button = page.get_by_role("button", name="Login", exact=True)

    def open(self) -> None:
        self.page.goto(BASE_URL)
