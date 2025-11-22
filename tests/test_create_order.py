import json

import allure
import pytest
from data import TestsData
from src.api.scooter_api import ScooterApi


class TestCreateOrder:
    @allure.title('Тест успешного создания заказа')
    @allure.description('Проверка, что заказ успешно создается')
    @pytest.mark.parametrize('color', TestsData.scooter_color)
    def test_create_scooter_order(self, color):
        scooter_api = ScooterApi()
        create_order_data = TestsData.test_data_for_order
        create_order_data['color'] = color
        serialized_order_data = json.dumps(create_order_data)
        response = scooter_api.create_order(serialized_order_data)
        assert response.status_code == 201 and 'track' in response.json()
        track = response.json()['track']
        scooter_api.cancel_order(track)