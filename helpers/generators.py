import random
from datetime import datetime
from faker import Faker


class UserGenerator:
    def __init__(self):
        self.faker = Faker('ru_RU')
    
    def generate_user_data(self):
        """Генерация данных пользователя"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")[:16]
        
        email = f"test_{timestamp}@example.com"
        password = self.faker.password(length=10)
        name = self.faker.name()
        
        return {
            "email": email,
            "password": password,
            "name": name
        }
    
    # Добавляем недостающие методы
    def generate_name(self):
        """Генерация имени"""
        return self.faker.name()
    
    def generate_email(self):
        """Генерация email"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")[:16]
        return f"updated_{timestamp}@example.com"
    
    def generate_password(self):
        """Генерация пароля"""
        return self.faker.password(length=12)


class OrderGenerator:
    def generate_invalid_ingredient_ids(self):
        """Генерация невалидных ID ингредиентов"""
        return [
            f"invalid_{random.randint(100000, 999999)}",
            f"wrong_{random.randint(100000, 999999)}"
        ]