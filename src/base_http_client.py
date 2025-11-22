import requests
from curl import main_url


class BaseHttpClient:
    @staticmethod
    def get(url, params=None):
        return requests.get(f'{main_url}/{url}', params=params)

    @staticmethod
    def post(url, data=None):
        return requests.post(f'{main_url}/{url}', data=data)

    @staticmethod
    def put(url, params=None):
        return requests.put(f'{main_url}/{url}', params=params)

    @staticmethod
    def delete(url, params=None):
        return requests.get(f'{main_url}/{url}', params=params)