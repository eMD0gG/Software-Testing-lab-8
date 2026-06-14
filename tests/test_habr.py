import allure
from pages.main_page import MainPage
from pages.article_page import ArticlePage


@allure.feature("Habr тестирование")
class TestHabr:
    @allure.story("Поиск")
    @allure.title("TC-01: Поиск статьи по ключевому слову")
    def test_search_existing(self, driver):
        main = MainPage(driver)
        results = main.search("Python")
        assert results.has_results(), "Результаты поиска не отображаются"
        title = results.get_first_result_title()
        assert title, "Заголовок первого результата пуст"

    @allure.story("Поиск")
    @allure.title("TC-02: Поиск несуществующего запроса")
    def test_search_nonexistent(self, driver):
        main = MainPage(driver)
        results = main.search("asdfgqwret12345xyz")
        assert results.has_no_results(), "Не появилось сообщение об отсутствии результатов"

    @allure.story("Содержимое")
    @allure.title("TC-03: Переход на статью из ленты")
    def test_open_article_from_feed(self, driver):
        main = MainPage(driver)
        article = main.click_first_article()
        title = article.get_title()
        assert title, "Заголовок статьи не загрузился"
        assert len(title) > 3, f"Заголовок слишком короткий: '{title}'"

    @allure.story("Навигация")
    @allure.title("TC-04: Переход в раздел «Хабы»")
    def test_navigate_to_hubs(self, driver):
        main = MainPage(driver)
        hubs = main.navigate_to_hubs()
        assert hubs.has_hubs_list(), "Список хабов не загрузился"
        count = hubs.get_hubs_count()
        assert count > 0, "Количество хабов равно 0"

    @allure.story("Содержимое")
    @allure.title("TC-05: Проверка карточки статьи")
    def test_article_card_content(self, driver):
        main = MainPage(driver)
        article = main.click_first_article()

        title = article.get_title()
        assert title, "Заголовок статьи отсутствует"

        assert article.has_rating(), "Рейтинг статьи не отображается"

        assert article.has_body(), "Текст статьи не отображается"

    @allure.story("Навигация")
    @allure.title("TC-06: Возврат на главную через логотип")
    def test_logo_returns_home(self, driver):
        main = MainPage(driver)
        article = main.click_first_article()
        main = article.click_logo()

        current_url = driver.current_url
        assert "habr.com" in current_url, f"Не вернулись на Хабр, текущий URL: {current_url}"

    @allure.story("Интерфейс")
    @allure.title("TC-07: Проверка навигационного меню")
    def test_navigation_menu(self, driver):
        main = MainPage(driver)
        assert main.is_nav_menu_present(), "Навигационное меню не найдено"

    @allure.story("Интерфейс")
    @allure.title("TC-08: Фильтрация по рейтингу")
    def test_filter_buttons_present(self, driver):
        main = MainPage(driver)
        assert main.has_filter_buttons(), "Кнопки фильтрации не найдены"

    @allure.story("Содержимое")
    @allure.title("TC-09: Проверка блока «Популярное»")
    def test_popular_section(self, driver):
        main = MainPage(driver)
        assert main.is_popular_section_present(), "Блок со статьями не найден"
        count = main.get_popular_articles_count()
        assert count > 0, "Статьи в блоке отсутствуют"

    @allure.story("Поиск")
    @allure.title("TC-10: Открытие статьи из поиска")
    def test_open_article_from_search(self, driver):
        main = MainPage(driver)
        results = main.search("JavaScript")
        assert results.has_results(), "Результаты поиска не найдены"

        article = results.click_first_result()
        title = article.get_title()
        assert title, "Статья не открылась"
        assert len(title) > 3, f"Заголовок статьи слишком короткий: '{title}'"
