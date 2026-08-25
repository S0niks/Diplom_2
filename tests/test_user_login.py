import allure
import pytest
from api import login_user
from data import INCORRECT_CREDENTIALS_MSG

@allure.suite("Логин пользователя")
class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, new_user):
        email = new_user["email"]
        password = new_user["password"]
        response = login_user(email, password)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "accessToken" in data
        assert "refreshToken" in data
        assert data["user"]["email"] == email
        assert data["user"]["name"] == new_user["name"]

    @allure.title("Вход с неверным логином")
    def test_login_with_wrong_email(self, new_user):
        password = new_user["password"]
        response = login_user("wrong@mail.com", password)
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == INCORRECT_CREDENTIALS_MSG

    @allure.title("Вход с неверным паролем")
    def test_login_with_wrong_password(self, new_user):
        email = new_user["email"]
        response = login_user(email, "wrongpass")
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == INCORRECT_CREDENTIALS_MSG

    @allure.title("Вход без пароля")
    def test_login_without_password(self, new_user):
        email = new_user["email"]
        response = login_user(email, "")
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert data["message"] == INCORRECT_CREDENTIALS_MSG