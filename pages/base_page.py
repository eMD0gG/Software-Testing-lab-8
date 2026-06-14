from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Базовый класс для всех страниц. Содержит методы для работы с элементами."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30, poll_frequency=0.5)

    def find_element(self, locator):
        """Найти видимый элемент на странице."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        """Найти все элементы по локатору."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Кликнуть по кликабельному элементу."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        """Очистить поле и ввести текст."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Получить текст элемента."""
        return self.find_element(locator).text

    def is_element_present(self, locator, timeout=5):
        """Проверить, присутствует ли элемент на странице."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self):
        """Получить текущий URL."""
        return self.driver.current_url

    def _dismiss_cookie_consent(self):
        """Закрыть cookie-баннер если он появился."""
        try:
            from selenium.webdriver.common.by import By
            consent = self.driver.find_element(
                By.CSS_SELECTOR, "button.fc-cta-consent"
            )
            consent.click()
            import time
            time.sleep(0.5)
        except Exception:
            pass
