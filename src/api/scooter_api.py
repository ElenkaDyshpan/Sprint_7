import allure
from src.base_http_client import BaseHttpClient
from curl import *

class ScooterApi(BaseHttpClient):
    @allure.step('[POST] запрос на создание курьера')
    def register_new_courier(self, register_data):
        return self.post(courier_url, data=register_data)

    @allure.step('[POST] запрос для логина курьера')
    def login_courier(self, login_data):
        return self.post(courier_login_url, data=login_data)

    @allure.step('[POST] запрос для создания заказа')
    def create_order(self, new_order_data):
        return self.post(orders_url, data=new_order_data)

    @allure.step('[GET] запрос на получение списка заказов')
    def get_orders(self):
        return self.get(orders_url)

    @allure.step('[DELETE] запрос на удаление курьера')
    def delete_courier(self, courier_id):
        return self.delete(courier_url, params={'id': courier_id})

    @allure.step('[PUT] запрос для отмены заказа')
    def cancel_order(self, order_id):
        return self.put(cancel_order_url, params={'track': order_id})