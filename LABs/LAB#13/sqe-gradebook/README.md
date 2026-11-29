# SQE GradeBook — Lab 13 (Java Selenium UI Testing)

This is the existing Java GradeBook project copied forward from Lab 12. Lab 13 adds a small browser interface and Selenium-based UI regression tests without replacing the Java REST API or its business rules.

## Technology

- Java 17
- Spring Boot 3.5.7
- Maven
- Selenium WebDriver for Java
- JUnit 5
- Chrome / ChromeDriver (Selenium Manager resolves the driver)

No Python or Flask installation is required.

## Project additions for Lab 13

- `src/main/resources/static/index.html` — browser UI served by Spring Boot.
- `pages/StudentPage.java` — Page Object Model for browser interactions.
- `tests/edu/sqe/gradebook/ui/GradebookUiJourneyTest.java` — four critical UI journeys.
- `tests/edu/sqe/gradebook/ui/WaitStrategyExperimentTest.java` — fixed-sleep versus explicit-wait experiment.
- `docs/selenium-notes.md` — implementation notes, execution commands, and evidence checklist.

## Prerequisites

- JDK 17 or later
- Apache Maven 3.9 or later
- Google Chrome installed
- Internet access on the first Selenium run so Selenium Manager can obtain a compatible ChromeDriver if needed

## Run the application

From the repository root:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" spring-boot:run
```

Open [http://localhost:8080](http://localhost:8080).

The page registers students, displays the student table and averages, and records scores through the existing REST API. Stop the server with Ctrl+C.

## Run Selenium UI tests

The journey suite runs headless by default:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dtest=GradebookUiJourneyTest test
```

Run the same four journeys with a visible Chrome window:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dselenium.headless=false -Dtest=GradebookUiJourneyTest test
```

Run the wait-strategy experiment:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" -Dtest=WaitStrategyExperimentTest test
```

Run all existing Lab 12 tests and Lab 13 UI tests together:

```powershell
mvn -f "LABs/LAB#13/sqe-gradebook/pom.xml" clean verify
```

## Compatibility note: score limit

The copied Lab 12 backend currently allows a maximum of five scores per student (`GradebookService.MAX_SCORES = 5`). Lab 13's handout describes six accepted scores and rejection of a seventh. To preserve the existing Lab 12 API contract, the UI journey verifies that five scores are accepted and the sixth is rejected. The existing Java business rule is not silently changed.

## Documentation

See [docs/selenium-notes.md](docs/selenium-notes.md) for the task mapping, explicit-wait experiment, commands, compatibility note, and evidence checklist.
