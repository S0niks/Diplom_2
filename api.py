import requests
from data import BASE_URL

def register_user(email, password, name):
    """Регистрация нового пользователя"""
    url = f"{BASE_URL}/auth/register"
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    return requests.post(url, json=payload)

def login_user(email, password):
    """Авторизация пользователя"""
    url = f"{BASE_URL}/auth/login"
    payload = {
        "email": email,
        "password": password
    }
    return requests.post(url, json=payload)

def create_order(ingredients, token=None):
    """Создание заказа. Если token передан, добавляется заголовок Authorization"""
    url = f"{BASE_URL}/orders"
    payload = {"ingredients": ingredients}
    headers = {}
    if token:
        headers["Authorization"] = token
    return requests.post(url, json=payload, headers=headers)

def get_ingredients():
    """Получить список всех ингредиентов"""
    url = f"{BASE_URL}/ingredients"
    return requests.get(url)