# Lab 13 — Selenium UI Testing Notes

## Implementation

Lab 13 is implemented in Java on top of the copied Lab 12 GradeBook application.

- Browser UI: Spring Boot static resource at `src/main/resources/static/index.html`.
- Browser automation: Selenium WebDriver for Java.
- Test framework: JUnit 5 (already provided by `spring-boot-starter-test`).
- Page Object: `pages/StudentPage.java`.
- End-to-end journeys: `tests/edu/sqe/gradebook/ui/GradebookUiJourneyTest.java`.
- Wait experiment: `tests/edu/sqe/gradebook/ui/WaitStrategyExperimentTest.java`.

No Python runtime, Flask server, or separate application is required. The existing REST API remains the system under test and the browser UI calls its existing endpoints with JavaScript `fetch()`.

## Task 1 — Minimal front-end

The page provides:
- Student ID and name registration form.
- Student list table showing ID, name, and average.
- Score entry form.
- Inline success and validation/error messages.
- Asynchronous API requests; the page does not reload after an operation.

The UI uses the existing API routes: `GET /students`, `POST /students`, `GET /students/{studentId}`, and `POST /students/{studentId}/scores`.

## Task 2 — Page Object Model

`StudentPage` encapsulates browser locators and user actions. It provides methods to open the page, register a student, record a score, read a student row, read the displayed average, inspect validation messages, and read the browser-side API call counter.

## Task 3 — Explicit wait versus fixed sleep

The API supports a disabled-by-default artificial delay on score submissions. It is configured using `gradebook.ui-test-delay-ms`; the default is zero and therefore does not change normal Lab 12 behavior.

`WaitStrategyExperimentTest` starts the test application with a 1,000 ms delay and repeats the comparison five times:
- A 200 ms fixed sleep observes the old average before the delayed request completes.
- An explicit `WebDriverWait` waits for the updated average and observes it on all five iterations.

### Execution and evidence

Run the experiment with:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dtest=WaitStrategyExperimentTest test
```

**Recorded execution evidence:** the local experiment run completed successfully. The fixed 200 ms sleep observed a stale average in all five iterations; the explicit wait observed the updated average in all five iterations. The Maven result was 1 test passed, 0 failures, 0 errors, 0 skipped.

| Strategy | Expected observation with 1,000 ms API delay | Actual result |
|---|---|---|
| Fixed 200 ms sleep | Stale average in each of 5 iterations | PASS — 5/5 stale observations in the recorded run |
| Explicit WebDriverWait (5 s timeout) | Updated average in each of 5 iterations | PASS — 5/5 updates observed in the recorded run |

## Task 4 — Critical user journeys

The Java Selenium suite covers:
1. Register a student and verify the new row appears.
2. Record scores and verify the displayed average updates.
3. Submit a blank name and verify a visible validation message appears without an API call.
4. Add six scores successfully, attempt a seventh score, and verify a visible API validation message appears while the displayed average remains unchanged.

### Lab 12 and Lab 13 score-limit distinction

The original Lab 12 application defines a five-score maximum. Lab 13's handout explicitly requires six accepted scores followed by rejection of a seventh. To satisfy both deliverables without modifying Lab 12, the Lab 13 copy raises `GradebookService.MAX_SCORES` to 6 and updates its API and Selenium boundary tests. The original `LAB#12` files remain unchanged.

## Task 5 — Headless and headed execution

Chrome runs headless by default in the journey tests. To run the four journeys with a visible browser:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dselenium.headless=false -Dtest=GradebookUiJourneyTest test
```

To run the complete Maven suite:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" test
```

Google Chrome must be installed. A compatible ChromeDriver must be available; Selenium Manager can resolve it when the environment permits driver downloads. In the recorded local runs, the cached ChromeDriver was supplied with `-Dwebdriver.chrome.driver`.

### Recorded execution results

**Complete suite (headless Selenium):**
- 110 tests run.
- 0 failures, 0 errors, 0 skipped.
- Maven result: `BUILD SUCCESS`.
- Recorded on 29 November 2026; total Maven time approximately 59.9 seconds.

**Four UI journeys (headed Chrome):**
- 4 tests run.
- 0 failures, 0 errors, 0 skipped.
- Maven result: `BUILD SUCCESS`.
- Recorded on 29 November 2026; total Maven time approximately 27.9 seconds.

The full-suite run includes the four Selenium journeys in headless mode and the five-iteration wait-strategy experiment. The separate headed run confirms the same four journeys also pass with a visible Chrome browser.

## Evidence checklist

- [x] Full Maven suite after the six-score Lab 13 adjustment: 110 tests, 0 failures, 0 errors, 0 skipped.
- [x] Run the four journeys headed: 4 tests, 0 failures, 0 errors, 0 skipped.
- [x] Run the four journeys headless as part of the full suite.
- [x] Run the five-iteration wait experiment; 5/5 stale fixed-sleep reads and 5/5 explicit-wait successes.
- [ ] Capture screenshots of the UI and Maven test results for the lab report.
