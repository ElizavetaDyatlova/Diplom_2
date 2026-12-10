import requests
import allure
from helpers import BASE_URL, generate_random_email, DEFAULT_PASSWORD, DEFAULT_NAME, INVALID_EMAIL, INVALID_PASSWORD

class TestLogin:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self):
        email = generate_random_email()
        register_payload = {
            "email": email,
            "password": DEFAULT_PASSWORD,
            "name": DEFAULT_NAME
        }
        requests.post(f"{BASE_URL}/auth/register", json=register_payload)
        
        login_payload = {
            "email": email,
            "password": DEFAULT_PASSWORD
        }
        response = requests.post(f"{BASE_URL}/auth/login", json=login_payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_wrong_credentials(self):
        login_payload = {
            "email": INVALID_EMAIL,
            "password": INVALID_PASSWORD
        }
        response = requests.post(f"{BASE_URL}/auth/login", json=login_payload)
        
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert "email or password are incorrect" in response.json()["message"]