import allure

from src.api.scooter_api import ScooterApi


class TestOrdersList:
    @allure.title('Тест получения списка заказов')
    @allure.description('Проверка что мы можем получить список заказов')
    def test_get_order_list(self):
        scooter_api = ScooterApi()
        response = scooter_api.get_orders()
        assert response.status_code == 200 and 'orders' in response.json()