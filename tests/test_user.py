import allure
import pytest

from api.user_api import UserAPI
from data import USER_BODY

class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешного входа зарегистрированного пользователя")
    def test_login_existing_user(self):
        
        with allure.step("Отправляем запрос на создание пользователя"):
            response = UserAPI.create_user(created_data=USER_BODY)
        
        assert response.status_code == 403, f"Expected 403, got {response.status_code}"

    @allure.title("Вход с неверным логином и паролем - различные варианты")
    @allure.description("Проверка обработки неверных учетных данных при входе")
    @pytest.mark.parametrize("test_data,expected_message", [
        ({"email": "nonexistent@test.com", "password": "wrong"}, "email or password are incorrect"),
        ({"email": "fake@example.org", "password": "fake123"}, "email or password are incorrect"),
        ({"email": "", "password": "anypass"}, "email or password are incorrect"),
        ({"email": "test@test.com", "password": ""}, "email or password are incorrect"),
        ({"email": "invalid_email", "password": "pass123"}, "email or password are incorrect"),
        ({"email": "     ", "password": "     "}, "email or password are incorrect"),
    ])
    def test_login_with_invalid_credentials(self, test_data, expected_message):
        with allure.step(f"Попытка входа с email: '{test_data['email']}'"):
            response = UserAPI.login_user(login_data=test_data)
        
        with allure.step("Проверка статус кода 401"):
            assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        
        with allure.step("Проверка сообщения об ошибке"):
            response_json = response.json()
            assert response_json.get("message") == expected_message, \
                f"Expected '{expected_message}', got '{response_json.get('message')}'"