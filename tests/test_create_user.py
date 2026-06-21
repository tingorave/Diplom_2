import pytest
import allure
from uuid import uuid4


@allure.feature("User registration")
class TestCreateUser:

    @allure.story("Create unique user")
    def test_create_unique_user_success(self, api, new_user_data):
        """
        Создать уникального пользователя.
        Эндпоинт: POST /api/auth/register
        Ожидаем: 200, success = true.
        """
        response = api.post("/api/auth/register", json=new_user_data)
        data = response.json()

        assert response.status_code == 200
        assert data.get("success") is True

    @allure.story("Create existing user")
    def test_create_existing_user_fails(self, api, new_user_data):
        """
        Создать пользователя, который уже зарегистрирован.
        Если пользователь существует, вернётся 403, success = false, message = "User already exists".
        """
        first = api.post("/api/auth/register", json=new_user_data)
        assert first.status_code == 200

        second = api.post("/api/auth/register", json=new_user_data)
        data2 = second.json()

        assert second.status_code == 403
        assert data2.get("success") is False
        assert data2.get("message") == "User already exists"

    @allure.story("Create user with missing required field")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_fails(self, api, missing_field):
        """
        Создать пользователя и не заполнить одно из обязательных полей.
        Если нет одного из полей, вернётся 403, success = false, message = "Invalid email or password".
        """
        body = {
            "email": f"{uuid4()}@example.com",
            "password": "Password123",
            "name": "Test User",
        }
        body.pop(missing_field)

        response = api.post("/api/auth/register", json=body)
        data = response.json()

        assert response.status_code == 403
        assert data.get("success") is False
        assert data.get("message") == "Invalid email or password"