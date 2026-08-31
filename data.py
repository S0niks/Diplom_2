BASE_URL = "https://stellarburgers.education-services.ru/api"

# Валидные хеши ингредиентов (из документации)
VALID_INGREDIENTS = ["60d3b41abdacab0026a733c6", "609646e4dc916e00276b2870"]
# Невалидный хеш
INVALID_INGREDIENT_HASH = "invalid_hash_123"

# Сообщения об ошибках
USER_ALREADY_EXISTS_MSG = "User already exists" # такой пользователь уже существует (регистрация)
REQUIRED_FIELDS_MSG = "Email, password and name are required fields" # нет одного их полей (регистрация)
INCORRECT_CREDENTIALS_MSG = "email or password are incorrect" # нет одного их полей/неверное поле (авторизация)
INGREDIENT_IDS_REQUIRED_MSG = "Ingredient ids must be provided" # не передан ни один ингридиент (создание заказа)
UNAUTHORIZED_MSG = "You should be authorised" # запрос без авторизации