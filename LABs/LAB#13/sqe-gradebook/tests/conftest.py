"""Shared pytest fixtures for Selenium UI tests."""
from __future__ import annotations

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions


@pytest.fixture
def ui_base_url():
    return os.getenv("GRADEBOOK_UI_BASE_URL", "http://127.0.0.1:5000")


@pytest.fixture
def headless():
    return os.getenv("SELENIUM_HEADLESS", "false").lower() in {"1", "true", "yes"}


@pytest.fixture
def driver(headless):
    options = ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)  # Use explicit waits in Page Objects.
    yield browser
    browser.quit()
