# SQE GradeBook — Lab 13 (Selenium UI Testing)

This lab adds a small Flask front-end to the existing Lab 12 Spring Boot GradeBook API and automates the student workflows with Selenium WebDriver and the Page Object Model.

## Architecture

- **API:** Existing Lab 12 Spring Boot service on `http://127.0.0.1:8080`.
- **UI:** Flask app on `http://127.0.0.1:5000`.
- **Browser automation:** Selenium 4 with Chrome and Selenium Manager.
- **Tests:** pytest, with explicit waits in `pages/student_page.py`.

The Lab 12 Java implementation is not copied or modified in this lab.

## Prerequisites

- JDK 17+ and Maven 3.9+
- Python 3.10+
- Google Chrome installed
- Internet access on first Selenium Manager run if a driver binary is not cached

## Setup (Windows PowerShell)

From the repository root:

```powershell
cd "LABs\LAB#13\sqe-gradebook"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
pip install -r requirements.txt
```

## Start the Lab 12 API

Open a separate PowerShell terminal at the repository root:

```powershell
mvn -f "LABs\LAB#12\sqe-gradebook\pom.xml" spring-boot:run
```

The API must be ready at `http://127.0.0.1:8080` before the UI tests run.

## Start the Flask UI

In the activated Python terminal, from `LABs\LAB#13\sqe-gradebook`:

```powershell
$env:PYTHONPATH = "src"
$env:GRADEBOOK_API_BASE_URL = "http://127.0.0.1:8080"
py -m webapp.app
```

Open `http://127.0.0.1:5000`. Register a student and add a score. The table refreshes using JavaScript fetch() without a full page reload.

## Run Selenium tests (headed)

Keep the API and Flask UI running in their own terminals. In the test terminal:

```powershell
$env:PYTHONPATH = ".;src"
$env:GRADEBOOK_API_BASE_URL = "http://127.0.0.1:8080"
$env:GRADEBOOK_UI_BASE_URL = "http://127.0.0.1:5000"
Remove-Item Env:SELENIUM_HEADLESS -ErrorAction SilentlyContinue
py -m pytest
```

## Run Selenium tests (headless)

```powershell
$env:SELENIUM_HEADLESS = "true"
py -m pytest
```

Chrome runs with `--headless=new`; the same four critical journeys are exercised.

## Task 3 — Deliberate delay experiment

For a reproducible UI-level experiment, stop the normal Flask process and restart it with:

```powershell
$env:UI_TEST_DELAY_SECONDS = "1"
$env:UI_TEST_USE_DELAY_PROXY = "true"
$env:PYTHONPATH = "src"
py -m webapp.app
```

With `UI_TEST_USE_DELAY_PROXY=true`, the page sends score submissions through Flask's local `/ui-test/proxy/students/<id>/scores` route. It waits for `UI_TEST_DELAY_SECONDS` (1 second) and forwards the request to the unchanged Lab 12 API. The Page Object's explicit waits are set to 8 seconds. Run the explicit-wait and short-sleep five-repeat tests in `tests/test_wait_strategy.py`.

**Important:** the Lab 12 service does not include an artificial delay endpoint. No production API code was changed. The exact five-run pass/fail observations must be recorded from actual local executions in `docs/selenium-notes.md`; do not treat example outcomes as measured evidence.

## Lab 12 / Lab 13 score-limit discrepancy

The Lab 13 GradeBook handout says to add six scores and then attempt a seventh (it refers to the earlier Lab 5 limit). However, the actual Lab 12 API currently defines `GradebookService.MAX_SCORES = 5` and rejects the sixth score. This Lab 13 UI follows the executable Lab 12 API contract: it permits five successful scores, then blocks the sixth and any later submission with a visible message. The backend remains unchanged.

## Deliverables

- `src/webapp/` — Flask UI and HTML page
- `pages/student_page.py` — Page Object Model
- `tests/test_ui_journeys.py` — four critical UI journeys
- `tests/test_wait_strategy.py` — explicit-wait experiment runner
- `docs/selenium-notes.md` — experiment method and results log template
