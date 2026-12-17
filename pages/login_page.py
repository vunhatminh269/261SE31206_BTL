from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    def __init__(self, browser, base_url: str):
        self.browser = browser
        self.base_url = base_url

    def open(self):
        self.browser.get(self.base_url)
        WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[self::h1 and normalize-space()='Đăng nhập TLU Lab']")
            )
        )
        return self

    def sign_in(self, email: str, password: str):
        wait = WebDriverWait(self.browser, 15)
        email_input = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
        )
        password_input = self.browser.find_element(
            By.CSS_SELECTOR, "input[type='password']"
        )
        email_input.send_keys(email)
        password_input.send_keys(password)
        self.browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".user-label"))
        )
        return self

    def show_microsoft_notice(self):
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Đăng nhập bằng Microsoft']")
            )
        )
        button.click()
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='Tính năng đang phát triển']")
            )
        )
