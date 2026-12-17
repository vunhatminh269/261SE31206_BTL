from selenium.webdriver.common.by import By

from pages.demo_page import DemoPage


def test_demo_schedule_is_visible(browser, base_url):
    DemoPage(browser, base_url).open()

    assert browser.find_element(By.TAG_NAME, "h1").text == "Phòng thực hành"
    assert "Lịch mẫu" in browser.page_source
    assert "Lab 301" in browser.page_source
    assert browser.find_element(
        By.CSS_SELECTOR,
        '.calendar-scroll[aria-label="Các ca thực hành trong tuần"] table.calendar',
    )


def test_demo_equipment_tab_shows_catalog(browser, base_url):
    DemoPage(browser, base_url).open().open_equipment_tab()

    assert "Bộ Arduino Uno" in browser.page_source
    assert "Máy chiếu" in browser.page_source


def test_demo_booking_is_read_only(browser, base_url):
    DemoPage(browser, base_url).open().open_first_available_slot()

    assert browser.find_element(
        By.XPATH, "//*[normalize-space()='Bạn đang xem lịch mẫu.']"
    )
    assert browser.find_element(
        By.XPATH, "//a[normalize-space()='Về trang đăng nhập']"
    )
    assert browser.find_element(By.CSS_SELECTOR, ".ant-drawer textarea").get_attribute(
        "disabled"
    )
