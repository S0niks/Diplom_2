import allure
import pytest
from api import register_user
from data import REQUIRED_FIELDS_MSG, USER_ALREADY_EXISTS_MSG
from helpers import generate_random_email, generate_random_name

@allure.suite("Создание пользователя")
class TestUserRegistration:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        email = generate_random_email()
        password = "password123"
        name = generate_random_name()
        response = register_user(email, password, name)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "accessToken" in data
        assert "refreshToken" in data
        assert data["user"]["email"] == email
        assert data["user"]["name"] == name

    @allure.title("Создание пользователя с уже существующим email")
    def test_create_existing_user(self, new_user):
        email = new_user["email"]
        password = new_user["password"]
        name = new_user["name"]
        response = register_user(email, password, name)
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == USER_ALREADY_EXISTS_MSG

    @allure.title("Создание пользователя без email")
    def test_create_user_without_email(self):
        password = "password123"
        name = generate_random_name()
        response = register_user("", password, name)
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == REQUIRED_FIELDS_MSG

    @allure.title("Создание пользователя без пароля")
    def test_create_user_without_password(self):
        email = generate_random_email()
        name = generate_random_name()
        response = register_user(email, "", name)
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == REQUIRED_FIELDS_MSG

    @allure.title("Создание пользователя без имени")
    def test_create_user_without_name(self):
        email = generate_random_email()
        password = "password123"
        response = register_user(email, password, "")
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert data["message"] == REQUIRED_FIELDS_MSG