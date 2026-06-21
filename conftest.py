import pytest
from uuid import uuid4

from helpers.api_client import ApiClient


@pytest.fixture(scope="session")
def api():
    return ApiClient()


@pytest.fixture
def new_user_data():
    """Уникальные данные для регистрации нового пользователя."""
    email = f"{uuid4()}@example.com"
    password = "Password123"
    name = "Test User"
    return {"email": email, "password": password, "name": name}


@pytest.fixture
def created_user(api, new_user_data):
    """
    Создаёт пользователя через API и возвращает его данные.
    Эндпоинт: POST /api/auth/register
    При успешном создании: success = true.
    Если пользователь уже существует или нет поля — 403.
    """
    response = api.post("/api/auth/register", json=new_user_data)
    data = response.json()
    assert response.status_code == 200
    assert data.get("success") is True
    return new_user_data


@pytest.fixture
def auth_token(api, created_user):
    """
    Логинится под уже созданным пользователем и возвращает accessToken.
    Эндпоинт: POST /api/auth/login
    При успешной авторизации: success = true, есть accessToken (формат "Bearer ...").
    """
    response = api.post("/api/auth/login", json=created_user)
    data = response.json()
    assert response.status_code == 200
    assert data.get("success") is True
    token = data["accessToken"]
    return token  # уже в формате "Bearer ..."


@pytest.fixture(scope="session")
def ingredients(api):
    """
    Возвращает список валидных id ингредиентов.
    Эндпоинт: GET /api/ingredients
    В ответе: { "success": true, "data": [ { "_id": "...", "name": "...", ... }, ... ] }
    (структура вытекает из примера ответов на /api/orders)
    """
    response = api.get("/api/ingredients")
    assert response.status_code == 200
    data = response.json()
    # в документации для заказов ингредиенты — это список id, значит, здесь есть _id
    return [item["_id"] for item in data["data"]]