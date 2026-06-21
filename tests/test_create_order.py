import allure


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
        """
        headers = {"Authorization": auth_token}
        body = {"ingredients": ingredients[:2]}

        response = api.post("/api/orders", json=body, headers=headers)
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
        По документации только авторизованные пользователи могут делать заказы,
        поэтому при отсутствии авторизации должен быть 401.
        """
        body = {"ingredients": ingredients[:2]}

        response = api.post("/api/orders", json=body)
        data = response.json()

        assert response.status_code == 401
        assert data.get("success") is False
        assert data.get("message") == "You should be authorised"

    @allure.story("Create order with auth but without ingredients")
    def test_create_order_without_ingredients_fails(self, api, auth_token):
        """
        Создание заказа:
        - с авторизацией;
        - без ингредиентов.
        Если не переданы ни один ингредиент — 400 Bad Request.
        """
        headers = {"Authorization": auth_token}
        body = {"ingredients": []}

        response = api.post("/api/orders", json=body, headers=headers)
        data = response.json()

        assert response.status_code == 400
        # Для ошибок заказа в документации дан универсальный ответ с message/status/error,
        # но success = false — логичное обобщение:
        assert data.get("success") is False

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

        response = api.post("/api/orders", json=body, headers=headers)
        data = response.json()

        assert response.status_code == 500
        assert data.get("success") is False