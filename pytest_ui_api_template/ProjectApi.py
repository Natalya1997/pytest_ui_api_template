import requests
from config import Config
import allure

class ProjectApi():
    
    def __init__(self):
        self.base_url = Config.API_URL
    
    @allure.step("Создать пост")     
    def create_post(self, owner_id: int, message: str, attachments=None):
        url = f"{self.base_url}/wall.post"
        
        payload = {
            "owner_id": owner_id,
            "message": message,
            "access_token": Config.API_TOKEN,
            "v": Config.API_VERSION
        }
        
        if attachments is not None:
            payload["attachments"] = attachments
    
        resp = requests.post(url, data = payload)
        result = resp.json()
        
        assert resp.status_code == 200, resp.text
        assert "response" in result, result
        
        post_id = result["response"]["post_id"]
        return post_id
        
    @allure.step("Редактировать пост") 
    def update_post(self, owner_id: int, post_id: int, message=None, attachments=None):
        url = f"{self.base_url}/wall.edit"
        
        payload = {
            "owner_id": owner_id,
            "post_id": post_id,
            "access_token": Config.API_TOKEN,
            "v": Config.API_VERSION
        }
        
        if message is not None:
            payload["message"] = message
        
        if attachments is not None:
            payload["attachments"] = attachments
            
        resp = requests.post(url, data=payload)
        result = resp.json()
        
        assert resp.status_code == 200, resp.text
        assert "response" in result, result
        return result["response"].get("post_id")
    
    @allure.step("Закрепить пост") 
    def pin_post(self, owner_id: int, post_id: int):
        url = f"{self.base_url}/wall.pin"
        
        payload = {
            "owner_id": owner_id,
            "post_id": post_id,
            "access_token": Config.API_TOKEN,
            "v": Config.API_VERSION
        }
        
        resp = requests.post(url, data=payload)
        result = resp.json()
        
        assert resp.status_code == 200, resp.text
        assert "response" in result, result
        return result["response"] == 1
    
    @allure.step("Написать комментарий к посту") 
    def create_post_comment(self, owner_id: int, post_id: int, message: str):
        url = f"{self.base_url}/wall.createComment"
        
        payload = {
            "owner_id": owner_id,
            "post_id": post_id,
            "message": message,
            "access_token": Config.API_TOKEN,
            "v": Config.API_VERSION
        }
        
        resp = requests.post(url, data=payload)
        result = resp.json()
        
        assert resp.status_code == 200, resp.text
        assert "response" in result, result
        return result["response"]["comment_id"]
    
    @allure.step("Удалить пост") 
    def delete_post(self, owner_id: int, post_id: int):
        url = f"{self.base_url}/wall.delete"
        
        payload = {
            "owner_id": owner_id,
            "post_id": post_id,
            "access_token": Config.API_TOKEN,
            "v": Config.API_VERSION
        }
        
        resp = requests.post(url, data=payload)
        result = resp.json()
        
        assert resp.status_code == 200, resp.text
        assert "response" in result, result
        return result["response"] == 1