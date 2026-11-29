# Lab 13 — Selenium Notes

## Environment

- UI: Flask (`http://127.0.0.1:5000`)
- API: Lab 12 Spring Boot (`http://127.0.0.1:8080`)
- Browser: Chrome managed by Selenium Manager
- Automation: Selenium WebDriver, pytest, Page Object Model

## Page Object Model

`pages/student_page.py` centralizes the student page locators and browser interactions. Test cases call business-level actions such as `add_student()`, `add_score()`, and `get_average_display()` instead of repeating Selenium locator code.

## Explicit waits

The Page Object uses `WebDriverWait` with expected conditions for the page form, rows, messages, and clickable controls. Selenium implicit wait is explicitly disabled in the fixture. This avoids relying on fixed sleeps for asynchronous browser rendering and API responses.

## Task 3 — Artificial one-second delay

The intended experiment is:
1. Start the API.
2. Start Flask with `UI_TEST_DELAY_SECONDS=1` and `UI_TEST_USE_DELAY_PROXY=true`; the UI sends score POSTs through the local Flask proxy, which delays then forwards to the unchanged API.
3. Run the explicit-wait test five times.
4. Run the comparison test using no wait or `time.sleep(0.2)` five times.
5. Record actual results below.

| Run | Explicit wait (8 s) | Fixed sleep (0.2 s) | Notes |
|---:|---|---|---|
| 1 | Not yet run | Not yet run | Record actual local result |
| 2 | Not yet run | Not yet run | Record actual local result |
| 3 | Not yet run | Not yet run | Record actual local result |
| 4 | Not yet run | Not yet run | Record actual local result |
| 5 | Not yet run | Not yet run | Record actual local result |

**Do not report assumed pass/fail values as measured results.** Complete this table after running the experiment on the local machine.

## Task 4 — Four critical journeys

1. Register a student and verify the row appears without a reload.
2. Add scores and verify the displayed average updates.
3. Submit an empty name and verify a visible validation message appears before any POST request is sent.
4. Fill the five-score limit defined by the current Lab 12 API, then try another score and verify the UI blocks it with a visible message.

### Requirement discrepancy

The handout's Task 4 says six scores and then a seventh attempt, while the current Lab 12 implementation sets `MAX_SCORES = 5`. The UI tests match the real API contract and therefore attempt the sixth submission after five accepted scores. If the instructor confirms the six-score rule should supersede Lab 12, the backend requirement and tests must be changed together.

## Task 5 — Headless browser

The Selenium fixture enables Chrome `--headless=new` when `SELENIUM_HEADLESS=true`. Run the same four journeys in headed and headless modes and record the actual local results in the submission report.
