import pytest

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@pytest.mark.smoke
def test_inventory_shows_six_products(inventory_page):
    assert len(inventory_page.product_names()) == 6


def test_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.prices()
    assert prices == sorted(prices)


def test_sort_price_high_to_low(inventory_page):
    inventory_page.sort_by("hilo")
    prices = inventory_page.prices()
    assert prices == sorted(prices, reverse=True)


def test_add_one_item_updates_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.cart_count() == "1"


def test_add_two_items_updates_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.cart_count() == "2"


def test_remove_item_clears_badge(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_is_empty()


def test_cart_contains_added_item(inventory_page, cart_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    assert cart_page.item_names() == [BACKPACK]
