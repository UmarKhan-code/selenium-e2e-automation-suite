# Sauce Demo Test Automation (Python + Selenium + pytest)

[![Selenium tests](https://github.com/UmarKhan-code/selenium-e2e-automation-suite/actions/workflows/tests.yml/badge.svg)](https://github.com/UmarKhan-code/selenium-e2e-automation-suite/actions/workflows/tests.yml)

Automated UI tests for [Sauce Demo](https://www.saucedemo.com), a public practice e-commerce site. Built with Python, Selenium WebDriver and pytest, run automatically on every push with GitHub Actions, and run across multiple browsers on BrowserStack.

## What is tested
| Test | What it checks |
|---|---|
| `test_successful_login` | Logging in as `standard_user` lands on the Products page |
| `test_failed_login_shows_error` | A wrong password shows the expected error message |
| `test_add_to_cart` | Adding a product updates the cart badge to `1` |

## Sample run
Screenshot captured by the original standalone script (`demo_e2e_checkout.py`) after a successful login and add-to-cart on Sauce Demo:

![Sample test run screenshot](test_passed.png)

## Concepts demonstrated
- **Explicit waits:** `WebDriverWait` with `expected_conditions` waits for elements to be ready instead of using fixed `time.sleep()` pauses.
- **Locator strategies:** `By.ID`, `By.CLASS_NAME` and `By.CSS_SELECTOR`.
- **pytest fixtures:** a `driver` fixture in `conftest.py` starts a fresh Chrome for each test and always closes it afterwards.
- **Assertions:** each test checks a concrete page state, with readable failure messages.
- **Headless mode:** setting `HEADLESS=true` runs Chrome without a window, which is how the tests run in CI.

## Tech stack
- Python 3.8+ (CI runs on 3.11)
- Selenium 4 (Selenium Manager downloads the matching ChromeDriver automatically)
- pytest
- GitHub Actions
- BrowserStack Automate

## Setup and run locally
```bash
git clone https://github.com/UmarKhan-code/selenium-e2e-automation-suite.git
cd selenium-e2e-automation-suite
pip install -r requirements.txt
python -m pytest -v
```
Selenium Manager needs an internet connection the first time it fetches the driver. To run without opening a browser window, set `HEADLESS=true` first (for example `HEADLESS=true python -m pytest -v` in Git Bash).

## Continuous integration
Tests run automatically on every push and pull request using GitHub Actions, in headless Chrome on an Ubuntu runner. The workflow is defined in `.github/workflows/tests.yml`. The badge at the top shows the status of the latest run.

## Cross-browser testing on BrowserStack
The same tests also run on BrowserStack's cloud browsers. The browser and OS combinations are defined in `browserstack.yml`: Chrome and Edge on Windows, and Chrome on macOS. Credentials are read from environment variables and are never stored in the repo.

```bash
pip install browserstack-sdk

# Git Bash / macOS / Linux
export BROWSERSTACK_USERNAME="your_username"
export BROWSERSTACK_ACCESS_KEY="your_access_key"

# Windows PowerShell
# $env:BROWSERSTACK_USERNAME="your_username"
# $env:BROWSERSTACK_ACCESS_KEY="your_access_key"

browserstack-sdk pytest -v -s tests/
```

Result of a run across the three platforms:

![BrowserStack build report](docs/Browserstack_Builds_ss.PNG)

## Debugging note
My first CI runs failed even though the tests passed on my laptop. The log showed that pytest was importing an old practice script (then named `test_e2e_checkout.py`) because its name started with `test_`, and that script launched Chrome as soon as it was loaded, which fails on a runner with no display. Renaming it to `demo_e2e_checkout.py` fixed it, and the run has passed since.

## Project structure
```
.
├── .github/workflows/tests.yml   # CI workflow
├── tests/
│   ├── conftest.py               # driver fixture
│   └── test_saucedemo.py         # pytest tests
├── docs/browserstack-build.png   # BrowserStack run screenshot
├── browserstack.yml              # BrowserStack platforms
├── demo_e2e_checkout.py          # original standalone script
├── requirements.txt
├── test_passed.png               # sample screenshot from the original script
├── LICENSE
└── README.md
```

## Possible next steps
- Refactor the tests into the Page Object Model
- Run the BrowserStack tests from GitHub Actions as well
- Add more scenarios (checkout, sorting, removing items from the cart)
