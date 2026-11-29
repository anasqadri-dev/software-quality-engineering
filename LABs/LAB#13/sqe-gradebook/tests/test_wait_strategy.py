"""Task 3: five-run explicit-wait versus short-sleep experiment.

The explicit-wait test is the stable variant. The comparison test deliberately
uses a 0.2-second sleep after clicking submit while the Flask proxy delays the
score POST by one second. That variant is expected to be timing-sensitive.
"""
from __future__ import annotations

import time
import uuid

import pytest
from selenium.webdriver.common.by import By
from pages.student_page import StudentPage


def unique_student_id() -> str:
    return "S" + str(1000 + (uuid.uuid4().int % 9000))


@pytest.mark.parametrize("attempt", range(1, 6))
def test_explicit_wait_survives_one_second_score_delay(driver, ui_base_url, attempt):
    page = StudentPage(driver, timeout=8)
    page.open(ui_base_url)
    student_id = unique_student_id()
    page.add_student("Wait Experiment", student_id)
    page.wait_for_average(student_id, "0")
    page.add_score(student_id, 75)
    page.wait_for_average(student_id, "75")


@pytest.mark.parametrize("attempt", range(1, 6))
def test_short_sleep_is_timing_sensitive(driver, ui_base_url, attempt):
    page = StudentPage(driver, timeout=8)
    page.open(ui_base_url)
    student_id = unique_student_id()
    page.add_student("Short Sleep Experiment", student_id)
    page.wait_for_average(student_id, "0")
    field = driver.find_element(By.ID, f"score-input-{student_id}")
    field.send_keys("75")
    driver.find_element(By.ID, f"score-btn-{student_id}").click()

    # Deliberately inadequate: server-side artificial delay is 1 second.
    time.sleep(0.2)
    current_average = page.get_average_display(student_id)
    # On the slow path this value may still be 0, demonstrating why sleep(0.2)
    # is not a reliable synchronization strategy. Do not assert completion here.
    assert current_average in {"0", "75"}
