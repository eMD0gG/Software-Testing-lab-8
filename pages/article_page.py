from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ArticlePage(BasePage):
    """Страница статьи на Хабре."""

    ARTICLE_TITLE = (By.CSS_SELECTOR, "h1.tm-title")
    ARTICLE_AUTHOR = (By.CSS_SELECTOR, "a.tm-user-info__username")
    ARTICLE_DATE = (By.CSS_SELECTOR, "time")
    ARTICLE_RATING = (By.CSS_SELECTOR, "span.tm-votes-meter__value")
    ARTICLE_BODY = (By.CSS_SELECTOR, "div.article-body")
    ARTICLE_TAGS = (By.CSS_SELECTOR, "a.tm-tags-list__link")
    LOGO = (By.CSS_SELECTOR, "a.tm-header__logo")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.presence_of_element_located(self.ARTICLE_TITLE))

    def get_title(self):
        """Получить заголовок статьи."""
        return self.get_text(self.ARTICLE_TITLE)

    def get_author(self):
        """Получить имя автора статьи."""
        if self.is_element_present(self.ARTICLE_AUTHOR, timeout=5):
            return self.get_text(self.ARTICLE_AUTHOR)
        return None

    def get_date(self):
        """Получить дату публикации."""
        if self.is_element_present(self.ARTICLE_DATE, timeout=5):
            return self.get_text(self.ARTICLE_DATE)
        return None

    def has_rating(self):
        """Проверить наличие рейтинга."""
        return self.is_element_present(self.ARTICLE_RATING, timeout=5)

    def has_body(self):
        """Проверить наличие текста статьи."""
        return self.is_element_present(self.ARTICLE_BODY, timeout=5)

    def has_tags(self):
        """Проверить наличие тегов."""
        return self.is_element_present(self.ARTICLE_TAGS, timeout=5)

    def click_logo(self):
        """Кликнуть по логотипу для возврата на главную."""
        from pages.main_page import MainPage
        self._dismiss_cookie_consent()
        self.click(self.LOGO)
        return MainPage(self.driver)
