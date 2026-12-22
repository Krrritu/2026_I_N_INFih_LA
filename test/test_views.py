from hello_world import app


def test_outputs():
    response = app.test_client().get('/outputs')
    assert response.status_code == 200
    assert response.get_data(as_text=True).split(', ') == [
        'plain', 'plain_uppercase', 'plain_lowercase', 'json'
    ]


def test_json():
    response = app.test_client().get('/?output=json')
    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {'imie': 'Paweł', 'msg': 'Hello World!'}


def test_default():
    response = app.test_client().get('/')
    assert response.get_data(as_text=True) == 'Paweł Hello World!'
