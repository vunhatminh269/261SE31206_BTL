from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class SchedulePage:
    def __init__(self, browser):
        self.browser = browser

    def submit_booking(self, purpose: str):
        wait = WebDriverWait(self.browser, 15)
        slot = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.slot-open"))
        )
        slot.click()

        drawer = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".ant-drawer"))
        )
        purpose_input = drawer.find_element(By.CSS_SELECTOR, "textarea")
        purpose_input.send_keys(purpose)
        drawer.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Đã gửi yêu cầu đặt phòng.']")
            )
        )
