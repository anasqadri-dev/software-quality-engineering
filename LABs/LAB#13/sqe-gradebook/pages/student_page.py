"""Page Object Model for the GradeBook student page."""
from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class StudentPage:
    def __init__(self, driver, timeout: int = 8):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)
        self.wait.until(EC.visibility_of_element_located((By.ID, "student-form")))

    def enter_name(self, name: str) -> None:
        field = self.wait.until(EC.visibility_of_element_located((By.ID, "name-input")))
        field.clear()
        field.send_keys(name)

    def enter_student_id(self, student_id: str) -> None:
        field = self.wait.until(EC.visibility_of_element_located((By.ID, "roll-input")))
        field.clear()
        field.send_keys(student_id)

    def click_submit(self) -> None:
        self.wait.until(EC.element_to_be_clickable((By.ID, "add-btn"))).click()

    def add_student(self, name: str, roll_no: str) -> None:
        self.enter_name(name)
        self.enter_student_id(roll_no)
        self.click_submit()

    def student_row_text(self, roll_no: str) -> str:
        row = self.wait.until(EC.presence_of_element_located((By.ID, f"row-{roll_no}")))
        return row.text

    def get_average_display(self, roll_no: str) -> str:
        row = self.wait.until(EC.presence_of_element_located((By.ID, f"row-{roll_no}")))
        return row.find_elements(By.TAG_NAME, "td")[2].text

    def add_score(self, roll_no: str, score: int) -> None:
        field = self.wait.until(EC.visibility_of_element_located((By.ID, f"score-input-{roll_no}")))
        field.clear()
        field.send_keys(str(score))
        self.wait.until(EC.element_to_be_clickable((By.ID, f"score-btn-{roll_no}"))).click()

    def wait_for_average(self, roll_no: str, expected: str) -> None:
        self.wait.until(lambda driver: self.get_average_display(roll_no) == str(expected))

    def form_message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located((By.ID, "form-message"))).text

    def table_message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located((By.ID, "table-message"))).text

    def wait_for_row_absent(self, student_id: str) -> bool:
        return self.wait.until(EC.invisibility_of_element_located((By.ID, f"row-{student_id}")))

    def add_button(self):
        return self.driver.find_element(By.ID, "add-btn")
