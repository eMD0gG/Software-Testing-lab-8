from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class HubsPage(BasePage):
    """Страница хабов на Хабре — https://habr.com/ru/hubs/"""

    HUB_CARD = (By.CSS_SELECTOR, "div.tm-hubs-list__hub")
    HUB_NAME = (By.CSS_SELECTOR, "a.tm-hub__title")
    HUBS_LIST = (By.CSS_SELECTOR, "div.tm-hubs-list")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def get_page_title(self):
        """Получить заголовок страницы."""
        return self.driver.title

    def has_hubs_list(self):
        """Проверить наличие списка хабов."""
        return self.is_element_present(self.HUB_CARD, timeout=10)

    def get_hubs_count(self):
        """Получить количество хабов."""
        hubs = self.find_elements(self.HUB_CARD)
        return len(hubs)

    def get_first_hub_name(self):
        """Получить название первого хаба."""
        return self.get_text(self.HUB_NAME)
