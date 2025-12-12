class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru/api"
    
    # Auth endpoints
    REGISTER = f"{BASE_URL}/auth/register"
    LOGIN = f"{BASE_URL}/auth/login"
    USER = f"{BASE_URL}/auth/user"
    LOGOUT = f"{BASE_URL}/auth/logout"
    TOKEN = f"{BASE_URL}/auth/token"
    
    # Order endpoints
    ORDERS = f"{BASE_URL}/orders"
    ORDERS_BY_NUMBER = f"{BASE_URL}/orders/{{order_number}}"
    
    # Ingredients endpoint
    INGREDIENTS = f"{BASE_URL}/ingredients"