import allure
import pytest

from api.user_api import UserAPI
from data import ERROR_MESSAGES
from generators import generate_created_user_dict


class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешного создания пользователя со случайными уникальными данными")
    def test_create_unique_user_success(self):
        with allure.step("Генерируем данные для нового пользователя"):
            user_data = generate_created_user_dict()
        
        with allure.step("Отправляем запрос на создание пользователя"):
            response = UserAPI.create_user(created_data=user_data)
        
        with allure.step("Проверяем успешное создание"):
            assert response.status_code == 200
            response_json = response.json()
            assert response_json['user']['email'] == user_data["email"].lower()
            assert response_json['user']['name'] == user_data["name"]
        
        with allure.step("Удаляем созданного пользователя"):
            access_token = response_json.get("accessToken")
            if access_token:
                UserAPI.delete_user(access_token)

    @allure.title("Создание пользователя, который уже зарегистрирован")
    @allure.description("Проверка, что нельзя создать пользователя с уже существующими данными")
    def test_create_user_already_registered(self):
        with allure.step("Создаем пользователя"):
            user_data = generate_created_user_dict()
            create_response = UserAPI.create_user(created_data=user_data)
            assert create_response.status_code == 200
            access_token = create_response.json().get("accessToken")
        
        with allure.step("Пытаемся создать такого же пользователя повторно"):
            response = UserAPI.create_user(created_data=user_data)
        
        with allure.step("Проверяем ошибку 403"):
            assert response.status_code == 403
            assert response.json().get("message") == ERROR_MESSAGES["user_already_exists"]
        
        with allure.step("Удаляем пользователя"):
            if access_token:
                UserAPI.delete_user(access_token)

    @allure.title("Создание пользователя без заполнения обязательных полей")
    @allure.description("Проверка, что нельзя создать пользователя, если не заполнены обязательные поля")
    @pytest.mark.parametrize("missing_field,user_data", [
        ("email", {"email": "", "password": "test123", "name": "Test User"}),
        ("password", {"email": "test@test.com", "password": "", "name": "Test User"}),
        ("name", {"email": "test@test.com", "password": "test123", "name": ""}),
    ])
    def test_create_user_missing_required_field(self, missing_field, user_data):
        with allure.step(f"Пытаемся создать пользователя без поля '{missing_field}'"):
            response = UserAPI.create_user(created_data=user_data)
        
        with allure.step("Проверяем, что получили ошибку 403"):
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
        
        with allure.step("Проверяем сообщение об ошибке"):
            response_json = response.json()
            error_message = response_json.get("message", "")
            assert error_message == ERROR_MESSAGES["insufficient_data"], \
                f"Expected '{ERROR_MESSAGES['insufficient_data']}', got '{error_message}'"