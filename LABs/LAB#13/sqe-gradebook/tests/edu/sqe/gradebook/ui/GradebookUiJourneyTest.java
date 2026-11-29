package edu.sqe.gradebook.ui;

import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;

import pages.StudentPage;

import static org.junit.jupiter.api.Assertions.*;

/**
 * End-to-end UI regression tests for the Lab 13 GradeBook exercise.
 * Run headed with -Dselenium.headless=false; headless is the default.
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT,
        properties = "gradebook.ui-test-delay-ms=0")
class GradebookUiJourneyTest {
    private static final AtomicInteger STUDENT_SEQUENCE = new AtomicInteger(2000);

    @LocalServerPort
    private int port;

    private WebDriver driver;
    private StudentPage studentPage;

    @BeforeEach
    void setUp() {
        ChromeOptions options = new ChromeOptions();
        if (Boolean.parseBoolean(System.getProperty("selenium.headless", "true"))) {
            options.addArguments("--headless=new");
        }
        options.addArguments("--window-size=1440,1000");
        options.addArguments("--no-sandbox");
        options.addArguments("--disable-dev-shm-usage");
        driver = new ChromeDriver(options);
        studentPage = new StudentPage(driver);
        studentPage.open("http://localhost:" + port + "/");
    }

    @AfterEach
    void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }

    private String nextStudentId() {
        return "S" + STUDENT_SEQUENCE.incrementAndGet();
    }

    @Test
    void journey1_addStudentAndConfirmItAppearsInTable() {
        String id = nextStudentId();

        studentPage.addStudent(id, "Selenium Student");

        assertTrue(studentPage.studentRowText(id).contains("Selenium Student"));
        assertTrue(studentPage.studentRowText(id).contains(id));
    }

    @Test
    void journey2_addScoresAndConfirmAverageUpdates() {
        String id = nextStudentId();
        studentPage.addStudent(id, "Average Test Student");
        assertTrue(studentPage.studentRowText(id).contains(id));

        studentPage.addScore(id, 80);
        studentPage.waitForAverage(id, "80");

        studentPage.addScore(id, 70);
        studentPage.waitForAverage(id, "75");

        assertEquals("75", studentPage.getAverageDisplay(id));
    }

    @Test
    void journey3_emptyNameShowsValidationAndDoesNotCallApi() {
        String id = nextStudentId();
        long callsBeforeSubmit = studentPage.apiCallCount();

        studentPage.addStudent(id, "   ");

        assertTrue(studentPage.messageContains("Student name is required"));
        assertEquals(callsBeforeSubmit, studentPage.apiCallCount(),
                "Client-side validation must prevent the API request");
        assertFalse(studentPage.studentRowIsVisible(id));
    }

    @Test
    void journey4_seventhScoreIsBlockedAfterSixAcceptedScores() {
        String id = nextStudentId();
        studentPage.addStudent(id, "Score Limit Student");
        assertTrue(studentPage.studentRowText(id).contains(id));

        int[] scores = {80, 80, 80, 80, 80, 80};
        String[] expectedAverages = {"80", "80", "80", "80", "80", "80"};
        for (int index = 0; index < scores.length; index++) {
            studentPage.addScore(id, scores[index]);
            studentPage.waitForAverage(id, expectedAverages[index]);
        }

        studentPage.addScore(id, 95);

        assertTrue(studentPage.messageContains("limit of 6 scores reached"));
        assertEquals("80", studentPage.getAverageDisplay(id),
                "Rejected score must not change the displayed average");
    }
}
