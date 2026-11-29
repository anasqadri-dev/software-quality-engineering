package pages;

import java.time.Duration;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

/**
 * Page Object Model for the GradeBook browser UI.
 * Keeps Selenium locators and browser interactions out of test cases.
 */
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
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(5));
    }

    public void open(String url) {
        driver.get(url);
        wait.until(ExpectedConditions.visibilityOfElementLocated(studentIdInput));
    }

    public void addStudent(String studentId, String name) {
        WebElement idField = wait.until(ExpectedConditions.elementToBeClickable(studentIdInput));
        idField.clear();
        idField.sendKeys(studentId);

        WebElement nameField = driver.findElement(nameInput);
        nameField.clear();
        nameField.sendKeys(name);

        driver.findElement(addStudentButton).click();
        if (name != null && !name.isBlank()) {
            wait.until(d -> studentRowIsVisible(studentId)
                    || !driver.findElement(message).getText().isBlank());
        }
    }

    public void addScore(String studentId, int score) {
        WebElement idField = wait.until(ExpectedConditions.elementToBeClickable(scoreStudentIdInput));
        idField.clear();
        idField.sendKeys(studentId);

        WebElement scoreField = driver.findElement(scoreInput);
        scoreField.clear();
        scoreField.sendKeys(Integer.toString(score));

        driver.findElement(addScoreButton).click();
    }

    public String studentRowText(String studentId) {
        By row = By.id("row-" + studentId);
        return wait.until(ExpectedConditions.visibilityOfElementLocated(row)).getText();
    }

    public boolean studentRowIsVisible(String studentId) {
        return !driver.findElements(By.id("row-" + studentId)).isEmpty()
                && driver.findElement(By.id("row-" + studentId)).isDisplayed();
    }

    public void waitForAverage(String studentId, String expectedAverage) {
        By average = By.cssSelector("#row-" + studentId + " .student-average");
        wait.until(d -> expectedAverage.equals(d.findElement(average).getText()));
    }

    public String getAverageDisplay(String studentId) {
        By average = By.cssSelector("#row-" + studentId + " .student-average");
        return wait.until(ExpectedConditions.visibilityOfElementLocated(average)).getText();
    }

    public boolean messageContains(String expectedText) {
        return wait.until(d -> d.findElement(message).getText().contains(expectedText));
    }

    public long apiCallCount() {
        Object count = ((JavascriptExecutor) driver).executeScript("return window.apiCallCount || 0;");
        return ((Number) count).longValue();
    }
}
