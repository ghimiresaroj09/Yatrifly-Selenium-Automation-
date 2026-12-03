# Selenium Framework Manual

## 1. Purpose and scope

This repository is a Python test-automation framework for the LDVERP procurement
management application. It uses Selenium WebDriver to drive a real browser and
pytest to discover, organize, and run tests.

The framework currently demonstrates the login workflow:

1. Open the configured staging URL.
2. Enter an email address and password.
3. Submit the login form.
4. Verify that the Dashboard is displayed.
5. Attach screenshots and logs to the test run.

The structure is intended to grow by adding page objects under `pages/` and test
modules under `tests/`, while reusing the utilities already provided.

## 2. Technology stack

- **Python**: 3.8 or newer is the documented minimum.
- **Selenium**: browser automation.
- **pytest**: test discovery, fixtures, markers, and assertions.
- **Selenium Manager**: Selenium 4.15.2 automatically resolves browser drivers.
- **Allure**: step-oriented test results and attachments.
- **pytest-html**: standalone HTML reports.
- **pytest-xdist**: parallel execution.
- **pytest-timeout**: protection against hanging tests.
- **python-dotenv**: loading local environment variables.
- **openpyxl**: reading Excel-based test data.
- **requests**: available for future HTTP/API helpers.

Exact pinned dependencies are in `requirements.txt`.

## 3. Repository layout

```text
Selenium Framework/
├── config/
│   ├── __init__.py
│   ├── config.py
│   └── credentials.py
├── pages/
│   ├── base_page.py
│   └── login_page.py
├── tests/
│   └── test_login.py
├── utilities/
│   ├── __init__.py
│   ├── action_utils.py
│   ├── assertion_helpers.py
│   ├── browser_utils.py
│   ├── driver_manager.py
│   ├── excel_utils.py
│   ├── logger.py
│   ├── performance_utils.py
│   ├── screenshot_utils.py
│   └── wait_utils.py
├── test_data/
├── screenshots/
├── logs/
├── reports/
├── allure-results/
├── assets/
├── drivers/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── report.html
└── manual.md
```

### Source and configuration files

| File | Responsibility |
|---|---|
| `conftest.py` | Loads `.env`, registers CLI options, creates the pytest `driver` fixture, configures retries, and captures screenshots when a test fails. |
| `pytest.ini` | Defines test discovery, strict markers, default verbosity, timeout, warning filters, and registered markers. |
| `requirements.txt` | Pinned Python package dependencies. |
| `.gitignore` | Excludes credentials, virtual environments, caches, logs, screenshots, and generated HTML output from Git. |
| `config/__init__.py` | Re-exports the main configuration classes for imports such as `from config import TestConfig`. |
| `config/config.py` | Defines environments, supported browsers, timeouts, paths, reporting, retry, logging, and performance settings. |
| `config/credentials.py` | Exposes `EMAIL` and `PASSWORD` read from environment variables. |

### Page objects

| File | Responsibility |
|---|---|
| `pages/base_page.py` | Shared page behavior, common LDVERP locators, navigation, element lookup, waits, actions, dropdown/date selection, file upload, and message helpers. |
| `pages/login_page.py` | Login-specific locators and the `login(email, password)` workflow. |

### Tests

| File | Responsibility |
|---|---|
| `tests/test_login.py` | Active valid-login test plus a skipped invalid-password regression test. Tests use Allure metadata and the `driver` fixture. |

### Utilities

| File | Responsibility |
|---|---|
| `utilities/driver_manager.py` | Creates Chrome, Firefox, or Edge drivers, applies browser options, configures waits/timeouts, and stores drivers in thread-local storage. |
| `utilities/wait_utils.py` | Explicit waits for visibility, presence, clickability, invisibility, URL, and title conditions. |
| `utilities/action_utils.py` | Click, double-click, right-click, keyboard, hover, drag-and-drop, and standard HTML select actions. |
| `utilities/browser_utils.py` | Navigation, title/URL lookup, refresh, history, scrolling, JavaScript execution, window sizing, and page-source helpers. |
| `utilities/assertion_helpers.py` | Reusable assertions for visibility, enabled state, text, URL, attributes, lists, and booleans. |
| `utilities/screenshot_utils.py` | Saves full-page or element screenshots and attaches them to Allure. |
| `utilities/logger.py` | Creates console and rotating-file loggers using the configured level and format. |
| `utilities/excel_utils.py` | Reads a worksheet into a list of dictionaries using the first row as headers. |
| `utilities/performance_utils.py` | Measures function/block duration and logs warnings for slow operations. |

