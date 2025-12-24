import requests
import allure
from helpers.urls import Urls


class StellarBurgersApi:
    def __init__(self):
        self.session = requests.Session()
    
    @allure.step("Добавление заголовка авторизации")
    def _add_auth_header(self, headers, access_token):
        """Добавление заголовка авторизации"""
        if access_token:
            # Если токен уже содержит "Bearer ", используем как есть
            if access_token.startswith("Bearer "):
                headers["Authorization"] = access_token
            else:
                headers["Authorization"] = f"Bearer {access_token}"
        return headers
    
    @allure.step("Регистрация нового пользователя")
    def register_user(self, email, password, name):
        """Регистрация нового пользователя"""
        response = self.session.post(
            Urls.REGISTER,
            json={"email": email, "password": password, "name": name}
        )
        return response
    
    @allure.step("Авторизация пользователя")
    def login_user(self, email, password):
        """Авторизация пользователя"""
        response = self.session.post(
            Urls.LOGIN,
            json={"email": email, "password": password}
        )
        return response
    
    @allure.step("Удаление пользователя")
    def delete_user(self, access_token, email):
        """Удаление пользователя"""
        headers = {"Content-Type": "application/json"}
        headers = self._add_auth_header(headers, access_token)
        
        response = self.session.delete(
            Urls.USER,
            headers=headers,
            json={"login": email}
        )
        return response
    
    @allure.step("Обновление данных пользователя")
    def update_user(self, access_token, email=None, password=None, name=None):
        """Обновление данных пользователя"""
        headers = {"Content-Type": "application/json"}
        headers = self._add_auth_header(headers, access_token)
        
        data = {}
        if email:
            data["email"] = email
        if password:
            data["password"] = password
        if name:
            data["name"] = name
        
        response = self.session.patch(Urls.USER, headers=headers, json=data)
        return response
    
    @allure.step("Получение информации о пользователе")
    def get_user_info(self, access_token):
        """Получение информации о пользователе"""
        headers = {}
        headers = self._add_auth_header(headers, access_token)
        
        response = self.session.get(Urls.USER, headers=headers)
        return response
    
    @allure.step("Создание заказа")
    def create_order(self, access_token=None, ingredients=None):
        """Создание заказа"""
        headers = {"Content-Type": "application/json"}
        if access_token:
            headers = self._add_auth_header(headers, access_token)
        
        data = {}
        if ingredients is not None:
            data["ingredients"] = ingredients
        
        response = self.session.post(Urls.ORDERS, headers=headers, json=data)
        return response
    
    @allure.step("Получение заказов пользователя")
    def get_user_orders(self, access_token):
        """Получение заказов пользователя"""
        headers = {}
        headers = self._add_auth_header(headers, access_token)
        
        response = self.session.get(Urls.ORDERS, headers=headers)
        return response
    
    @allure.step("Получение списка ингредиентов")
    def get_ingredients(self):
        """Получение списка ингредиентов"""
        response = self.session.get(Urls.INGREDIENTS)
        return response
    
    @allure.step("Извлечение access token из ответа")
    def extract_access_token(self, response):
        """Извлечение access token из ответа"""
        if response.status_code == 200:
            try:
                data = response.json()
                token = data.get("accessToken")
                return token  # Возвращаем как есть (может быть с "Bearer ")
            except:
                return None
        return None