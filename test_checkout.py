import pytest

BACKPACK = "Sauce Labs Backpack"


@pytest.mark.smoke
def test_complete_checkout(inventory_page, cart_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    cart_page.start_checkout()
    checkout_page.fill_details("Test", "User", "110001")
    checkout_page.finish()
    assert checkout_page.complete_text() == "Thank you for your order!"


def test_checkout_requires_first_name(inventory_page, cart_page, checkout_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    cart_page.start_checkout()
    checkout_page.fill_details("", "User", "110001")
    assert "First Name is required" in checkout_page.error_text()
