from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, '[data-test="checkout"]')

    def item_names(self) -> list[str]:
        return self.texts(self.ITEM_NAMES)

    def start_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
