import allure


@allure.feature("Получение заказов пользователя")
class TestGetOrders:
    
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_with_auth_success(self, create_test_user, api):
        user_data = create_test_user
        
        response = api.get_user_orders(user_data["accessToken"])
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)
    
    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_orders_without_auth_fails(self, api):
        response = api.get_user_orders("invalid_token")
        
        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert "message" in response_data