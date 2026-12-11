import pytest
from helpers import generate_random_email, create_user, login_user, delete_user
from data.test_data import DEFAULT_PASSWORD, DEFAULT_NAME

@pytest.fixture
def user_token():
    """Создаёт пользователя, возвращает его токен, а после теста удаляет"""
    email = generate_random_email()
    create_user(email, DEFAULT_PASSWORD, DEFAULT_NAME)
    
    login_response = login_user(email, DEFAULT_PASSWORD)
    token = login_response.json()["accessToken"]
    
    yield token
    
    delete_user(token)