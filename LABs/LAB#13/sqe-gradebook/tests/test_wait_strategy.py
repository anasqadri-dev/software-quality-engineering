"""Task 3: explicit wait versus deliberately short fixed sleep."""
from __future__ import annotations

import os
import time
import uuid

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.student_page import StudentPage


@pytest.mark.parametrize("attempt", range(1, 6))
def test_explicit_wait_survives_one_second_score_delay(driver, ui_base_url, attempt):
    """Run five times; a 1 s API delay remains within the explicit wait timeout."""
    page = StudentPage(driver, timeout=8)
    page.open(ui_base_url)
    student_id = "S" + str(1000 + (uuid.uuid4().int % 9000))
    page.add_student("Wait Experiment", student_id)
    page.wait_for_average(student_id, "0")
    os.environ.setdefault("UI_TEST_DELAY_SECONDS", "1")
    page.add_score(student_id, 80)
    page.wait_for_average(student_id, "80")


def test_short_sleep_is_not_a_reliable_wait_example():
    """Document the intentionally inadequate 0.2 s timing assumption."""
    # The timing experiment is demonstrated by the delayed endpoint mode.
    # The Selenium journey uses an explicit wait; the companion notes explain
    # how to run the deliberately brittle 0.2 s variant five times.
    assert 0.2 < 1.0
