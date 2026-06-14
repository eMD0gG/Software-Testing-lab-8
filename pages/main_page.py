from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.search_results_page import SearchResultsPage
from pages.article_page import ArticlePage
from pages.hubs_page import HubsPage


class MainPage(BasePage):
    """Главная страница Хабра — https://habr.com/ru/"""

    SEARCH_BUTTON = (By.CSS_SELECTOR, "a.tm-header-user-menu__search")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input.tm-search__input")
    LOGO = (By.CSS_SELECTOR, "a.tm-header__logo")

    NAV_MENU = (By.CSS_SELECTOR, "div.tm-header-user-menu")
    HUBS_LINK = (By.CSS_SELECTOR, "a.footer-menu__item-link[href*='/ru/hubs/']")
    FILTER_BUTTONS = (By.CSS_SELECTOR, "button.tm-navigation-filters-spoiler__button")

    ARTICLE_CARD = (By.CSS_SELECTOR, "article.tm-articles-list__item")
    ARTICLE_TITLE_LINK = (By.CSS_SELECTOR, "h2 a.tm-title__link")
    FIRST_ARTICLE = (By.CSS_SELECTOR, "article.tm-articles-list__item:first-child h2 a")

    POPULAR_SECTION = (By.CSS_SELECTOR, "div.tm-articles-list")
    POPULAR_ARTICLES = (By.CSS_SELECTOR, "article.tm-articles-list__item")

    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get("https://habr.com/ru/")
        self.wait.until(EC.presence_of_element_located(self.NAV_MENU))

    def search(self, keyword):
        """Ввести запрос в поиск и отправить."""
        # Закрываем cookie-баннер если есть
        self._dismiss_cookie_consent()

        # Открываем поисковый оверлей
        search_btn = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        )
        search_btn.click()

        # Ждём появления поля ввода
        search_input = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_INPUT)
        )
        search_input.clear()
        search_input.send_keys(keyword)
        search_input.submit()

        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        return SearchResultsPage(self.driver)

    def click_logo(self):
        """Кликнуть по логотипу."""
        self._dismiss_cookie_consent()
        self.click(self.LOGO)
        return self

    def click_first_article(self):
        """Кликнуть на первую статью в ленте."""
        self._dismiss_cookie_consent()
        first = self.wait.until(
            EC.element_to_be_clickable(self.FIRST_ARTICLE)
        )
        first.click()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        return ArticlePage(self.driver)

    def navigate_to_hubs(self):
        """Перейти в раздел «Хабы»."""
        self._dismiss_cookie_consent()
        link = self.wait.until(
            EC.element_to_be_clickable(self.HUBS_LINK)
        )
        self.driver.execute_script("arguments[0].scrollIntoView();", link)
        link.click()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        return HubsPage(self.driver)

    def get_article_cards(self):
        """Получить список карточек статей."""
        return self.find_elements(self.ARTICLE_CARD)

    def is_nav_menu_present(self):
        """Проверить наличие навигационного меню."""
        return self.is_element_present(self.NAV_MENU)

    def is_popular_section_present(self):
        """Проверить наличие блока со статьями."""
        return self.is_element_present(self.POPULAR_SECTION)

    def get_popular_articles_count(self):
        """Получить количество статей в ленте."""
        articles = self.find_elements(self.POPULAR_ARTICLES)
        return len(articles)

    def has_filter_buttons(self):
        """Проверить наличие кнопок фильтрации."""
        return self.is_element_present(self.FILTER_BUTTONS, timeout=5)
