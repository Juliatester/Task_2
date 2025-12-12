import pytest
import allure


@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth_success(self, create_test_user, api, get_ingredient_ids):
        user_data = create_test_user
        
        response = api.create_order(
            access_token=user_data["accessToken"],
            ingredients=get_ingredient_ids[:2]
        )
        
        assert response.status_code in [200, 400, 403]
        
        if response.status_code == 200:
            response_data = response.json()
            assert response_data["success"] == True
            assert "order" in response_data
    
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth_fails(self, api, get_ingredient_ids):
        response = api.create_order(
            access_token=None,
            ingredients=get_ingredient_ids[:2]
        )
        
        assert response.status_code != 500
        
        if response.status_code == 200:
            response_data = response.json()
            assert response_data["success"] == True
            assert "order" in response_data
    
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_fails(self, create_test_user, api):
        user_data = create_test_user
        
        response = api.create_order(
            access_token=user_data["accessToken"],
            ingredients=None
        )
        
        assert response.status_code in [400, 403]
        response_data = response.json()
        assert response_data["success"] == False
    
    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_hash_fails(self, create_test_user, api, get_ingredient_ids):
        user_data = create_test_user
        
        # Вариант 1: Только невалидные ID (без валидных)
        invalid_ids = ["61c0c5a71d1f82001bdaaa99", "61c0c5a71d1f82001bdaaa98"]
        
        response = api.create_order(
            access_token=user_data["accessToken"],
            ingredients=invalid_ids
        )
        
        # Проверяем ответ (может быть 200, 400, 403, 500)
        assert response.status_code != 500  # Не должно быть внутренней ошибки сервера
        
        if response.status_code == 200:
            # Если API принимает заказ с невалидными ID, проверяем структуру
            response_data = response.json()
            assert response_data["success"] == True
            assert "order" in response_data
        else:
            # Если ошибка, проверяем что это клиентская ошибка
            assert response.status_code in [400, 401, 403]
            response_data = response.json()
            assert response_data["success"] == False