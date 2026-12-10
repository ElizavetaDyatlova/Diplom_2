import requests
import allure
from helpers import BASE_URL, generate_random_email, DEFAULT_PASSWORD, DEFAULT_NAME

class TestUserCreation:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        email = generate_random_email()
        payload = {
            "email": email,
            "password": DEFAULT_PASSWORD,
            "name": DEFAULT_NAME
        }
        
        response = requests.post(f"{BASE_URL}/auth/register", json=payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание пользователя с уже зарегистрированным email")
    def test_create_duplicate_user(self):
        email = generate_random_email()
        payload = {
            "email": email,
            "password": DEFAULT_PASSWORD,
            "name": DEFAULT_NAME
        }
        requests.post(f"{BASE_URL}/auth/register", json=payload)
        
        response = requests.post(f"{BASE_URL}/auth/register", json=payload)
        
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert "User already exists" in response.json()["message"]

    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field(self):
        payload = {
            "password": DEFAULT_PASSWORD,
            "name": DEFAULT_NAME
        }
        
        response = requests.post(f"{BASE_URL}/auth/register", json=payload)
        
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert "Email, password and name are required fields" in response.json()["message"]