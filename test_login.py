import pytest

from data import LOCKED_OUT_USER, PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_valid_login(login_page, driver, base_url):
    login_page.load()
    login_page.login(STANDARD_USER, PASSWORD)
    inventory = InventoryPage(driver, base_url)
    inventory.wait_for_url_contains("/inventory.html")
    assert inventory.title_text() == "Products"


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (LOCKED_OUT_USER, PASSWORD, "locked out"),
        (STANDARD_USER, "wrong_password", "do not match"),
        ("", PASSWORD, "Username is required"),
        (STANDARD_USER, "", "Password is required"),
    ],
    ids=["locked-out-user", "wrong-password", "missing-username", "missing-password"],
)
def test_invalid_login_shows_error(login_page, username, password, expected_error):
    login_page.load()
    login_page.login(username, password)
    assert expected_error in login_page.error_text()


def test_logout_returns_to_login_page(inventory_page, login_page):
    inventory_page.logout()
    assert login_page.is_loaded()


def test_inventory_is_blocked_without_login(login_page):
    login_page.open("/inventory.html")
    assert "only access" in login_page.error_text()
