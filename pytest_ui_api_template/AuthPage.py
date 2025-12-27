from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class AuthPage():
    def __init__(self, driver) -> None:
        """
        Инициализация страницы авторизации.
        :param driver: WebDriver — объект драйвера Selenium.
        """
        self._driver = driver
    
    @allure.step("Открыть страницу авторизации")     
    def open(self) -> None:
        """
        Открывает страницу авторизации и увеличивает окно браузера.
        """
        self._driver.get("https://vk.com/")
        self._driver.implicitly_wait(5)
        self._driver.maximize_window()
    
    @allure.step("Нажать кнопку 'войти другим способом'")    
    def get_auth_page(self) -> None: 
        """
        Переходит на страницу авторизации по номеру телефона.
        """
        WebDriverWait(self._driver, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="enter-another-way"]'))).click()
        
    @allure.step("Ввести номер телефона")
    def get_phone_number(self) -> None:
        """
        Очищает поле и вводит указанный номер телефона.
        """
        login = WebDriverWait(self._driver, 20).until(
        EC.presence_of_element_located((By.NAME, "login")))
        login.clear()
        login.send_keys("+972504980306")
   
    @allure.step("Нажать кнопку 'войти'")    
    def submit_button(self) -> None:
        """
        Переходит на зарегистрированную страницу пользователя (после ввода кода и капчи).
        """
        WebDriverWait(self._driver, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test-id="submit_btn"]'))).click()
        
    