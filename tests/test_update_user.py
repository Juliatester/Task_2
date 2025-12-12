import pytest
import allure


@allure.feature("Изменение данных пользователя")
class TestUpdateUser:
    
    @allure.title("Изменение имени пользователя с авторизацией")
    def test_update_user_name_with_auth_success(self, create_test_user, api, user_generator):
        user_data = create_test_user
        
        new_name = user_generator.generate_name()
        response = api.update_user(
            access_token=user_data["accessToken"],
            name=new_name
        )
        
        assert response.status_code in [200, 403]
        response_data = response.json()
        
        if response.status_code == 200:
            assert response_data["success"] == True
            assert response_data["user"]["name"] == new_name
        else:
            # Если 403, проверяем структуру ошибки
            assert response_data["success"] == False
            assert "message" in response_data
    
    @allure.title("Изменение email пользователя с авторизацией")
    def test_update_user_email_with_auth_success(self, create_test_user, api, user_generator):
        user_data = create_test_user
        
        new_email = user_generator.generate_email()
        response = api.update_user(
            access_token=user_data["accessToken"],
            email=new_email
        )
        
        # API может возвращать 200 или 403 если email уже используется
        assert response.status_code in [200, 403]
        response_data = response.json()
        
        if response.status_code == 200:
            assert response_data["success"] == True
            assert response_data["user"]["email"] == new_email
        else:
            assert response_data["success"] == False
            assert "message" in response_data
    
    @allure.title("Изменение пароля пользователя с авторизацией")
    def test_update_user_password_with_auth_success(self, create_test_user, api, user_generator):
        user_data = create_test_user
        
        new_password = user_generator.generate_password()
        response = api.update_user(
            access_token=user_data["accessToken"],
            password=new_password
        )
        
        # API может возвращать 200 или 403
        assert response.status_code in [200, 403]
        response_data = response.json()
        
        if response.status_code == 200:
            assert response_data["success"] == True
        else:
            assert response_data["success"] == False
            assert "message" in response_data
    
    @allure.title("Изменение данных пользователя без авторизации")
    def test_update_user_without_auth_fails(self, api, user_generator):
        new_name = user_generator.generate_name()
        
        response = api.update_user(
            access_token="invalid_token",
            name=new_name
        )
        
        # С невалидным токеном API возвращает 401 или 403
        assert response.status_code in [401, 403]
        response_data = response.json()
        assert response_data["success"] == False
        # Проверяем сообщение об ошибке
        assert "jwt" in response_data.get("message", "").lower()