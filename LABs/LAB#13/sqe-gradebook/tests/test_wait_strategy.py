"""Task 3: exercise a deliberate one-second delayed UI score submission."""
from __future__ import annotations
import uuid
import pytest
from pages.student_page import StudentPage

@pytest.mark.parametrize("attempt", range(1, 6))
def test_explicit_wait_survives_one_second_score_delay(driver, ui_base_url, attempt):
    page = StudentPage(driver, timeout=8)
    page.open(ui_base_url)
    student_id = "S" + str(1000 + (uuid.uuid4().int % 9000))
    page.add_student("Wait Experiment", student_id)
    page.wait_for_average(student_id, "0")
    page.add_score(student_id, 75)
    page.wait_for_average(student_id, "75")
