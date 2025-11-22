import allure
import pytest
from src.api.scooter_api import ScooterApi
from data import ResponseBody
from generator import Generator


class TestCreateCourier:
    @allure.title('Тест успешного создания курьера')
    @allure.description('Проверка, что при передаче всех необходимых данных курьер создается')
    def test_register_new_courier(self, generate_courier_data):
        scooter_api = ScooterApi()
        response = scooter_api.register_new_courier(generate_courier_data)
        assert response.status_code == ResponseBody.COURIER_CREATION_SUCCESS['code'] and response.json() == ResponseBody.COURIER_CREATION_SUCCESS['body']

    @allure.title('Тест создания двух одинаковых курьеров')
    @allure.description('Проверка, что при попытке создания одного и того же курьера дважды возвращается ошибка')
    def test_create_courier_twice(self, generate_courier_data):
        scooter_api = ScooterApi()
        # Создаём курьера
        scooter_api.register_new_courier(generate_courier_data)
        # Пытаемся создать курьера с теми же данными повторно
        response = scooter_api.register_new_courier(generate_courier_data)
        assert response.status_code == ResponseBody.COURIER_LOGIN_ALREADY_EXIST['code'] and response.json() == ResponseBody.COURIER_LOGIN_ALREADY_EXIST

    @allure.title('Тести создания курьера если не переданы все данные')
    @allure.description('Проверка, что при попытке создания курьера без одного из обязательных полей возвращается ошибка')
    @pytest.mark.parametrize('register_courier_data', [
        {'login': Generator.login_generator(), 'firstName': Generator.name_generator()},
        {'password': Generator.password_generator(), 'firstName': Generator.name_generator()}
    ])
    def test_register_new_courier_without_all_data(self, register_courier_data):
        scooter_api = ScooterApi()
        response = scooter_api.register_new_courier(register_courier_data)
        assert response.status_code == ResponseBody.COURIER_REGISTRATION_NOT_ENOUGH_DATA['code'] and response.json() == ResponseBody.COURIER_REGISTRATION_NOT_ENOUGH_DATA

