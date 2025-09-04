import allure
import pytest
import requests
from data import DataForOrder, Url, Flags

class TestMakingOrder:
    @allure.title("Успешное создание заказа с разными цветами самоката")
    @pytest.mark.parametrize("scooter_color", DataForOrder.scooter_color)
    def test_make_order_with_different_colors(self, scooter_color):
        order_data = DataForOrder.order_data
        order_data["color"] = scooter_color
        response = requests.post(f"{Url.BASE_URL}{Url.CREATE_ORDER_URL}", json=order_data)
        with allure.step("Создан заказ с разными вариантами цвета"):
            assert response.status_code == 201
        with allure.step("Ответ содержит track"):
            assert Flags.SUCCESSFUL_ORDER_CREATION in response.json()
            requests.put(f"{Url.BASE_URL}{Url.CANCEL_ORDER_URL}{response.json()['track']}")
