import pytest
import allure
from helpers.messages import ErrorMessages
from helpers.urls import Urls
from helpers.generators import UserGenerator


@allure.feature("Логин пользователя")
class TestLoginUser:
    
    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user_success(self, api, user_generator):
        user_data = user_generator.generate_user_data()
        response = api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )
        access_token = api.extract_access_token(response)
        
        login_response = api.login_user(
            user_data["email"],
            user_data["password"]
        )
        
        assert login_response.status_code == 200
        login_data = login_response.json()
        assert login_data["success"] == True
        assert "accessToken" in login_data
        assert login_data["user"]["email"] == user_data["email"]
        
        api.delete_user(access_token, user_data["email"])
    
    @allure.title("Логин с неверными учетными данными")
    @pytest.mark.parametrize("email,password", [
        ("wrong@mail.com", "password123"),
        ("test@mail.com", "wrongpassword"),
        ("", "password123"),
        ("test@mail.com", "")
    ])
    def test_login_invalid_credentials_fails(self, api, email, password, error_messages):
        response = api.login_user(email, password)
        
        assert response.status_code == 401
        response_data = response.json()
        assert response_data["success"] == False
        assert error_messages.INCORRECT_CREDENTIALS in response_data["message"]