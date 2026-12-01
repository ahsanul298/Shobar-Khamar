# Shobar Khamar Web Automation Tests

Read-only Selenium coverage for the public Bengali Shobar Khamar website,
organized as Behave BDD scenarios with Page Objects, JUnit output, optional
HTML reports, and automatic screenshots when a step fails.

## Setup and run

Install Python 3.10+ and Google Chrome, then install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the Behave suite:

```powershell
python -m behave
```

Run Behave and generate the HTML report:

```powershell
python run_behave.py
```

The original unittest smoke tests are retained and can be run with:

```powershell
python -m unittest discover -s tests -v
```

Selenium Manager resolves a compatible ChromeDriver. The browser runs headless
by default. Set `HEADLESS=0` to show it. Set `TEST_URL` to override the
homepage URL.

The report runner writes `artifacts/reports/report.html`; Behave also writes
JUnit XML results to `artifacts/reports/junit/`. The
screenshot scenario saves `artifacts/screenshots/homepage-desktop.png`;
failed steps save `artifacts/screenshots/FAILED_<scenario>.png`. Set
`SCREENSHOT_DIR` to change the screenshot output folder.

## Scope and safety

The current public website exposes marketing pages and public links. A web
login, registration, and checkout/order flow was not found during inspection,
so those flows are not included. Tests do not create accounts or submit orders.
To test those features, use an authorized staging environment that exposes the
relevant pages and uses sandbox data.

## Project structure

```text
features/
  environment.py        Behave browser lifecycle and failure screenshots
  *.feature             Homepage, public navigation, and screenshot scenarios
  steps/                Step definitions
pages/                  Selenium Page Objects and shared browser actions
utilities/              Browser and environment configuration
tests/                   Original unittest smoke tests
artifacts/               Generated reports and screenshots
```
