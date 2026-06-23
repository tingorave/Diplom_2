import allure

from helpers.constants import (
    API_ORDERS,
    MSG_NOT_AUTHORIZED,
    MSG_INGREDIENT_IDS_REQUIRED,
)


@allure.feature("Create order")
class TestCreateOrder:

    @allure.story("Create order with auth and ingredients")
    def test_create_order_with_auth_and_ingredients(self, api, auth_token, ingredients):
        """
        Создание заказа:
        - с авторизацией;
        - с ингредиентами.
        Только авторизованные пользователи могут делать заказы.
        Эндпоинт: POST /api/orders
        Ожидаем: 200, success = true.
        """
        headers = {"Authorization": auth_token}
        body = {"ingredients": ingredients[:2]}

        response = api.post(API_ORDERS, json=body, headers=headers)
        data = response.json()

        assert response.status_code == 200
        assert data.get("success") is True
        assert "order" in data

    @allure.story("Create order without auth but with ingredients")
    def test_create_order_without_auth(self, api, ingredients):
        """
        Создание заказа:
        - без авторизации;
        - с ингредиентами.
        По требованиям: сделать заказ без авторизации невозможно.
        Ожидаем: 401, success = false, message = "You should be authorised".
        """
        body = {"ingredients": ingredients[:2]}

        response = api.post(API_ORDERS, json=body)
        data = response.json()

        assert response.status_code == 401
        assert data.get("success") is False
        assert data.get("message") == MSG_NOT_AUTHORIZED

    @allure.story("Create order with auth but without ingredients")
    def test_create_order_without_ingredients_fails(self, api, auth_token):
        """
        Создание заказа:
        - с авторизацией;
        - без ингредиентов.
        Если не передан ни один ингредиент:
        код 400 Bad Request, success = false,
        message = "Ingredient ids must be provided".
        """
        headers = {"Authorization": auth_token}
        body = {"ingredients": []}

        response = api.post(API_ORDERS, json=body, headers=headers)
        data = response.json()

        assert response.status_code == 400
        assert data.get("success") is False
        assert data.get("message") == MSG_INGREDIENT_IDS_REQUIRED

    @allure.story("Create order with invalid ingredient hash")
    def test_create_order_with_invalid_ingredient_hash_fails(self, api, auth_token):
        """
        Создание заказа:
        - с авторизацией;
        - с неверным хешем ингредиентов.
        Если переданы невалидные ингредиенты — 500 Internal Server Error.
        """
        headers = {"Authorization": auth_token}
        body = {"ingredients": ["invalid_hash"]}

        response = api.post(API_ORDERS, json=body, headers=headers)
        data = response.json()

        assert response.status_code == 500
        assert data.get("success") is False