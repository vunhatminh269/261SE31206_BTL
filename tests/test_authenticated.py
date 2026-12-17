import os
from uuid import uuid4

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from pages.schedule_page import SchedulePage


def _credentials(prefix: str) -> tuple[str, str]:
    email = os.getenv(f"TLU_LAB_{prefix}_EMAIL")
    password = os.getenv(f"TLU_LAB_{prefix}_PASSWORD")
    if not email or not password:
        pytest.skip(
            f"Set TLU_LAB_{prefix}_EMAIL and TLU_LAB_{prefix}_PASSWORD to run."
        )
    return email, password


@pytest.fixture
def member_credentials() -> tuple[str, str]:
    return _credentials("MEMBER")


@pytest.fixture
def admin_credentials() -> tuple[str, str]:
    return _credentials("ADMIN")


@pytest.fixture
def member_browser(request, member_credentials):
    return request.getfixturevalue("browser")


@pytest.fixture
def admin_browser(request, admin_credentials):
    return request.getfixturevalue("browser")


@pytest.fixture
def authenticated_browser(request, member_credentials, admin_credentials):
    return request.getfixturevalue("browser")


def test_member_can_sign_in(member_browser, base_url, member_credentials):
    LoginPage(member_browser, base_url).open().sign_in(*member_credentials)

    assert member_browser.find_element(By.TAG_NAME, "h1").text == "Phòng thực hành"


def test_admin_can_open_admin_console(admin_browser, base_url, admin_credentials):
    LoginPage(admin_browser, base_url).open().sign_in(*admin_credentials)
    admin_browser.get(f"{base_url}/admin")

    assert WebDriverWait(admin_browser, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[self::h1 and normalize-space()='Quản trị phòng lab']")
        )
    )
    assert "Yêu cầu đặt phòng" in admin_browser.page_source


@pytest.mark.skipif(
    os.getenv("TLU_LAB_ENABLE_BOOKING_TESTS") != "1",
    reason="Set TLU_LAB_ENABLE_BOOKING_TESTS=1 to create a live booking.",
)
def test_member_can_book_and_admin_can_reject(
    authenticated_browser, base_url, member_credentials, admin_credentials
):
    browser = authenticated_browser
    purpose = f"Selenium test {uuid4().hex[:12]}"
    LoginPage(browser, base_url).open().sign_in(*member_credentials)
    SchedulePage(browser).submit_booking(purpose)

    browser.find_element(By.CSS_SELECTOR, 'button[aria-label="Đăng xuất"]').click()
    WebDriverWait(browser, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[self::h1 and normalize-space()='Đăng nhập TLU Lab']")
        )
    )
    LoginPage(browser, base_url).sign_in(*admin_credentials)
    browser.get(f"{base_url}/admin")
    WebDriverWait(browser, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[self::h1 and normalize-space()='Quản trị phòng lab']")
        )
    )

    while True:
        rows = browser.find_elements(
            By.XPATH, f"//tr[.//td[normalize-space()='{purpose}']]"
        )
        if rows:
            break
        next_pages = browser.find_elements(
            By.CSS_SELECTOR, ".ant-pagination-next:not(.ant-pagination-disabled)"
        )
        if not next_pages:
            raise AssertionError("Could not find the Selenium booking in admin list.")
        active_page = browser.find_element(
            By.CSS_SELECTOR, ".ant-pagination-item-active"
        ).text
        next_pages[0].click()
        WebDriverWait(browser, 10).until(
            lambda driver: driver.find_element(
                By.CSS_SELECTOR, ".ant-pagination-item-active"
            ).text
            != active_page
        )

    rows[0].find_element(
        By.XPATH, ".//button[contains(normalize-space(.), 'Từ chối')]"
    ).click()
    confirm = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[@role='tooltip']//button[normalize-space()='Từ chối']")
        )
    )
    confirm.click()
    WebDriverWait(browser, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='Đã từ chối yêu cầu.']")
        )
    )
    assert WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//tr[.//td[normalize-space()='{purpose}']]"
                "//td[normalize-space()='Từ chối']",
            )
        )
    )
