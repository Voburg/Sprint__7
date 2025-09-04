import allure
import pytest
import requests
import generators
from data import Url, ResponseBody, DataForRegistrationCourier

class TestCreateNewCourier:

    @allure.title("Успешное создание курьера")
    def test_creation_courier_success(self, generate_courier_data):
        with allure.step("Создание курьера при передаче в ручку всех обязательных полей"):
            response = requests.post(f"{Url.BASE_URL}{Url.CREATE_COURIER_URL}", json=generate_courier_data[0])
        with allure.step("Запрос возвращает правильный код ответа (201)"):
            assert response.status_code == 201
        with allure.step("Запрос возвращает {'ok':true}"):
            assert response.json() == ResponseBody.COURIER_CREATION_SUCCESS

    @allure.title("Ошибка при создании двух одинаковых курьеров")
    def test_creation_courier_clone_error(self, create_courier):
        response = requests.post(f"{Url.BASE_URL}{Url.CREATE_COURIER_URL}", json=create_courier[0])
        with allure.step("При попытке создать двух одинаковых курьеров запрос возвращает ошибку и код ответа 409"):
            assert response.status_code == 409 and (response.json()) == ResponseBody.COURIER_NAME_ALREADY_EXIST

    @allure.title("Ошибка при создании курьера при отсутствии одного из полей (логина или пароля)")
    @pytest.mark.parametrize("data_setup", DataForRegistrationCourier.reg_data)
    def test_creation_courier_deficit_data_error(self, data_setup):
        response = requests.post(f"{Url.BASE_URL}{Url.CREATE_COURIER_URL}", data_setup)
        with allure.step("Если одного из обязательных полей нет, запрос возвращает ошибку и код ответа 400"):
            assert response.status_code == 400
            assert response.json() == ResponseBody.COURIER_REGISTRATION_NOT_ENOUGH_DATA

    @allure.title("Ошибка при создании курьера с существующим логином")
    def test_creation_courier_with_existing_login(self, create_courier):
        original_data = create_courier[0]
        new_password = generators.password_generator()
        duplicate_data = {"login": original_data["login"], "password": new_password}
        response = requests.post(f"{Url.BASE_URL}{Url.CREATE_COURIER_URL}", json=duplicate_data)
        with allure.step("При попытке создания курьера с существующим логином запрос возвращает ошибку и код ответа 409"):
            assert response.status_code == 409 and (response.json()) == ResponseBody.COURIER_NAME_ALREADY_EXIST