### Runtime and generated directories

- `test_data/`: intended location for Excel, JSON, or other test data. It is
  currently empty.
- `screenshots/`: generated PNG screenshots, including successful-login and
  failure captures.
- `logs/`: generated `selenium_tests.log`; the logger rotates after 5 MB and
  retains three backups.
- `allure-results/`: JSON and attachment files generated by `pytest --alluredir`.
- `report.html`: an existing pytest-html report at the repository root.
- `reports/`: reserved for future report output; it is currently empty.
- `assets/style.css`: pytest-html styling used by generated HTML reports.
- `drivers/`: checked-in browser driver executables. Normal execution uses
  Selenium Manager, so these binaries are not normally required.
- `venv/`: local Python virtual environment. It is ignored by Git and should
  not be committed or copied between machines.
- `.pytest_cache/`, `__pycache__/`: local pytest/Python caches.

Do not commit `.env`, credentials, generated logs, screenshots, reports, or
browser binaries unless the project explicitly changes its artifact policy.

## 4. Configuration and environment variables

### Application environments

`config/config.py` defines:

- `Environment.DEV`: placeholder development URL.
- `Environment.STAGING`: `https://staging.ldverp.com/`, the current default.
- `Environment.PROD`: placeholder production URL.

`TestConfig.BASE_URL` currently points to the staging URL. To change the
environment, update this setting or introduce an environment-driven selection
before running tests.

### Browser settings

`BrowserConfig` contains:

- implicit wait: 5 seconds;
- explicit wait default: 10 seconds;
- page-load timeout: 20 seconds;
- default browser: Chrome;
- window maximization enabled;
- browser-specific options for Chrome, Firefox, and Edge;
- default headless setting: disabled.

The pytest command-line option is authoritative for a run when supplied:

```text
--browser chrome|firefox|edge
--headless true|false
```

An unsupported browser name is logged and falls back to Chrome.

### Credentials

Create a local `.env` file in the repository root. It must contain:

```dotenv
EMAIL=your-test-user@example.com
PASSWORD=your-test-password
```

`conftest.py` calls `load_dotenv()` before tests run. `Credentials.EMAIL` and
`Credentials.PASSWORD` then read these values through `os.getenv`.

Never put real credentials in source code, test files, reports, screenshots, or
commits. The current `.env` file is intentionally not documented here beyond
the variable names.

## 5. First-time setup

From the repository root:

```powershell
python --version
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create `.env` as described above, then confirm imports:

```powershell
python -c "import config; import pages; import utilities"
```

The target browser must be installed locally. With Selenium 4.15.2, Selenium
Manager resolves the matching driver when `webdriver.Chrome`, `webdriver.Edge`,
or `webdriver.Firefox` is created. Network access may be required the first time
a driver is resolved.

## 6. How a test run works

1. pytest reads `pytest.ini` and discovers `tests/test_*.py`.
2. `conftest.py` loads environment variables and registers `--browser` and
   `--headless`.
3. The `test_config` session fixture converts CLI values to a configuration
   dictionary.
4. The function-scoped `driver` fixture calls
   `DriverManager.create_driver(...)`.
5. `DriverManager` creates a browser, applies implicit/page-load settings, and
   stores it in thread-local storage.
6. The test creates a page object and calls business-level methods.
7. Page-object methods use `WaitUtils` before calling `ActionUtils`.
8. Test failures trigger `pytest_runtest_makereport`, which saves a timestamped
   screenshot and attaches it to Allure.
9. The fixture quits the browser after the test.
10. The logger writes to the console and `logs/selenium_tests.log`.

The driver is function-scoped, so each test receives an isolated browser
session. Thread-local storage makes the manager safe to use when workers are
added, although tests themselves must still avoid shared external state.

## 7. Running tests

Activate the virtual environment first:

```powershell
venv\Scripts\activate
```

### Common commands

```powershell
# All discovered tests
pytest -s -v

# One file
pytest tests\test_login.py -s -v

