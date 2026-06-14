# Автоматическое тестирование Хабра (habr.com)

Проект с автоматизированными тестами сайта **Хабр** ([https://habr.com/](https://habr.com/)).

## Технологии

| Технология | Назначение |
|------------|------------|
| Python | Язык программирования |
| Selenium | Автоматизация браузера (встроенный Selenium Manager для chromedriver) |
| pytest | Тестовый фреймворк |
| allure-pytest | Генерация отчётов |

## Запуск тестов

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Запуск тестов

```bash
pytest tests/ --alluredir=allure-results
```

### 3. Генерация и просмотр Allure-отчёта

```bash
allure serve allure-results
```
