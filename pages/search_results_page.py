from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.article_page import ArticlePage


class SearchResultsPage(BasePage):
    """Страница результатов поиска на Хабре."""

    SEARCH_INPUT = (By.CSS_SELECTOR, "input.tm-search__input")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "article.tm-articles-list__item")
    FIRST_RESULT_TITLE = (By.CSS_SELECTOR, "h2 a.tm-title__link")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def get_first_result_title(self):
        """Получить заголовок первого результата."""
        self.wait.until(
            EC.presence_of_element_located(self.FIRST_RESULT_TITLE)
        )
        return self.get_text(self.FIRST_RESULT_TITLE)

    def click_first_result(self):
        """Кликнуть на первый результат."""
        self.click(self.FIRST_RESULT_TITLE)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        return ArticlePage(self.driver)

    def has_no_results(self):
        """Проверить, что результатов нет."""
        return not self.has_results()

    def get_results_count(self):
        """Получить количество результатов."""
        results = self.find_elements(self.SEARCH_RESULTS)
        return len(results)

    def has_results(self):
        """Проверить, что есть результаты."""
        return self.is_element_present(self.SEARCH_RESULTS, timeout=10)
