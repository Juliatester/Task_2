import allure
from data.messages import ErrorMessages


@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth_success(self, create_test_user, api, get_ingredient_ids):
        user_data = create_test_user
        
        response = api.create_order(
            access_token=user_data["accessToken"],
            ingredients=get_ingredient_ids[:2]
        )
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "order" in response_data
    
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth_success(self, api, get_ingredient_ids):
        response = api.create_order(
            access_token=None,
            ingredients=get_ingredient_ids[:2]
        )
        
        assert response.status_code == 200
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
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data["success"] == False
        assert "message" in response_data
        assert ErrorMessages.NO_INGREDIENTS in response_data["message"]
    
    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_hash_fails(self, create_test_user, api, get_ingredient_ids):
        user_data = create_test_user
        
        invalid_ids = ["61c0c5a71d1f82001bdaaa99", "61c0c5a71d1f82001bdaaa98"]
        
        response = api.create_order(
            access_token=user_data["accessToken"],
            ingredients=invalid_ids
        )
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data["success"] == False
        assert "message" in response_data
        assert ErrorMessages.INVALID_INGREDIENTS in response_data["message"]