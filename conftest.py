import pytest
from helpers import generate_random_email, generate_random_name
from api import register_user, get_ingredients

@pytest.fixture
def new_user():
    """Создаёт уникального пользователя и возвращает его данные (email, password, name, token)"""
    email = generate_random_email()
    password = "password123"
    name = generate_random_name()
    response = register_user(email, password, name)
    token = None
    if response.status_code == 200:
        data = response.json()
        token = data.get("accessToken")
    yield {
        "email": email,
        "password": password,
        "name": name,
        "token": token
    }

@pytest.fixture
def auth_token(new_user):
    """Возвращает токен авторизации для созданного пользователя"""
    return new_user["token"]

@pytest.fixture
def ingredients_list():
    """Возвращает список валидных ингредиентов"""
    from data import VALID_INGREDIENTS
    return VALID_INGREDIENTS

@pytest.fixture
def valid_ingredients():
    """Возвращает список ID первых двух доступных ингредиентов"""
    response = get_ingredients()
    assert response.status_code == 200, f"Не удалось получить ингредиенты: {response.text}"
    data = response.json()
    ingredients = data.get("data", [])
    # Берём первые два ID (если их меньше, то все)
    ids = [ing["_id"] for ing in ingredients[:2]]
    return ids