import pytest
import requests
import generators
from data import Url

@pytest.fixture
def create_courier():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()
    create_courier_body = {"login": login, "password": password, "firstName": name}
    login_courier_body = {"login": login, "password": password}
    requests.post(f"{Url.BASE_URL}{Url.CREATE_COURIER_URL}", json=create_courier_body)
    login_courier = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", json=login_courier_body)
    yield [create_courier_body, login_courier_body, login, password]
    requests.delete(f'{Url.BASE_URL}{Url.DELETE_COURIER_URL}{login_courier.json()["id"]}')

@pytest.fixture
def generate_courier_data():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()
    create_courier_body = {"login": login, "password": password, "firstName": name}
    login_courier_body = {"login": login, "password": password}

    yield [create_courier_body, login_courier_body, login, password]

    login_courier = requests.post(f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}", json=login_courier_body)
    requests.delete(f'{Url.BASE_URL}{Url.DELETE_COURIER_URL}{login_courier.json()["id"]}')
