import random
import string
import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"
DEFAULT_PASSWORD = "password123"
DEFAULT_NAME = "Test User"
INVALID_EMAIL = "wrong_email@example.com"
INVALID_PASSWORD = "wrong_password"
INVALID_INGREDIENT_HASH = "invalid_hash_1234567890"

def generate_random_email():
    """Генерирует случайный email для уникальности пользователя."""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(10))
    return f"{random_string}@example.com"

def get_valid_ingredient_hash():
    """Получает реальный хеш ингредиента из API."""
    response = requests.get(f"{BASE_URL}/ingredients")
    return response.json()["data"][0]["_id"]

def delete_user(token):
    """Удаляет пользователя по токену."""
    headers = {"Authorization": token}
    response = requests.delete(f"{BASE_URL}/auth/user", headers=headers)
    return response