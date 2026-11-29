package pages;

import java.time.Duration;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/** Page Object Model for the GradeBook student-management screen. */
public class StudentPage {
    private final WebDriver driver;
    private final WebDriverWait wait;

    private final By studentIdInput = By.id("student-id-input");
    private final By nameInput = By.id("name-input");
    private final By addStudentButton = By.id("add-student-btn");
    private final By scoreStudentIdInput = By.id("score-student-id-input");
    private final By scoreInput = By.id("score-input");
    private final By addScoreButton = By.id("add-score-btn");
    private final By message = By.id("message");

    public StudentPage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(8));
    }

    public void open(String baseUrl) {
        driver.get(baseUrl);
        wait.until(ExpectedConditions.visibilityOfElementLocated(studentIdInput));
    }

    public void addStudent(String studentId, String name) {
        WebElement id = driver.findElement(studentIdInput);
        id.clear();
        id.sendKeys(studentId);
        WebElement studentName = driver.findElement(nameInput);
        studentName.clear();
        studentName.sendKeys(name);
        driver.findElement(addStudentButton).click();
    }

    public void addScore(String studentId, int score) {
        WebElement id = driver.findElement(scoreStudentIdInput);
        id.clear();
        id.sendKeys(studentId);
        WebElement scoreField = driver.findElement(scoreInput);
        scoreField.clear();
        scoreField.sendKeys(Integer.toString(score));
        driver.findElement(addScoreButton).click();
    }

    public String studentRowText(String studentId) {
        WebElement row = wait.until(ExpectedConditions.visibilityOfElementLocated(
                By.id("row-" + studentId)));
        return row.getText();
    }

    public String getAverageDisplay(String studentId) {
        WebElement average = wait.until(ExpectedConditions.visibilityOfElementLocated(
                By.cssSelector("#row-" + studentId + " .student-average")));
        return average.getText();
    }

    public String messageText() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(message)).getText();
    }

    public boolean messageContains(String expected) {
        return wait.until(ExpectedConditions.textToBePresentInElementLocated(message, expected));
    }

    public long apiCallCount() {
        return ((Number) ((JavascriptExecutor) driver)
                .executeScript("return window.apiCallCount;")).longValue();
    }

    public boolean studentRowIsVisible(String studentId) {
        return !driver.findElements(By.id("row-" + studentId)).isEmpty();
    }

    public void waitForAverage(String studentId, String expectedAverage) {
        wait.until(driver -> expectedAverage.equals(getAverageDisplay(studentId)));
    }
}
