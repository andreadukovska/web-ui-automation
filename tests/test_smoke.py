import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage

pytestmark = pytest.mark.smoke


def test_saucedemo_login_page_loads(login_page: LoginPage) -> None:
    login_page.open()

    expect(login_page.page).to_have_title("Swag Labs")
    expect(login_page.username_field).to_be_visible()
    expect(login_page.password_field).to_be_visible()
    expect(login_page.login_button).to_be_visible()
