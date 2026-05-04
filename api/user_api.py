import requests
import allure

from curl import URL

class UserAPI:
    
    @staticmethod
    @allure.step("Создание пользователя")
    def create_user(created_data: dict):
        return requests.post(URL.CREATING_USER, json=created_data)
    
    @staticmethod
    @allure.step("Логин пользователя")
    def login_user(login_data: dict):
        return requests.post(URL.LOGIN_PAGE, json=login_data)
    
    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(access_token: str):
        headers = {"Authorization": access_token}
        return requests.delete(URL.DELETE_USER, headers=headers)
    
    @staticmethod
    @allure.step("Получение информации о пользователе")
    def get_user_info(access_token: str):
        headers = {"Authorization": access_token}
        return requests.get(URL.GET_USER_INFO, headers=headers)

