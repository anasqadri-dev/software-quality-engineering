package edu.sqe.gradebook.ui;

import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;

import pages.StudentPage;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Repeats a delayed score update five times. A 200 ms fixed sleep is too short
 * for the configured 1 s server delay; an explicit wait observes the update.
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT,
        properties = "gradebook.ui-test-delay-ms=1000")
class WaitStrategyExperimentTest {
    private static final AtomicInteger STUDENT_SEQUENCE = new AtomicInteger(3000);

    @LocalServerPort
    private int port;

    private WebDriver driver;
    private StudentPage page;

    @BeforeEach
    void setUp() {
        ChromeOptions options = new ChromeOptions();
        options.addArguments("--headless=new", "--window-size=1440,1000",
                "--no-sandbox", "--disable-dev-shm-usage");
        driver = new ChromeDriver(options);
        page = new StudentPage(driver);
        page.open("http://localhost:" + port + "/");
    }

    @AfterEach
    void tearDown() {
        if (driver != null) driver.quit();
    }

    @Test
    void compareFixedSleepWithExplicitWaitAcrossFiveRuns() throws InterruptedException {
        int fixedSleepStaleCount = 0;
        int explicitWaitSuccessCount = 0;

        for (int run = 0; run < 5; run++) {
            String id = "S" + STUDENT_SEQUENCE.incrementAndGet();
            page.addStudent(id, "Wait Experiment " + run);
            assertTrue(page.studentRowText(id).contains(id));

            page.addScore(id, 40);
            new WebDriverWait(driver, Duration.ofSeconds(3)).until(
                    d -> "40".equals(d.findElement(
                            By.cssSelector("#row-" + id + " .student-average")).getText()));

            page.addScore(id, 100);
            Thread.sleep(200);
            String valueAfterFixedSleep = driver.findElement(
                    By.cssSelector("#row-" + id + " .student-average")).getText();
            if (!"70".equals(valueAfterFixedSleep)) fixedSleepStaleCount++;

            new WebDriverWait(driver, Duration.ofSeconds(5)).until(
                    d -> "70".equals(d.findElement(
                            By.cssSelector("#row-" + id + " .student-average")).getText()));
            explicitWaitSuccessCount++;
        }

        assertEquals(5, fixedSleepStaleCount,
                "The 200 ms fixed sleep should be insufficient for a 1 s API delay");
        assertEquals(5, explicitWaitSuccessCount,
                "Explicit waits should observe all five completed updates");
    }
}