# One test
pytest tests\test_login.py::test_login -s -v

# Keyword selection
pytest -k "login" -s -v

# Run in a selected browser
pytest --browser=firefox -s -v

# Run headless
pytest --headless=true -s -v

# Run with a five-minute timeout
pytest --timeout=300 -s -v
```

### Markers

Registered markers are `smoke`, `regression`, `sanity`, `login`, and `slow`.

```powershell
pytest -m smoke -s -v
pytest -m regression -s -v
pytest -m "login and not slow" -s -v
```

The active login test is not currently decorated with a pytest marker. Add a
marker when extending the suite if marker-based selection is required.

### Retries and parallel execution

`pytest_configure` maps `TestConfig.RETRY_COUNT` to pytest's rerun option.
Set `TestConfig.RETRY_COUNT` to a positive integer only when retry behavior is
desired and the retry plugin is available.

Parallel execution is provided by pytest-xdist:

```powershell
pytest -n 2 -s -v
pytest -n auto -s -v
```

Use parallel execution only after tests are independent and the application
test data can safely support concurrent users.

## 8. Reports, screenshots, and logs

### pytest-html

```powershell
pytest --html=report.html
```

This produces a standalone report at the requested path. `assets/style.css`
contains report styling used by pytest-html output.

### Allure

```powershell
pytest --alluredir=allure-results
allure serve allure-results
```

The tests use Allure features, titles, stories, severity, steps, and screenshot
attachments. `allure serve` requires the Allure command-line tool in addition
to the Python plugin.

### Screenshots

Use the utility for an explicit capture:

```python
from utilities.screenshot_utils import ScreenshotUtils

ScreenshotUtils.take_screenshot(driver, "after_login")
```

The utility creates `screenshots/` when needed, ensures a `.png` extension,
adds a timestamp for generated names, and attaches the image to Allure.
Failed test calls are captured automatically by the pytest hook.

### Logging

```python
from utilities.logger import get_logger

logger = get_logger(__name__)
logger.info("Starting the workflow")
```

The configured level is `INFO`. Logging is written both to the terminal and to
`logs/selenium_tests.log`; the file handler rotates at 5 MB.

## 9. Page Object Model usage

Tests should describe user behavior, while page objects own locators and
browser interaction details.

The current example is:

```python
from config.credentials import Credentials
from pages.login_page import LoginPage

def test_login(driver):
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login(Credentials.EMAIL, Credentials.PASSWORD)
    assert "Dashboard" in login_page.get_element_text(
        login_page.dashboard_locator
    )
```

`LoginPage` inherits `BasePage`, so it receives common locators and helpers.
Its locators are:

- email: `//input[@id='email']`;
- password: `//input[@id='password']`;
- submit: `//button[@type='submit']`.

`BasePage` also defines reusable locators for the Dashboard, alert messages,
procurement modules, search, pagination, breadcrumbs, details/actions, profile,
and logout controls. Add new page-specific locators to the relevant page
object, not to the test.

## 10. Utility usage

### Waits

Prefer explicit waits over `time.sleep`:

```python
from utilities.wait_utils import WaitUtils

wait = WaitUtils(driver, timeout=10)
element = wait.wait_for_element_clickable(locator)
```

Available conditions include visible, present, clickable, invisible, URL
contains, and title contains. Timeout methods return `None` or `False` and log
the failure, so tests should assert the returned value when the condition is
required.

### Actions and browser operations

`ActionUtils` works with an already located `WebElement` for clicks, typing,
hover, keyboard, drag-and-drop, and standard `<select>` controls.
`BrowserUtils` works with the driver for navigation, scrolling, JavaScript,
window management, title, URL, and page source operations.

`BasePage` composes both utilities and exposes higher-level methods such as
`click_element`, `enter_text`, `get_element_text`, `select_dropdown`,
`select_search_dropdown`, `select_radix_hidden_select`, `select_date`, and
`upload_file`.

### Assertions

```python
from utilities.assertion_helpers import AssertionHelpers

AssertionHelpers.assert_text_contains(actual_text, "Dashboard")
AssertionHelpers.assert_url_contains(driver.current_url, "/dashboard")
AssertionHelpers.assert_element_visible(element)
```

These helpers produce consistent failure messages and log successful checks.

### Excel data

