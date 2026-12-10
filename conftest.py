import pytest
import requests
from helpers import BASE_URL, generate_random_email, DEFAULT_PASSWORD, DEFAULT_NAME, delete_user

@pytest.fixture
def user_token():
    """Создаёт пользователя, возвращает его токен, а после теста удаляет"""
    email = generate_random_email()
    payload = {"email": email, "password": DEFAULT_PASSWORD, "name": DEFAULT_NAME}
    requests.post(f"{BASE_URL}/auth/register", json=payload)
    
    login_response = requests.post(f"{BASE_URL}/auth/login", json={"email": email, "password": DEFAULT_PASSWORD})
    token = login_response.json()["accessToken"]
    
    yield token
    
    delete_user(token)