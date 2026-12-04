# Web UI Automation Framework

A Python browser test suite for [SauceDemo](https://www.saucedemo.com/). It covers the shopper journey from login to order confirmation and demonstrates test isolation, reusable page objects, and local failure diagnostics. **GitHub Actions is deferred.**

## Stack and architecture

Python 3.14, Playwright-managed Chromium, pytest, pytest-playwright, and pytest-html. Git is used for version control.

```text
pages/           Page objects for login, inventory, cart, and the three checkout screens
tests/           Smoke, authentication, inventory, cart, and checkout tests
config.py        Application URL and shared public demo credentials
conftest.py      Shared pytest fixtures
pytest.ini       Test discovery, strict markers, reporting, and diagnostics
requirements.txt Pinned direct dependencies
PROJECT.md       Project scope and milestone status
```

Page objects keep locators and browser actions together. Tests own the assertions. Playwright's `page` fixture gives each test case a fresh browser context. `login_page` wraps that page, `authenticated_inventory` signs in and returns an inventory page object, and the checkout module's `filled_cart` fixture adds two products and opens the cart.

## Coverage

| Category | Cases | Checks |
|---|---:|---|
| `smoke` | 1 | Login page title and visibility of the username field, password field, and Login button |
| `authentication` | 7 | Valid login, invalid username, invalid password, locked-out user, missing username, missing password, both fields empty |
| `inventory` | 5 | Product display, name A–Z, name Z–A, price low to high, price high to low |
| `cart` | 4 | Add one product, add multiple products, remove from inventory, remove from cart |
| `checkout` | 8 | Complete an order, missing first name, missing last name, missing postal code, all customer fields empty, overview products and prices, subtotal/tax/total, cancel with cart preserved |
| **Total** | **25** | The complete-order case also carries the `e2e` marker. |

## Install

Use Python 3.14 with pip and venv, Git if cloning, and an internet connection for package and browser downloads and access to SauceDemo. Use a [Playwright-supported OS](https://playwright.dev/python/docs/intro#system-requirements). This project was verified on macOS with Apple Silicon. Linux and Windows commands are provided for setup.

Clone the repository and enter its directory.

```sh
git clone https://github.com/andreadukovska/02-web-ui-automation.git
cd 02-web-ui-automation
```

Create a virtual environment and install the dependencies and browser.

**macOS and Linux (Bash or Zsh)**

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

On supported Linux distributions, use `python -m playwright install --with-deps chromium` in place of the last command if system libraries are missing. Installing system packages may require administrator privileges.

**Windows (PowerShell)**

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of `python` for the install and test commands.

## Run and debug tests

Run these commands from the repository root with the virtual environment active. The default browser is headless Chromium.

```sh
python -m pytest -v
python -m pytest -v tests/test_inventory.py
python -m pytest -v tests/test_checkout.py::test_complete_order
python -m pytest -v -m "smoke or e2e"
python -m pytest -v -m checkout --headed --slowmo=500
```

Use `-m` with any marker in the coverage table. Strict marker validation catches unregistered marks during collection. `--headed` shows the browser and `--slowmo=500` slows Playwright operations by 500 ms for observation.

To step through a test with Playwright Inspector, run `PWDEBUG=1 python -m pytest -s -m smoke` in Bash or Zsh. In PowerShell, set `$env:PWDEBUG = "1"`, run `python -m pytest -s -m smoke`, then clear it with `Remove-Item Env:PWDEBUG`.

## Reports and failure diagnostics

- **HTML** — open `reports/report.html` in a browser to read the self-contained run summary and failure details.
- **JUnit XML** — `reports/junit.xml` stores machine-readable test results.
- **Failure screenshots** — open the `test-failed-*.png` file in the failed test's subdirectory under `test-results/latest/`.
- **Playwright traces** — open the failed test's `trace.zip` with `python -m playwright show-trace "test-results/latest/<failed-test-directory>/trace.zip"`. Replace the placeholder with the generated directory name. The viewer shows browser actions, page snapshots, and network activity.

On macOS, use `open reports/report.html` or `open "path/to/test-failed-1.png"`. Default report files and the latest artifact directory are replaced by subsequent runs. The generated output directories are ignored by Git.

## Public demo credentials

SauceDemo publishes the username `standard_user` and password `secret_sauce`. The suite also uses `locked_out_user` with the same demo password and fictional checkout information. Running the framework uses a local browser and requires no paid service, subscription, or private API key.

## Limitations and future work

- The suite depends on the live SauceDemo site, its catalog, and its UI behavior. The checkout total check uses the demo's flat 8% tax rule for the selected cart.
- This suite has been verified on Chromium. Cross-browser and additional OS verification are possible future improvements.
- pytest 9.2.0 emits `PytestRemovedIn10Warning` for pytest-playwright 0.10.0's session-scoped fallback `base_url` instance method. The warning remains visible. Verify an upstream fix before upgrading to pytest 10.
- GitHub Actions (Milestone 08) is intentionally deferred. The project currently runs locally.
