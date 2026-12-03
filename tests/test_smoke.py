from playwright.sync_api import Page, expect


def test_saucedemo_login_page_loads(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")

    expect(page).to_have_title("Swag Labs")
    expect(page.get_by_placeholder("Username", exact=True)).to_be_visible()
    expect(page.get_by_placeholder("Password", exact=True)).to_be_visible()
    expect(page.get_by_role("button", name="Login", exact=True)).to_be_visible()
