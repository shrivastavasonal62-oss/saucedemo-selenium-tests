# SauceDemo UI Test Automation (Python + Selenium)

![UI Tests](https://github.com/shrivastavasonal62-oss/saucedemo-selenium-tests/actions/workflows/tests.yml/badge.svg)

End-to-end UI tests for the public demo shop [saucedemo.com](https://www.saucedemo.com),
built with **Python, pytest and Selenium WebDriver**, and run automatically in **GitHub Actions**.

## What is covered

| Area | Scenarios |
|------|-----------|
| Login | valid login, locked-out user, wrong password, missing username, missing password, logout, direct access without login |
| Inventory | 6 products shown, sort by price (low-high, high-low) |
| Cart | add one / two items, badge count, remove item, item appears in cart |
| Checkout | full purchase flow, missing first name validation |

## Tech and design choices

- **Selenium 4 + pytest**: Selenium Manager downloads the right browser driver automatically.
- **Page Object Model** (`pages/`): selectors live in one place, tests read like plain steps.
- **BasePage with explicit waits** (`WebDriverWait`): no `time.sleep()` calls, which reduces flaky tests.
- **Fixtures** (`tests/conftest.py`): driver setup/teardown, and `inventory_page` logs in before each test.
- **Stable locators**: uses the site's `data-test` attributes, not fragile XPath chains.
- **Parametrized tests** for the login error cases.
- **Failure evidence**: a screenshot and page source are saved to `test-results/` when a test fails.
- **Cross-browser**: Chrome and Firefox via `--browser`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                           # Chrome, with a visible window
pytest --headless                # no window
pytest --browser firefox         # Firefox
pytest -m smoke                  # only smoke tests
pytest --html=report.html --self-contained-html   # HTML report
```

Requires Chrome or Firefox installed on your machine.

## CI pipeline

`.github/workflows/tests.yml` runs on every push, pull request, nightly, and on demand.
It runs the suite on **Chrome and Firefox** in parallel (headless) and uploads an HTML report
plus failure screenshots as build artifacts.

## Project structure

```
pages/        page objects (base, login, inventory, cart, checkout)
tests/        test files and fixtures
data.py       test data
pytest.ini    pytest settings
.github/      CI workflow
```
