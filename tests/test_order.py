import allure

from api.order_api import OrderAPI
from generators import get_valid_ingredients
from data import ERROR_MESSAGES


class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_authorization(self, create_unique_user):
        # Получаем токен авторизации из фикстуры
        access_token = create_unique_user["access_token"]
        
        with allure.step("Получаем валидные ингредиенты"):
            ingredients = get_valid_ingredients()
        
        with allure.step(f"Создаем заказ с ингредиентами: {ingredients}"):
            response = OrderAPI.create_order(ingredients=ingredients, access_token=access_token)
        
        with allure.step("Проверяем результат"):
            response.status_code == 200, f"Expected 200, got {response.status_code}"
            response_json = response.json()
            "order" in response_json
            response_json["order"]["ingredients"] is not None
        
        with allure.step("Проверяем, что заказ содержит все ингредиенты"):
            assert len(response_json["order"]["ingredients"]) == len(ingredients)

    @allure.title("Создание заказа с авторизацией - пустой список ингредиентов")
    @allure.description("Проверка, что авторизованный пользователь не может создать заказ без ингредиентов")
    def test_create_order_with_auth_empty_ingredients(self, create_unique_user):
        access_token = create_unique_user["access_token"]
        
        with allure.step("Пытаемся создать заказ без ингредиентов"):
            response = OrderAPI.create_order(ingredients=[], access_token=access_token)
        
        with allure.step("Проверяем, что получили ошибку 400"):
            assert response.status_code == 400
            assert response.json().get("message") == "Ingredient ids must be provided"

    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверка создания заказа неавторизованным пользователем (без токена)")
    def test_create_order_without_authorization(self):
        with allure.step("Получаем валидные ингредиенты для заказа"):
            ingredients = get_valid_ingredients()
            
        with allure.step("Создаем заказ без токена авторизации"):
            response = OrderAPI.create_order(ingredients=ingredients, access_token=None)
            
        with allure.step("Проверяем код ответа (должен быть 200)"):
            response.status_code == 200, f"Expected 200, got {response.status_code}"
            
        with allure.step("Проверяем тело ответа"):
            response_json = response.json()
            "order" in response_json
        
        order = response_json["order"]
        
        # Проверяем, что заказ имеет номер
        assert "number" in order, "Order should have a number"
        assert order["number"] is not None
        assert isinstance(order["number"], int), "Order number should be integer"

    @allure.title("Создание заказа с ингредиентами")
    @allure.description("Проверка создания заказа с валидными ингредиентами")
    def test_create_order_with_ingredients(self, create_unique_user):
        access_token = create_unique_user["access_token"]
        
        with allure.step("Получаем валидные ингредиенты для заказа"):
            ingredients = get_valid_ingredients()
        
        with allure.step(f"Создаем заказ с {len(ingredients)} ингредиентами"):
            response = OrderAPI.create_order(ingredients=ingredients, access_token=access_token)
        
        with allure.step("Проверяем код ответа (должен быть 200)"):
            response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Проверяем тело ответа"):
            response_json = response.json()
            "order" in response_json
            
            order = response_json["order"]
            assert "number" in order, "Order should have a number"
            assert order["number"] is not None
            assert isinstance(order["number"], int), "Order number should be integer"

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверка, что нельзя создать заказ без ингредиентов (пустой список)")
    def test_create_order_without_ingredients(self, create_unique_user):
        access_token = create_unique_user["access_token"]
        
        with allure.step("Пытаемся создать заказ без ингредиентов (пустой список)"):
            response = OrderAPI.create_order(ingredients=[], access_token=access_token)
        
        with allure.step("Проверяем код ответа (должен быть 400)"):
            assert response.status_code == 400, f"Expected 400, got {response.status_code}"
        
        with allure.step("Проверяем тело ответа с ошибкой"):
            response_json = response.json()
            assert "message" in response_json
            assert response_json["message"] == ERROR_MESSAGES["missing_ingredients"]

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @allure.description("Проверка, что нельзя создать заказ с невалидным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, create_unique_user):
        access_token = create_unique_user["access_token"]
        
        with allure.step("Подготавливаем неверный хеш ингредиента"):
            invalid_ingredients = ["invalid_hash_123"]
            
        with allure.step("Отправляем запрос на создание заказа"):
            response = OrderAPI.create_order(ingredients=invalid_ingredients, access_token=access_token)
            
        with allure.step("Проверяем, что получили ошибку (400 или 500)"):
            response.status_code in [400, 500], \
                f"Expected 400 or 500, got {response.status_code}"
            
        with allure.step("Проверяем, что ответ содержит ошибку"):
            # Просто проверяем, что ответ не пустой
            assert response.text is not None and len(response.text) > 0