from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


def _slug(product_name: str) -> str:
    return product_name.lower().replace(" ", "-")


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEM_PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    CART_LINK = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    SORT_DROPDOWN = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.CSS_SELECTOR, '[data-test="logout-sidebar-link"]')

    def title_text(self) -> str:
        return self.text(self.TITLE)

    def product_names(self) -> list[str]:
        return self.texts(self.ITEM_NAMES)

    def prices(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.texts(self.ITEM_PRICES)]

    def add_to_cart(self, product_name: str):
        self.click((By.CSS_SELECTOR, f'[data-test="add-to-cart-{_slug(product_name)}"]'))

    def remove_from_cart(self, product_name: str):
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{_slug(product_name)}"]'))

    def sort_by(self, option_value: str):
        """option_value: az, za, lohi, hilo"""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)

    def cart_count(self) -> str:
        return self.text(self.CART_BADGE)

    def cart_is_empty(self) -> bool:
        return self.is_absent(self.CART_BADGE)

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
