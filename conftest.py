import pytest
from generator import Generator
from src.api.scooter_api import ScooterApi


@pytest.fixture
def generate_courier_data():
    login = Generator.login_generator()
    password = Generator.password_generator()
    name = Generator.name_generator()
    create_courier_body = { 'login': login, 'password': password, 'firstName': name }
    yield create_courier_body
    scooter_api = ScooterApi()
    login_courier_data = scooter_api.login_courier({'login': login, 'password': password}).json()
    if 'id' in login_courier_data:
        scooter_api.delete_courier(login_courier_data['id'])