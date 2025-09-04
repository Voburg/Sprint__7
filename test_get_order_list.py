import allure
import requests
from data import Url, Flags

class TestGetOrderList:

    @allure.title("Успешное получение списка заказов")
    def test_successful_get_order_list(self):
        response = requests.get(f"{Url.BASE_URL}{Url.GET_ORDER_LIST_URL}")
        assert response.status_code == 200 and Flags.SUCCESSFUL_GET_ORDER_LIST in response.json()
