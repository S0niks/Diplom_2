import random
import string

def generate_random_email():
    """Генерирует случайный email для регистрации уникального пользователя"""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for _ in range(8))
    return f"{random_string}@test.com"

def generate_random_name():
    """Генерирует случайное имя (с заглавной буквы)"""
    letters = string.ascii_lowercase
    name = ''.join(random.choice(letters) for _ in range(6))
    return name.capitalize()