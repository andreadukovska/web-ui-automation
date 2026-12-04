# Project 02 — Web UI Automation Framework

## Objective

Build a maintainable browser test framework and practice AI-assisted development by reviewing implementation decisions and verifying each milestone.

## Technology stack

The framework uses Python 3.14, Playwright-managed Chromium, pytest, pytest-playwright, and pytest-html. Git provides version control. GitHub Actions is deferred.

## Application under test and scope

The framework tests [SauceDemo](https://www.saucedemo.com/) with 25 cases covering smoke, authentication, inventory, cart, and checkout, including a complete purchase. Page objects and reusable fixtures support isolated browser tests. Local runs generate self-contained HTML and JUnit XML reports and retain screenshots and traces on failure. See [README.md](README.md) for setup, coverage, and known limitations.

## Milestone roadmap

1. Planning and environment setup — complete.
2. First browser smoke test — complete.
3. Framework foundation — complete.
4. Authentication tests — complete.
5. Inventory and cart tests — complete.
6. Checkout tests — complete.
7. Reliability and reporting — complete.
8. GitHub Actions — intentionally deferred.
9. Final review and documentation — complete.
