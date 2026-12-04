import pytest
from playwright.sync_api import expect

from config import BASE_URL, DEMO_PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.authentication

INVALID_CREDENTIALS = "Epic sadface: Username and password do not match any user in this service"
USERNAME_REQUIRED = "Epic sadface: Username is required"


def test_standard_user_can_log_in(login_page: LoginPage) -> None:
    login_page.open()
    login_page.login(STANDARD_USER, DEMO_PASSWORD)

    inventory_page = InventoryPage(login_page.page)
    expect(login_page.page).to_have_url(f"{BASE_URL}inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()


@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        pytest.param("invalid_user", DEMO_PASSWORD, INVALID_CREDENTIALS, id="invalid-username"),
        pytest.param(STANDARD_USER, "invalid_password", INVALID_CREDENTIALS, id="invalid-password"),
        pytest.param(
            "locked_out_user",
            DEMO_PASSWORD,
            "Epic sadface: Sorry, this user has been locked out.",
            id="locked-out-user",
        ),
        pytest.param("", DEMO_PASSWORD, USERNAME_REQUIRED, id="empty-username"),
        pytest.param(
            STANDARD_USER,
            "",
            "Epic sadface: Password is required",
            id="empty-password",
        ),
        pytest.param("", "", USERNAME_REQUIRED, id="both-fields-empty"),
    ],
)
def test_login_rejects_invalid_input(
    login_page: LoginPage, username: str, password: str, expected_error: str
) -> None:
    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text(expected_error)