```python
from utilities.excel_utils import read_excel_data

rows = read_excel_data("test_data/Login_data.xlsx")
```

The first worksheet row becomes dictionary keys; later non-empty rows become
records. The workbook must contain the requested sheet (`Sheet1` by default).
The repository currently has no checked-in files in `test_data/`.

### Performance

`PerformanceMonitor.measure_time` is a decorator, `log_timing` measures from a
timestamp, and `create_timer()` provides a context manager:

```python
from utilities.performance_utils import PerformanceMonitor

with PerformanceMonitor.create_timer() as timer:
    perform_work()
print(timer.duration)
```

`TestConfig.SLOW_TEST_THRESHOLD` is 30 seconds, but callers must pass that
threshold to `log_timing` when they want an automatic warning.

## 11. Current tests and known status

### Active test: valid login

`tests/test_login.py::test_login` opens the configured base URL, submits
`Credentials.EMAIL` and `Credentials.PASSWORD`, verifies text containing
`Dashboard`, and saves `successful_login.png`.

### Skipped test: invalid password

`tests/test_login.py::test_login_invalid_password` is skipped because it is
marked unstable after recent UI changes. It uses the real email and a literal
`wrong_password`, then expects an `Incorrect password` message. Do not treat
the skipped test as a passing validation of the error flow; update its locator
and expected message after confirming the current application behavior.

## 12. Adding a new feature

1. Inspect the application and identify stable locators.
2. Add or update a page object under `pages/`.
3. Reuse `BasePage` methods and utilities rather than duplicating waits or
   driver setup.
4. Add a `test_*.py` module under `tests/`.
5. Use Allure metadata and steps for business-readable reporting.
6. Add the appropriate pytest marker.
7. Keep credentials and test data outside source code.
8. Run the focused test first, then the relevant marker suite.
9. Review logs, screenshots, and Allure attachments after failures.

Recommended naming:

- page objects: `feature_page.py`;
- tests: `test_feature.py`;
- test functions: `test_expected_behavior`;
- locators: descriptive names ending in `_locator`.

## 13. Troubleshooting

### Import or collection errors

- Activate the virtual environment.
- Run `pip install -r requirements.txt`.
- Run from the repository root so pytest finds `conftest.py`.
- Confirm `pytest.ini` points to `tests`.
- Check that files use the package imports already used by the project.

### Missing credentials

Confirm `.env` exists in the root and contains non-empty `EMAIL` and
`PASSWORD` values. Do not print the password while debugging.

### Browser or driver errors

- Confirm Chrome, Firefox, or Edge is installed.
- Check the requested value passed to `--browser`.
- Try `--headless=false` to observe the browser.
- Allow Selenium Manager to download or locate a compatible driver.
- Check that the browser version and driver resolution are compatible.

### Element not found or timing failures

- Verify the locator in browser developer tools.
- Prefer stable IDs, roles, labels, or data attributes.
- Use `WaitUtils` rather than fixed sleeps.
- Check whether the application is still loading or whether a modal/sidebar
  is covering the element.
- Update page-object locators when the application UI changes.

### Reports or screenshots missing

- Ensure the output directory is writable.
- Check `logs/selenium_tests.log` for the original exception.
- Use `--alluredir=allure-results` when Allure attachments are needed.
- Confirm the Allure CLI is installed before calling `allure serve`.

### Parallel test instability

Start with one worker, then increase gradually. Ensure each test has isolated
accounts/data and never relies on another test's browser session.

## 14. Development checklist

Before opening a pull request:

- [ ] No credentials or `.env` changes are included.
- [ ] New UI interactions are in page objects.
- [ ] Explicit waits are used for asynchronous elements.
- [ ] Tests have meaningful names, markers, and Allure steps.
- [ ] The focused test passes.
- [ ] The relevant suite passes.
- [ ] Generated reports, screenshots, logs, and caches are not committed.
- [ ] Changes to configuration or expected application behavior are documented.

## 15. Related documentation

- `README.md`: original project overview, setup examples, and CI/CD snippets.
- Selenium documentation: <https://www.selenium.dev/documentation/>
- pytest documentation: <https://docs.pytest.org/>
- Allure documentation: <https://docs.qameta.io/allure/>
- Target application: <https://staging.ldverp.com/>

