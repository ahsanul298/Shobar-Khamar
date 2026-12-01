# Shobar Khamar Selenium tests

This repository contains read-only Selenium smoke tests for the public Bengali Shobar Khamar website.

## Setup and run

Install Python 3.10+ and Google Chrome, then run:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Selenium Manager resolves a compatible ChromeDriver. The browser runs headless by default. Set `HEADLESS=0` to show it.

The suite captures a desktop homepage screenshot at `artifacts/screenshots/homepage-desktop.png`. Set `SCREENSHOT_DIR` to change the output folder. Set `TEST_URL` to override the homepage URL.

## Scope and safety

The current public website exposes marketing pages and public links. A web login, registration, and checkout/order flow was not found during inspection, so those flows are not included. No account is created and no order is submitted. To test those features, point this suite at an authorized staging environment that exposes the relevant pages and uses sandbox data.

The original standalone `selenium_shobarkhamar_test.py` is also retained.
