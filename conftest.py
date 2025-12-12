import pytest
import allure
from helpers.api_client import StellarBurgersApi
from helpers.generators import UserGenerator, OrderGenerator
from helpers.messages import ErrorMessages


@pytest.fixture
def api():
    return StellarBurgersApi()


@pytest.fixture
def user_generator():
    return UserGenerator()


@pytest.fixture
def order_generator():
    return OrderGenerator()


@pytest.fixture
def error_messages():
    return ErrorMessages


@pytest.fixture
def create_test_user(api, user_generator):
    """Создание тестового пользователя с автоудалением"""
    user_data = user_generator.generate_user_data()
    
    print(f"\n=== СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ ===")
    print(f"Email: {user_data['email']}")
    
    response = api.register_user(
        user_data["email"],
        user_data["password"],
        user_data["name"]
    )
    
    print(f"Статус регистрации: {response.status_code}")
    print(f"Ответ регистрации: {response.text[:200]}...")
    
    assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
    
    access_token = api.extract_access_token(response)
    print(f"Извлеченный токен: {access_token[:50] if access_token else 'Нет токена'}...")
    
    assert access_token, f"Не удалось извлечь токен. Ответ: {response.text}"
    
    user_data["accessToken"] = access_token
    
    yield user_data
    
    # Удаление после теста
    if access_token:
        try:
            delete_response = api.delete_user(access_token, user_data["email"])
            print(f"Статус удаления пользователя: {delete_response.status_code}")
        except Exception as e:
            print(f"Ошибка при удалении пользователя: {e}")


@pytest.fixture
def create_user_with_ingredients(create_test_user, get_ingredient_ids):
    """Фикстура создает пользователя с ingredient_ids"""
    user_data = create_test_user
    user_data["ingredient_ids"] = get_ingredient_ids
    
    yield user_data


@pytest.fixture
def get_ingredient_ids(api):
    """Получение ID ингредиентов"""
    response = api.get_ingredients()
    assert response.status_code == 200
    
    ingredients = response.json()["data"]
    return [ingredient["_id"] for ingredient in ingredients[:2]]