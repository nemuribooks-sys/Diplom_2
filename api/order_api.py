import requests
import allure

from curl import URL

class OrderAPI:
    
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(ingredients, access_token=None):
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        payload = {"ingredients": ingredients}
        return requests.post(URL.CREATING_ORDER, json=payload, headers=headers)

    @staticmethod
    @allure.step("Получение заказов пользователя")
    def get_user_orders(access_token):
        headers = {"Authorization": access_token}
        return requests.get(URL.GET_USER_ORDERS, headers=headers)

    @staticmethod
    @allure.step("Получение списка ингредиентов")
    def get_ingredients():
        return requests.get(URL.GET_INGREDIENTS)