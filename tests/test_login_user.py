import allure

from helpers.constants import API_LOGIN, MSG_EMAIL_OR_PASSWORD_INCORRECT


@allure.feature("User login")
class TestLoginUser:

    @allure.story("Login with existing user")
    def test_login_existing_user_success(self, api, created_user):
        """
        Вход под существующим пользователем.
        Эндпоинт: POST /api/auth/login
        При успешной авторизации: 200, success = true, есть accessToken.
        """
        response = api.post(API_LOGIN, json=created_user)
        data = response.json()

        assert response.status_code == 200
        assert data.get("success") is True
        assert "accessToken" in data
        assert data["accessToken"].startswith("Bearer ")

    @allure.story("Login with invalid credentials")
    def test_login_wrong_credentials_fails(self, api):
        """
        Вход с неверным логином и паролем.
        Если логин или пароль неверные, вернётся 401, success = false,
        message = "email or password are incorrect".
        """
        creds = {
            "email": "nonexistent_user@example.com",
            "password": "wrongPassword",
        }

        response = api.post(API_LOGIN, json=creds)
        data = response.json()

        assert response.status_code == 401
        assert data.get("success") is False
        assert data.get("message") == MSG_EMAIL_OR_PASSWORD_INCORRECT