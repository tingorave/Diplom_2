import pytest
import allure

from uuid import uuid4

from helpers.constants import (
    API_REGISTER,
    MSG_USER_ALREADY_EXISTS,
    MSG_INVALID_EMAIL_OR_PASSWORD,
    MSG_REQUIRED_FIELDS_MISSING,
)


@allure.feature("User registration")
class TestCreateUser:

    ...

    @allure.story("Create user with missing required field")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_fails(self, api, missing_field):
        """
        Создать пользователя и не заполнить одно из обязательных полей.
        Ожидаем:
        - код 403 Forbidden;
        - success = false;
        - message = "Email, password and name are required fields".
        """
        body = {
            "email": f"{uuid4()}@example.com",
            "password": "Password123",
            "name": "Test User",
        }
        body.pop(missing_field)

        response = api.post(API_REGISTER, json=body)
        data = response.json()

        assert response.status_code == 403
        assert data.get("success") is False
        assert data.get("message") == MSG_REQUIRED_FIELDS_MISSING