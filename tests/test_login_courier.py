import allure
import pytest

from src.api.scooter_api import ScooterApi
from data import TestsData, ResponseBody
from generator import Generator


class TestLoginCourier:
    @allure.title('Тест успешного входа курьера')
    @allure.description('Проверка успешного входа курьера в аккаунт')
    def test_success_courier_login(self):
        scooter_api = ScooterApi()
        login = TestsData.test_courier_data['login']
        password = TestsData.test_courier_data['password']
        response = scooter_api.login_courier({'login': login, 'password': password})
        assert response.status_code == 200 and 'id' in response.json()

    @allure.title('Тест входа без всех обязательных данных')
    @allure.description('Проверка, что при попытке логина без передачи каких-либо из обязательных полей вернется ошибка')
    @pytest.mark.parametrize('login_courier_data', [
        {'login': TestsData.test_courier_data['login']},
        {'password': TestsData.test_courier_data['password']},
        {}
    ])
    def test_login_without_all_data(self, login_courier_data):
        scooter_api = ScooterApi()
        response = scooter_api.login_courier(login_courier_data)
        assert response.status_code == ResponseBody.COURIER_ACCOUNT_NOT_ENOUGH_DATA['code'] and response.json() ==  ResponseBody.COURIER_ACCOUNT_NOT_ENOUGH_DATA

    @allure.title('Тест входа с неверными данными')
    @allure.description('Проверка, что при попытке входа с неверными логином или паролем возвращается ошибка')
    @pytest.mark.parametrize('login_courier_data', [
        {'login': TestsData.test_courier_data['login'], 'password': Generator.password_generator()},
        {'login': Generator.login_generator(), 'password': TestsData.test_courier_data['password']}])
    def test_login_with_wrong_data(self, login_courier_data):
        scooter_api = ScooterApi()
        response = scooter_api.login_courier(login_courier_data)
        assert response.status_code == ResponseBody.COURIER_ACCOUNT_NOT_FOUND['code'] and response.json() == ResponseBody.COURIER_ACCOUNT_NOT_FOUND