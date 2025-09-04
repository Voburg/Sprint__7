import allure
import requests
import generators
from data import Url, ResponseBody


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера при корректном вводе всех обязательных полей")
    def test_successful_courier_login(self, create_courier):
        with allure.step("Передаем все обязательные поля"):
            response = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", json=create_courier[1])
            courier_id = response.json()
        with allure.step("Получаем код 200 после авторизации"):
            assert response.status_code == 200
        with allure.step("Запрос возвращает id"):
            assert courier_id != ""

    @allure.title("Ошибка при попытке авторизации несуществующего пользователя")
    def test_unregistered_courier_login(self):
        with allure.step("Передаем данные несуществующего пользователя"):
            login_data = {"login": generators.login_generator(), "password": generators.password_generator()}
            response = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", login_data)
        with allure.step("Запрос возвращает ошибку и код 404"):
            assert response.status_code == 404 and (response.json()) == ResponseBody.COURIER_ACCOUNT_NOT_FOUND

    @allure.title("Ошибка при попытке авторизации с незаполненным полем 'Пароль'")
    def test_courier_login_empty_password_error(self, create_courier):
        with allure.step("Передаем данные без пароля"):
            data_response = {"login": create_courier[2], "password": ""}
            response = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", data_response)
        with allure.step("Запрос возвращает ошибку и код 400"):
            assert response.status_code == 400 and (response.json()) == ResponseBody.COURIER_LOGIN_NOT_ENOUGH_DATA

    @allure.title("Ошибка при попытке авторизации с незаполненным полем 'Логин'")
    def test_courier_login_empty_login_error(self, create_courier):
        with allure.step("Передаем данные без логина"):
            data_response = {"login": "", "password": create_courier[3]}
        with allure.step("Запрос возвращает ошибку и код 400"):
            response = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", data_response)
            assert response.status_code == 400 and (response.json()) == ResponseBody.COURIER_LOGIN_NOT_ENOUGH_DATA
