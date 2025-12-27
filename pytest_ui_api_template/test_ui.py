from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import pytest
from AuthPage import AuthPage
from PostPage import PostPage
from MessagePage import MessagePage
from time import sleep
import allure

@allure.epic("ВКонтакте")

@pytest.fixture
def driver():
    with allure.step("Запуск браузера Chrome"):
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        driver.maximize_window()
    yield driver
    with allure.step("Закрытие браузера"):
        driver.quit()

@allure.title("Отправка сообщения пользователю")
@allure.severity("Blocker")
@allure.description("Тест проверяет корректность открытия чата и отправки сообщения пользователю после авторизации")
@allure.feature("Message")
def test_send_message(driver):
    with allure.step("Открытие страницы авторизации"):
        auth_page = AuthPage(driver)
        auth_page.open()
    with allure.step("Переход на страницу авторизации другим способом"):
        auth_page.get_auth_page()
    with allure.step("Ввод номера телефона"):
        auth_page.get_phone_number()
    with allure.step("Отправка формы авторизации"):
        auth_page.submit_button()
    with allure.step("Ручной ввод кода из смс и прохождение капчи"):
        sleep(60)
    
    with allure.step("Открытие мессенджера"):   
        mes_page = MessagePage(driver)
        mes_page.open_messenger()
    with allure.step("Открытие чата"):
        mes_page.open_chat()
    with allure.step("Отправка сообщения"):
        mes_page.send_message()

@allure.title("Поиск существующего чата")
@allure.severity("Critical")
@allure.description("Тест проверяет, что чат находится через поиск и в него можно зайти")
@allure.feature("Find chat")   
def test_find_chat(driver):
    with allure.step("Открытие страницы авторизации"):
        auth_page = AuthPage(driver)
        auth_page.open()
    with allure.step("Переход на страницу авторизации другим способом"):
        auth_page.get_auth_page()
    with allure.step("Ввод номера телефона"):
        auth_page.get_phone_number()
    with allure.step("Отправка формы авторизации"):
        auth_page.submit_button()
    with allure.step("Ручной ввод кода из смс и прохождение капчи"):
        sleep(60)
    
    with allure.step("Открытие мессенджера"):    
        mes_page = MessagePage(driver)
        mes_page.open_messenger()
    with allure.step("Поиск и открытие чата"):
        mes_page.find_chat()

@allure.title("Создание поста с текстом")
@allure.severity("Critical")
@allure.description("Тест проверяет корректность работы функционала создания поста с текстом")
@allure.feature("Post")    
def test_create_post_with_text(driver):
    with allure.step("Открытие страницы авторизации"):
        auth_page = AuthPage(driver)
        auth_page.open()
    with allure.step("Переход на страницу авторизации другим способом"):
        auth_page.get_auth_page()
    with allure.step("Ввод номера телефона"):
        auth_page.get_phone_number()
    with allure.step("Отправка формы авторизации"):
        auth_page.submit_button()
    with allure.step("Ручной ввод кода из смс и прохождение капчи"):
        sleep(60)
    
    with allure.step("Открытие окна создания поста"):
        post_page = PostPage(driver)
        post_page.create_post()
    with allure.step("Ввести текст поста"):
        post_page.add_text()
    with allure.step("Перейти на следующую страницу"):
        post_page.next_button()
    with allure.step("Опубликовать пост"):
        post_page.publish_post()

@allure.title("Создание поста с фото")
@allure.severity("Critical")
@allure.description("Тест проверяет корректность работы функционала создания поста с фото")
@allure.feature("Post")   
def test_create_post_with_photo(driver):
    with allure.step("Открытие страницы авторизации"):
        auth_page = AuthPage(driver)
        auth_page.open()
    with allure.step("Переход на страницу авторизации другим способом"):
        auth_page.get_auth_page()
    with allure.step("Ввод номера телефона"):
        auth_page.get_phone_number()
    with allure.step("Отправка формы авторизации"):
        auth_page.submit_button()
    with allure.step("Ручной ввод кода из смс и прохождение капчи"):
        sleep(60)
    
    with allure.step("Открытие окна создания поста"):
        post_page = PostPage(driver)
        post_page.create_post()
    with allure.step("Добавление фото в пост"):
        post_page.add_photo()
    with allure.step("Переход на следующую страницу"):
        post_page.next_button()
    with allure.step("Публикация поста"):
        post_page.publish_post()

@allure.title("Создание поста с фото и аудио")
@allure.severity("Critical")
@allure.description("Тест проверяет корректность работы функционала создания поста с фото и аудио")
@allure.feature("Post")      
def test_create_post_with_music(driver):
    with allure.step("Открытие страницы авторизации"):
        auth_page = AuthPage(driver)
        auth_page.open()
    with allure.step("Переход на страницу авторизации другим способом"):
        auth_page.get_auth_page()
    with allure.step("Ввод номера телефона"):
        auth_page.get_phone_number()
    with allure.step("Отправка формы авторизации"):
        auth_page.submit_button()
    with allure.step("Ручной ввод кода из смс и прохождение капчи"):
        sleep(60)
    
    with allure.step("Открытие окна создания поста"):
        post_page = PostPage(driver)
        post_page.create_post()
    with allure.step("Добавление фото в пост"):
        post_page.add_photo()
    with allure.step("Переход на следующую страницу"):
        post_page.next_button()
    with allure.step("Добавление в пост аудио"):
        post_page.add_music()
    with allure.step("Публикация поста"):
        post_page.publish_post()
        

