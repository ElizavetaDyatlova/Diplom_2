import requests
import allure
from helpers import get_valid_ingredient_hash
from data.urls import BASE_URL
from data.test_data import INVALID_INGREDIENT_HASH

class TestOrders:
    @allure.title("Создание заказа с авторизацией и с ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, user_token):
        valid_ingredient = get_valid_ingredient_hash()
        headers = {"Authorization": user_token}
        body = {"ingredients": [valid_ingredient]}
        
        response = requests.post(f"{BASE_URL}/orders", json=body, headers=headers)
        assert response.status_code == 200

    @allure.title("Создание заказа с авторизацией и без ингредиентов")
    def test_create_order_with_auth_without_ingredients(self, user_token):
        headers = {"Authorization": user_token}
        body = {"ingredients": []}
        
        response = requests.post(f"{BASE_URL}/orders", json=body, headers=headers)
        assert response.status_code == 400

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        valid_ingredient = get_valid_ingredient_hash()
        body = {"ingredients": [valid_ingredient]}
        
        response = requests.post(f"{BASE_URL}/orders", json=body)
        assert response.status_code == 200

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_hash(self, user_token):
        headers = {"Authorization": user_token}
        body = {"ingredients": [INVALID_INGREDIENT_HASH]}
        
        response = requests.post(f"{BASE_URL}/orders", json=body, headers=headers)
        assert response.status_code == 500