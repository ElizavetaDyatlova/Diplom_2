import pytest
import requests
import allure
from helpers import (
    BASE_URL, 
    generate_random_email, 
    DEFAULT_PASSWORD, 
    DEFAULT_NAME, 
    INVALID_INGREDIENT_HASH,
    get_valid_ingredient_hash
)

VALID_INGREDIENT = get_valid_ingredient_hash()

class TestOrders:
    @pytest.mark.parametrize("auth, body, expected_status", [
        (True, {"ingredients": [VALID_INGREDIENT]}, 200),
        (True, {"ingredients": []}, 400),
        (False, {"ingredients": [VALID_INGREDIENT]}, 200),
        (True, {"ingredients": [INVALID_INGREDIENT_HASH]}, 500)
    ])
    @allure.title("Создание заказа: auth={auth}, ожидаемый статус={expected_status}")
    def test_create_order(self, auth, body, expected_status):
        email = generate_random_email()
        payload = {"email": email, "password": DEFAULT_PASSWORD, "name": DEFAULT_NAME}
        requests.post(f"{BASE_URL}/auth/register", json=payload)
        login_response = requests.post(f"{BASE_URL}/auth/login", json={"email": email, "password": DEFAULT_PASSWORD})
        token = login_response.json()["accessToken"]

        headers = {"Authorization": token} if auth else {}
        
        response = requests.post(f"{BASE_URL}/orders", json=body, headers=headers)
        
        assert response.status_code == expected_status