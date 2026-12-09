import re
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data import PASSWORD, STANDARD_USER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

RESULTS_DIR = Path("test-results")


def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome", choices=["chrome", "firefox"])
    parser.addoption("--headless", action="store_true", default=False,
                     help="run the browser without a window (used in CI)")
    parser.addoption("--base-url", default="https://www.saucedemo.com")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Remember each test's result so the driver fixture knows if it failed."""
    outcome = yield
    setattr(item, f"rep_{call.when}", outcome.get_result())


@pytest.fixture(scope="session")
def base_url(request) -> str:
    return request.config.getoption("--base-url")


def _build_driver(browser: str, headless: bool):
    if browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        # stop Chrome's "change your password" popup from covering the page
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920, 1080)
    return driver


@pytest.fixture
def driver(request):
    driver = _build_driver(
        request.config.getoption("--browser"),
        request.config.getoption("--headless"),
    )
    yield driver

    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    if failed:
        RESULTS_DIR.mkdir(exist_ok=True)
        name = re.sub(r"[^\w\-]+", "_", request.node.name)
        driver.save_screenshot(str(RESULTS_DIR / f"{name}.png"))
        (RESULTS_DIR / f"{name}.html").write_text(driver.page_source, encoding="utf-8")
    driver.quit()


@pytest.fixture
def login_page(driver, base_url) -> LoginPage:
    return LoginPage(driver, base_url)


@pytest.fixture
def inventory_page(driver, base_url, login_page) -> InventoryPage:
    """Inventory page object, with a standard user already logged in."""
    login_page.load()
    login_page.login(STANDARD_USER, PASSWORD)
    return InventoryPage(driver, base_url)


@pytest.fixture
def cart_page(driver, base_url) -> CartPage:
    return CartPage(driver, base_url)


@pytest.fixture
def checkout_page(driver, base_url) -> CheckoutPage:
    return CheckoutPage(driver, base_url)
