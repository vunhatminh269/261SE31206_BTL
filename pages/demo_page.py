from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class DemoPage:
    def __init__(self, browser, base_url: str):
        self.browser = browser
        self.base_url = base_url

    def open(self):
        self.browser.get(f"{self.base_url}/demo")
        WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h1"))
        )
        return self

    def open_equipment_tab(self):
        tab = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[@role='tab' and .//*[normalize-space()='Thiết bị']]")
            )
        )
        tab.click()
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[self::h2 and normalize-space()='Thiết bị dùng chung']")
            )
        )

    def open_first_available_slot(self):
        slot = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.slot-open"))
        )
        slot.click()
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Đặt phòng thực hành']")
            )
        )
