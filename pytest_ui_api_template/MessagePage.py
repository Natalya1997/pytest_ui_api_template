from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class MessagePage():
    def __init__(self, driver) -> None:
        """
        Инициализация страницы.
        :param driver: WebDriver — объект драйвера Selenium.
        """
        self._driver = driver
    
    @allure.step("Нажать на кнопку 'Мессенджер'")    
    def open_messenger(self) -> None:
        """
        Переходит на страницу с чатами.
        """
        WebDriverWait(self._driver, 40).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="leftmenuitem-counter"]'))).click()
    
    @allure.step("Открыть чат из списка")
    def open_chat(self) -> None:
        """
        Открывает второй чат из списка.
        """
        chats = WebDriverWait(self._driver, 40).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, 'button.ConvoListItem--click')))
        chats[1].click()
    
    @allure.step("Отправить сообщение в чат")   
    def send_message(self) -> None:
        """
        Отправляет указанное сообщение в выбранный чат.
        """
        WebDriverWait(self._driver, 40).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'span[role="textbox"]'))).send_keys("Привет!")
        WebDriverWait(self._driver, 40).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'button[aria-label="Отправить сообщение"]'))).click()
    
    @allure.step("Найти чат через поиск")    
    def find_chat(self) -> None:
        """
        Находит чат по указанным параметрам и заходит в него.
        """
        WebDriverWait(self._driver, 40).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'input[aria-label="Поиск по чатам и сообщениям"]'))).send_keys("Станислав Нестеров")
        WebDriverWait(self._driver, 40).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'button.SearchResult'))).click()