from ProjectApi import ProjectApi
import allure


@allure.title("Создание поста")
@allure.severity("Blocker")
@allure.description("Тест проверяет успешное создание поста по заданным параметрам")
@allure.feature("Post")
def test_create_post():
    api = ProjectApi()
    
    with allure.step("Создание поста"):
        post_id = api.create_post(owner_id=203757579,
                                message="Beautiful view",
                                attachments="photo203757579_457245662")
    with allure.step("Проверка, что post_id получен"):
        assert post_id is not None

@allure.title("Редактирование поста")
@allure.severity("Critical")
@allure.description("Тест проверяет успешное редактирование существующего поста")
@allure.feature("Post")
def test_edit_post():
    api = ProjectApi()
    
    with allure.step("Создание поста"):
        post_id = api.create_post(owner_id=203757579, message="Beautiful view", attachments="photo203757579_457245662")
    with allure.step("Проверка, что post_id получен"):   
        assert post_id is not None
    with allure.step("Редактирование поста"):
        updated_post_id = api.update_post(owner_id=203757579, post_id=post_id, message="Nature", attachments="photo203757579_457245662")
    with allure.step("Проверка, что пост отредактирован"):   
        assert updated_post_id == post_id

@allure.title("Закрепление поста")
@allure.severity("Normal")
@allure.description("Тест проверяет закрепление поста на стене")
@allure.feature("Post")  
def test_pin_post():
    api = ProjectApi()
    
    with allure.step("Создание поста"):
        post_id = api.create_post(owner_id=203757579, message="Calm")
    with allure.step("Проверка, что post_id получен"): 
        assert post_id is not None
    with allure.step("Закрепление поста"):     
        result = api.pin_post(owner_id=203757579, post_id=post_id)
    with allure.step("Проверка успешного закрепления"): 
        assert result is True

@allure.title("Создание комментария к посту")
@allure.severity("Critical")
@allure.description("Тест проверяет успешное создание комментария к посту")
@allure.feature("Post")          
def test_create_comment():
    api = ProjectApi()
    
    with allure.step("Создание поста"):
        post_id = api.create_post(owner_id=203757579, message="Lake")
    with allure.step("Проверка, что post_id получен"): 
        assert post_id is not None
    with allure.step("Создание комментария к посту"):    
        comment_id = api.create_post_comment(owner_id=203757579, post_id=post_id, message="Fabulous")
    with allure.step("Проверка, что comment_id получен"):  
        assert comment_id is not None

@allure.title("Удаление поста")
@allure.severity("Critical")
@allure.description("Тест проверяет успешное удаление существущего поста")
@allure.feature("Post")        
def test_delete_post():
    api = ProjectApi()
    
    with allure.step("Создание поста"):
        post_id = api.create_post(owner_id=203757579, message="Calm")
    with allure.step("Проверка, что post_id получен"):
        assert post_id is not None
    with allure.step("Удаление поста"):    
        result = api.delete_post(owner_id=203757579, post_id=post_id)
    with allure.step("Проверка, что пост успешно удален"):
        assert result is True