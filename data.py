import generators

class Url:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    CREATE_COURIER_URL = "/api/v1/courier"
    LOGIN_COURIER_URL = "/api/v1/courier/login"
    DELETE_COURIER_URL = "/api/v1/courier"
    CREATE_ORDER_URL = "/api/v1/orders"
    GET_ORDER_LIST_URL = "/api/v1/orders"
    CANCEL_ORDER_URL = "/api/v1/orders/cancel?track="
    TRACK_ORDER_URL = "/api/v1/orders/track?t="

class DataForRegistration:
    reg_data = [
        {"login": generators.login_generator(), "password": generators.password_generator(), "firstName": generators.name_generator()}
    ]

class DataForRegistrationCourier:
    reg_data = [
        {"password": generators.password_generator(), "first_name": generators.name_generator()},
        {"login": generators.login_generator(), "first_name": generators.name_generator()}
    ]

class ResponseBody:
    COURIER_CREATION_SUCCESS = {"ok": True}
    COURIER_NAME_ALREADY_EXIST = {"code": 409, "message": "Этот логин уже используется. Попробуйте другой."}
    COURIER_REGISTRATION_NOT_ENOUGH_DATA = {"code": 400, "message": "Недостаточно данных для создания учетной записи"}
    COURIER_ACCOUNT_NOT_FOUND = {"code": 404, "message": "Учетная запись не найдена"}
    COURIER_LOGIN_NOT_ENOUGH_DATA = {"code": 400, "message": "Недостаточно данных для входа"}

class Flags:
    SUCCESSFUL_ORDER_CREATION = "track"
    SUCCESSFUL_GET_ORDER_LIST = "orders"


class DataForOrder:
    order_data = {
        "firstName": "Oleg",
        "lastName": "Uchitel",
        "address": "Testovaya 16",
        "metroStation": 4,
        "phone": "+79218678885",
        "rentTime": 5,
        "deliveryDate": "2025-09-02",
        "comment": "Печеньки захвати",
    }
    scooter_color = [["BLACK"], ["GREY"], (["BLACK"], ["GREY"]), [""]]
