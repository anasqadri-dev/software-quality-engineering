# SQE GradeBook — Lab 13 (Java Selenium UI Testing)

This is the Java GradeBook application carried forward from Lab 12. Lab 13 adds a browser interface and Selenium UI regression tests while retaining the existing Spring Boot REST API architecture.

## Technology

- Java 17
- Spring Boot 3.5.7
- Maven
- Selenium WebDriver for Java
- JUnit 5
- Google Chrome and ChromeDriver

No Python or Flask installation is required; the frontend is served by Spring Boot.

## Lab 13 components

- `src/main/resources/static/index.html` — browser UI served by Spring Boot.
- `tests/pages/StudentPage.java` — Page Object Model used by the Selenium tests.
- `tests/edu/sqe/gradebook/ui/GradebookUiJourneyTest.java` — four end-to-end user journeys.
- `tests/edu/sqe/gradebook/ui/WaitStrategyExperimentTest.java` — fixed-sleep versus explicit-wait experiment.
- `docs/selenium-notes.md` — task mapping, implementation details, execution evidence, and screenshot checklist.

## Prerequisites

- JDK 17 or later
- Apache Maven 3.9 or later
- Google Chrome installed
- A compatible ChromeDriver; Selenium Manager may download one when the environment permits it

## Run the application

From the repository root:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" spring-boot:run
```

Open http://localhost:8080. The page registers students, displays the student table and averages, and records scores through the REST API. Stop the server with Ctrl+C.

## Run Selenium UI tests

The four journey tests run headless by default:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dtest=GradebookUiJourneyTest test
```

Run the same journeys with a visible Chrome window:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dselenium.headless=false -Dtest=GradebookUiJourneyTest test
```

Run the wait-strategy experiment:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dtest=WaitStrategyExperimentTest test
```

Run the complete test suite:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" test
```

## Lab 13 score-limit requirement

The Lab 13 copy accepts six scores per student and rejects a seventh, as required by the GradeBook task in the Lab 13 handout. The original Lab 12 project remains separate and unchanged.

## Recorded verification

- Complete Maven suite: 110 tests, 0 failures, 0 errors, 0 skipped; BUILD SUCCESS (29 November 2026).
- Headed Selenium journeys: 4 tests, 0 failures, 0 errors, 0 skipped; BUILD SUCCESS (29 November 2026).
- Wait experiment: fixed 200 ms sleep observed stale data in 5/5 iterations; explicit wait observed the updated value in 5/5 iterations.

See [docs/selenium-notes.md](docs/selenium-notes.md) for the detailed task mapping and evidence checklist. Screenshots for the lab report are a separate manual evidence item.
