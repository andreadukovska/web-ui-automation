import pytest
from playwright.sync_api import Page

from config import DEMO_PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def authenticated_inventory(login_page: LoginPage) -> InventoryPage:
    login_page.open()
    login_page.login(STANDARD_USER, DEMO_PASSWORD)
    return InventoryPage(login_page.page)
