import allure
from helpers import generate_random_email, create_user, login_user, delete_user
from data.urls import BASE_URL
from data.test_data import DEFAULT_PASSWORD, DEFAULT_NAME

class TestUserCreation:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        email = generate_random_email()
        response = create_user(email, DEFAULT_PASSWORD, DEFAULT_NAME)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

        token = login_user(email, DEFAULT_PASSWORD).json()["accessToken"]
        delete_user(token)

    @allure.title("Создание пользователя с уже зарегистрированным email")
    def test_create_duplicate_user(self):
        email = generate_random_email()
        create_user(email, DEFAULT_PASSWORD, DEFAULT_NAME)
        
        response = create_user(email, DEFAULT_PASSWORD, DEFAULT_NAME)
        
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert "User already exists" in response.json()["message"]

        token = login_user(email, DEFAULT_PASSWORD).json()["accessToken"]
        delete_user(token)

    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field(self):
        email = generate_random_email()
        
        response = create_user(email, None, DEFAULT_NAME)
        
        assert response.status_code == 403
        assert response.json()["success"] is False