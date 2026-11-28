# Storefront Mobile Appium Suite

![CI](https://github.com/Belaalos/storefront-mobile-appium-suite/actions/workflows/ci.yml/badge.svg)

Android UI tests for the Sauce Labs [My Demo App](https://github.com/saucelabs/my-demo-app-android) built with Appium 2 (UiAutomator2), Python and pytest, using the Page Object Model.

## What is covered

- Login: valid user, locked out user and empty credentials
- Catalog: the product list loads and a product page opens with the right title
- Cart: adding a product updates the cart badge

## Project layout

| File | What it holds |
| --- | --- |
| `conftest.py` | Appium session fixture and capabilities |
| `pages.py` | Page objects for login, catalog, product and cart |
| `tests/` | The pytest suites |

## Run it locally

```bash
npm install -g appium
appium driver install uiautomator2
appium &                      # start the Appium server
pip install -r requirements.txt
pytest -v                     # with an emulator running and the APK in ./apps
```

Set `APK_PATH` to point at the APK anywhere else.

## CI

- `CI` runs on every push: install, compile check and `pytest --collect-only` so the suite can never silently break.
- `Emulator run` is a manual workflow that boots an Android emulator in GitHub Actions, downloads the demo APK and runs the full suite end to end.
