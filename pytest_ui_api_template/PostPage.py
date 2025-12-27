from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class PostPage():
    def __init__(self, driver) -> None:
        """
        Инициализация страницы.
        :param driver: WebDriver — объект драйвера Selenium.
        """
        self._driver = driver
    
    @allure.step("Нажать на кнопку 'создать пост'")    
    def create_post(self) -> None:
        """
        Открывает вкладку для публикации поста.
        """
        WebDriverWait(self._driver, 40).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_create_post_button"]'))).click()
    
    @allure.step("Ввести текст")    
    def add_text(self) -> None:
        """
        Вводит в поле указанный текст.
        """
        WebDriverWait(self._driver, 40).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[data-testid="posting_base_screen_input_message"]'))).send_keys("Хороший день!")
    
    @allure.step("Нажать на кнопку 'далее'")   
    def next_button(self) -> None: 
        """
        Переходит на следующую страницу для заполнения данных к посту.
        """
        WebDriverWait(self._driver, 40).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_base_screen_next"]'))).click()
    
    @allure.step("Нажать на кнопку 'опубликовать'")     
    def publish_post(self) -> None: 
        """
        Публикует созданный пост в ленте.
        """
        WebDriverWait(self._driver, 40).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_submit_button"]'))).click()
    
    @allure.step("Добавить фотографию в пост")     
    def add_photo(self) -> None:
        """
        Добавляет первую фотографию из списка в пост.
        """
        wait = WebDriverWait(self._driver, 40)
        wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_base_screen_select_from_vk"]'))).click()
        wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_base_screen_select_photo_vk"]'))).click()
        photos = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '[data-testid="posting_photo_picker_photos_item"]')))
        photos[0].click()
        wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_photo_picker_footer_submit_button"]'))).click()
    
    @allure.step("Добавить музыку в пост")     
    def add_music(self) -> None:
        """
        Добавляет в пост первую аудиозапись из списка.
        """
        wait = WebDriverWait(self._driver, 40)
        wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_audio_select_audio_cell"]'))).click()
        songs = wait.until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, '[data-testid="posting_audio_audio_track_row"]')))
        songs[2].click()
        wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[data-testid="posting_audio_attach_audio_button"]'))).click()