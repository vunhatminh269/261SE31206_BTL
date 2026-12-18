import os
import time
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

load_dotenv(Path(__file__).parent / ".env")


@pytest.fixture
def base_url() -> str:
    return os.getenv("TLU_LAB_BASE_URL", "https://tlu-lab.onrender.com").rstrip("/")


@pytest.fixture
def browser():
    browser_name = os.getenv("SELENIUM_BROWSER", "edge").strip().lower()
    headless = os.getenv("SELENIUM_HEADLESS", "0").lower() not in {
        "0",
        "false",
        "no",
    }
    default_hold = "0" if headless else "5"
    try:
        hold_seconds = float(os.getenv("SELENIUM_HOLD_SECONDS", default_hold))
    except ValueError as error:
        raise ValueError(
            "SELENIUM_HOLD_SECONDS must be a non-negative number."
        ) from error
    if hold_seconds < 0:
        raise ValueError("SELENIUM_HOLD_SECONDS must be a non-negative number.")

    if browser_name == "chrome":
        options = ChromeOptions()
        driver_factory = webdriver.Chrome
    elif browser_name == "edge":
        options = EdgeOptions()
        driver_factory = webdriver.Edge
    else:
        raise ValueError("SELENIUM_BROWSER must be 'chrome' or 'edge'.")

    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-dev-shm-usage")

    driver = driver_factory(options=options)
    driver.implicitly_wait(0)
    try:
        yield driver
    finally:
        try:
            if hold_seconds:
                time.sleep(hold_seconds)
        finally:
            driver.quit()
