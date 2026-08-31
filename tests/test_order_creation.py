import allure
import pytest
from api import create_order
from data import INGREDIENT_IDS_REQUIRED_MSG, UNAUTHORIZED_MSG, VALID_INGREDIENTS, INVALID_INGREDIENT_HASH

@allure.suite("Создание заказа")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, auth_token, valid_ingredients):
        response = create_order(valid_ingredients, token=auth_token)
        allure.attach(response.text, name="Response body", attachment_type=allure.attachment_type.TEXT)
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}. Ответ: {response.text}"
        data = response.json()
        assert data["success"] is True
        assert "order" in data
        assert "number" in data["order"]

    @allure.title("Создание заказа без авторизации, но с ингредиентами")
    def test_create_order_without_auth_with_ingredients(self, valid_ingredients):
        response = create_order(valid_ingredients, token=None)
        allure.attach(response.text, name="Response body", attachment_type=allure.attachment_type.TEXT)
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}. Ответ: {response.text}"
        data = response.json()
        assert data["success"] is True
        assert "order" in data
        assert "number" in data["order"]

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_with_auth_no_ingredients(self, auth_token):
        response = create_order([], token=auth_token)
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
        assert data["message"] == INGREDIENT_IDS_REQUIRED_MSG

    @allure.title("Создание заказа без авторизации и без ингредиентов")
    def test_create_order_without_auth_no_ingredients(self):
        response = create_order([])
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
        assert data["message"] == INGREDIENT_IDS_REQUIRED_MSG

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredient_hash(self, auth_token):
        invalid_ingredients = [INVALID_INGREDIENT_HASH]
        response = create_order(invalid_ingredients, token=auth_token)
        assert response.status_code == 500