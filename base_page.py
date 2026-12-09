from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Common helpers. Every action uses an explicit wait, never time.sleep()."""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str = "/"):
        self.driver.get(self.base_url + path)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text: str):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text(self, locator) -> str:
        return self.find(locator).text

    def texts(self, locator) -> list[str]:
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        return [e.text for e in elements]

    def is_visible(self, locator) -> bool:
        try:
            self.find(locator)
            return True
        except Exception:
            return False

    def is_absent(self, locator) -> bool:
        return bool(self.wait.until(EC.invisibility_of_element_located(locator)))

    def wait_for_url_contains(self, fragment: str):
        self.wait.until(EC.url_contains(fragment))
