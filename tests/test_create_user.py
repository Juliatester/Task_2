import pytest
import allure
from data.messages import ErrorMessages


@allure.feature("Создание пользователя")
class TestCreateUser:
    
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, api, user_generator):
        user_data = user_generator.generate_user_data()
        
        response = api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["success"] == True
        assert "accessToken" in response_data
        assert response_data["user"]["email"] == user_data["email"]
        
        access_token = api.extract_access_token(response)
        api.delete_user(access_token, user_data["email"])
    
    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, api, user_generator):
        user_data = user_generator.generate_user_data()
        response1 = api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )
        access_token = api.extract_access_token(response1)
        
        response2 = api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )
        
        assert response2.status_code == 403
        response_data = response2.json()
        assert response_data["success"] == False
        assert ErrorMessages.EMAIL_ALREADY_EXISTS in response_data["message"]
        
        api.delete_user(access_token, user_data["email"])
    
    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("field,value", [
        ("email", ""),
        ("password", ""),
        ("name", "")
    ])
    def test_create_user_missing_field_fails(self, api, user_generator, field, value):
        user_data = user_generator.generate_user_data()
        user_data[field] = value
        
        response = api.register_user(
            user_data["email"],
            user_data["password"],
            user_data["name"]
        )
        
        assert response.status_code == 403
        response_data = response.json()
        assert response_data["success"] == False
        assert ErrorMessages.REQUIRED_FIELD in response_data["message"]