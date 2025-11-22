class TestsData:
    test_courier_data = {
        "login": "IvanovI",
        "password": "123456",
        "firstName": "Иванов"
    }

    test_data_for_order = {
        'firstName': 'Naruto',
        'lastName': 'Uzumaki',
        'address': 'Konoha',
        'metroStation': 3,
        'phone': '+79876543321',
        'rentTime': 3,
        'deliveryDate': '2025-11-21',
        'comment': 'Saske!!!'
    }

    scooter_color = [['BLACK'], ['GREY'], ['BLACK', 'GREY'], None]


class ResponseBody:
    COURIER_CREATION_SUCCESS = {'code': 201,  'body': {'ok': True}}
    COURIER_LOGIN_ALREADY_EXIST = {'code': 409, 'message': 'Этот логин уже используется. Попробуйте другой.'}
    COURIER_REGISTRATION_NOT_ENOUGH_DATA = {'code': 400, 'message': 'Недостаточно данных для создания учетной записи'}
    COURIER_ACCOUNT_NOT_FOUND = {'code': 404, 'message': 'Учетная запись не найдена'}
    COURIER_ACCOUNT_NOT_ENOUGH_DATA = {'code': 400, 'message': 'Недостаточно данных для входа'}
