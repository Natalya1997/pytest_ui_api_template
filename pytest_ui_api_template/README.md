Final Project VK Autotests (API + UI)

Проект использует следующие технологии и синтаксис:

1. **Python**: Основной язык программирования для написания тестов.
2. **Selenium**: Библиотека для автоматизации взаимодействия с веб-браузером.
3. **Pytest**: Фреймворк для написания и запуска тестов.
4. **Allure**: Инструмент для генерации отчетов о выполнении тестов.

### Форматирование кода

- Код форматируется в соответствии с PEP 8 (стиль написания кода на Python).
- Используются docstrings для документирования методов и функций.
- Все шаги теста размечаются с помощью `@allure.step` или `with allure.step` для улучшения читаемости отчетов.
- Всем тестами проставлены декораторы: `@allure.title`, `@allure.description`, `@allure.feature`, `@allure.severity`.
- Все методы классов содержат информацию о типах параметров и возвращаемых значений.


### Шаги
1. Склонировать проект 'git clone https://github.com/имя_пользователя/
   pytest_ui_api_template.git'
2. Установить зависимости
3. Запустить тесты 'pytest'
4. Сформировать отчет

### Стек:
- pytest
- selenium (UI)
- requests (API)
- allure
- config

### Струткура:
- ./test - тесты
- ./pages - описание страниц
- ./api - хелперы для работы с API

### Библиотеки
- pyp install pytest
- pip install selenium
- pip install webdriver-manager
- pip install requests
- pip install allure-pytest

### Запуск API тестов

- pytest test_api.py

### Запуск UI тестов

- pytest test_ui.py

### Запуск тестов для формирования отчета Allure

1. Установите необходимые зависимости:

- pip install -r requirements.txt


2. Запустите тесты с генерацией отчета Allure:

- pytest --alluredir=./allure-results
   

## Просмотр сформированного отчета Allure

- allure serve ./allure-results

### Ссылка на финальный проект по ручному тестированию

https://awesome789.yonote.ru/doc/finalnyj-proekt-po-ruchnomu-testirovaniyu-Gn8NBdInAj

