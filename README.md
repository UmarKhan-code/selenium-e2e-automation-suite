![Tests](https://github.com/UmarKhan-code/selenium-e2e-automation-suite/actions/workflows/tests.yml/badge.svg)
 # Sauce Demo Login & Cart Automation (Python + Selenium)

A Selenium WebDriver script in Python that automates a basic user flow on [Sauce Demo](https://www.saucedemo.com), a public practice e-commerce site: log in, verify the landing page, add a product to the cart, and confirm the cart updates.

## What the script does
## Execution Proof
![Test Execution Screenshot](test_passed.png)

1. Opens Sauce Demo and logs in as `standard_user`.
2. Waits for the products page and asserts that its title is "Products".
3. Adds "Sauce Labs Backpack" to the cart.
4. Asserts that the cart badge shows `1`.
5. Saves a screenshot (`test_passed.png`) as evidence and closes the browser.

If any assertion fails, the script raises an `AssertionError` that shows the expected and actual values. The browser is always closed in a `finally` block.

## Concepts demonstrated
- **Explicit waits:** `WebDriverWait` with `expected_conditions` waits for elements to be visible instead of using fixed `time.sleep()` pauses.
- **Locator strategies:** `By.ID` and `By.CLASS_NAME`.
- **Assertions:** validates the login result and cart state, with readable failure messages.
- **Cleanup:** `try/finally` makes sure the browser closes even when a test fails.

## Tech stack
- Python 3.8+
- Selenium 4 (Selenium Manager downloads the matching ChromeDriver automatically)
- Google Chrome

## Setup and run
```bash
git clone <your-repo-url>
cd <your-repo-name>
pip install -r requirements.txt
python demo_e2e_checkout.py
```
Selenium Manager needs an internet connection the first time it fetches the driver.

## Project structure
```
.
├── test_automation_demo.py   # Selenium script
├── .github/workflows/tests.yml
├── tests/
│   ├── conftest.py
│   └── test_saucedemo.py
├── requirements.txt          # selenium pytest
├── test_passed.png           # sample screenshot (generated on success)
└── README.md
```
## CI
Tests run automatically on every push using GitHub Actions in headless Chrome.
## Possible next steps
- Convert the script to `pytest` with separate tests for login, failed login and cart behavior
- Refactor into the Page Object Model
- Run in headless mode inside a GitHub Actions workflow
- Run on a cloud grid for cross-browser testing

