"""Four critical end-to-end GradeBook UI journeys (Lab 13 Task 4)."""
from __future__ import annotations
import os, uuid
import pytest
from selenium.webdriver.common.by import By
from pages.student_page import StudentPage

@pytest.fixture
def page(driver, ui_base_url):
    result = StudentPage(driver)
    result.open(ui_base_url)
    return result

def unique_student_id():
    return "S" + str(1000 + (uuid.uuid4().int % 9000))

def test_journey_1_add_student_and_confirm_row(page):
    student_id = unique_student_id()
    page.add_student("Selenium Student", student_id)
    row = page.student_row_text(student_id)
    assert student_id in row and "Selenium Student" in row

def test_journey_2_record_scores_and_average_updates(page):
    student_id = unique_student_id()
    page.add_student("Average Student", student_id)
    page.wait_for_average(student_id, "0")
    page.add_score(student_id, 80)
    page.wait_for_average(student_id, "80")
    page.add_score(student_id, 90)
    page.wait_for_average(student_id, "85")

def test_journey_3_empty_name_is_blocked_without_api_call(page, driver):
    student_id = unique_student_id()
    driver.execute_script("""
      window.__studentPostCalls = 0;
      const nativeFetch = window.fetch.bind(window);
      window.fetch = (...args) => {
        const url = String(args[0]), opts = args[1] || {};
        if (url.endsWith('/students') && (opts.method || 'GET').toUpperCase() === 'POST')
          window.__studentPostCalls += 1;
        return nativeFetch(...args);
      };
    """)
    page.enter_name("   ")
    page.enter_student_id(student_id)
    page.click_submit()
    assert "required" in page.form_message().lower()
    assert driver.execute_script("return window.__studentPostCalls") == 0
    assert driver.find_elements(By.ID, "row-" + student_id) == []

def test_journey_4_sixth_score_is_blocked_by_ui(page, driver):
    student_id = unique_student_id()
    page.add_student("Score Limit Student", student_id)
    page.wait_for_average(student_id, "0")
    for score in [60, 70, 80, 90, 100]:
        page.add_score(student_id, score)
    driver.execute_script("""
      window.__scorePostCalls = 0;
      const nativeFetch = window.fetch.bind(window);
      window.fetch = (...args) => {
        if (String(args[0]).includes('/scores') &&
            ((args[1] || {}).method || 'GET').toUpperCase() === 'POST')
          window.__scorePostCalls += 1;
        return nativeFetch(...args);
      };
    """)
    page.add_score(student_id, 95)
    assert "maximum of 5 scores" in page.table_message().lower()
    assert driver.execute_script("return window.__scorePostCalls") == 0
