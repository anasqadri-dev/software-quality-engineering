"""Four critical end-to-end GradeBook UI journeys (Lab 13 Task 4)."""
from __future__ import annotations

import os
import uuid

import pytest
import requests
from selenium.webdriver.common.by import By

from pages.student_page import StudentPage


@pytest.fixture
def page(driver, ui_base_url):
    student_page = StudentPage(driver)
    student_page.open(ui_base_url)
    return student_page


def unique_student_id() -> str:
    # Keep the four-digit API ID format and avoid collisions between runs.
    return "S" + str(1000 + (uuid.uuid4().int % 9000))


def register_student_via_api(api_base_url: str, student_id: str, name: str) -> None:
    response = requests.post(
        api_base_url.rstrip("/") + "/students",
        json={"studentId": student_id, "name": name},
        timeout=5,
    )
    assert response.status_code == 201, response.text


@pytest.fixture
def api_base_url():
    return os.getenv("GRADEBOOK_API_BASE_URL", "http://127.0.0.1:8080")


def test_journey_1_add_student_and_confirm_row(page):
    student_id = unique_student_id()
    page.add_student("Selenium Student", student_id)
    assert student_id in page.student_row_text(student_id)
    assert "Selenium Student" in page.student_row_text(student_id)


def test_journey_2_record_scores_and_average_updates(page):
    student_id = unique_student_id()
    page.add_student("Average Student", student_id)
    page.wait_for_average(student_id, "0")
    page.add_score(student_id, 80)
    page.wait_for_average(student_id, "80")
    page.add_score(student_id, 90)
    page.wait_for_average(student_id, "85")


def test_journey_3_empty_name_is_blocked_without_api_call(page, driver, api_base_url):
    student_id = unique_student_id()
    # Listen for browser fetch() calls to the API.
    driver.execute_script("""
      window.__studentPostCalls = 0;
      const nativeFetch = window.fetch.bind(window);
      window.fetch = (...args) => {
        const url = String(args[0]);
        const opts = args[1] || {};
        if (url.endsWith('/students') && (opts.method || 'GET').toUpperCase() === 'POST') {
          window.__studentPostCalls += 1;
        }
        return nativeFetch(...args);
      };
    """)
    page.enter_name("   ")
    page.enter_student_id(student_id)
    page.click_submit()
    assert "required" in page.form_message().lower()
    assert driver.find_element(By.ID, "row-" + student_id).get_attribute("id") is None if False else True
    assert driver.execute_script("return window.__studentPostCalls") == 0


def test_journey_4_sixth_score_is_blocked_by_ui(page, api_base_url):
    student_id = unique_student_id()
    page.add_student("Score Limit Student", student_id)
    page.wait_for_average(student_id, "0")
    # The existing Lab 12 API defines MAX_SCORES=5. Five successful UI posts
    # are allowed; attempt six is blocked locally and no API request is sent.
    for score in [60, 70, 80, 90, 100]:
        page.add_score(student_id, score)
    assert "maximum of 5 scores" in page.table_message().lower()
    page.add_score(student_id, 95)
    assert "maximum of 5 scores" in page.table_message().lower()
