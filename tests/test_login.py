import allure
from helpers import generate_random_email, create_user, login_user, delete_user
from data.test_data import DEFAULT_PASSWORD, DEFAULT_NAME, INVALID_EMAIL, INVALID_PASSWORD

class TestLogin:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self):
        email = generate_random_email()
        create_user(email, DEFAULT_PASSWORD, DEFAULT_NAME)
        
        response = login_user(email, DEFAULT_PASSWORD)
        
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

        token = response.json()["accessToken"]
        delete_user(token)
    
    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_wrong_credentials(self):
        response = login_user(INVALID_EMAIL, INVALID_PASSWORD)
        
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert "email or password are incorrect" in response.json()["message"]