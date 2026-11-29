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

**Execution results are intentionally left pending until the test is run on the local machine.** Record the actual Maven result and five-iteration observations here; do not report an unexecuted test as passed.

| Strategy | Expected observation with 1,000 ms API delay | Actual result |
|---|---|---|
| Fixed 200 ms sleep | Stale average in each of 5 iterations | Pending local run |
| Explicit WebDriverWait (5 s timeout) | Updated average in each of 5 iterations | Pending local run |

## Task 4 — Critical user journeys

The Java Selenium suite covers:
1. Register a student and verify the new row appears.
2. Record scores and verify the displayed average updates.
3. Submit a blank name and verify a visible validation message appears without an API call.
4. Fill the score limit and verify the next score is rejected with a visible API validation message and the average remains unchanged.

### Existing Lab 12 score-limit compatibility

The copied Lab 12 service defines `GradebookService.MAX_SCORES = 5`. Lab 13's handout describes six accepted scores followed by rejection of a seventh, referring to a different limit. This Lab 13 implementation deliberately preserves the actual copied Lab 12 rule: five scores are accepted and the sixth is rejected. The backend limit and existing API tests are not changed merely to make the handout's example count match.

## Task 5 — Headless execution

Chrome runs headless by default in the journey tests. To run the four journeys with a visible browser:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dselenium.headless=false -Dtest=GradebookUiJourneyTest test
```

To run the complete Maven suite (including the wait experiment):

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" clean verify
```

Selenium Manager (included in Selenium 4) resolves the compatible ChromeDriver. Google Chrome must be installed. The first run may need internet access to obtain the driver.

## Evidence checklist

- [ ] Run the full Maven suite and record the result.
- [ ] Run the four journeys headed and record the result.
- [ ] Run the five-iteration wait experiment and replace pending results with observed results.
- [ ] Capture screenshots of the UI and Maven test results for the lab report.
