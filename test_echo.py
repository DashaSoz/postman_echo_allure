import requests
import pytest


@pytest.fixture
def base_url():
    return "https://postman-echo.com"



def test_get(base_url):
    # проверяю метод GET с параметрами

    params = {
                "name": "Leo",
                "age": "36"
            }
   
    response = requests.get(f"{base_url}/get", params=params)

    assert response.status_code == 200
    data = response.json()
    assert data["args"] == params


def test_get_repeated_params(base_url):
    # проверяю что в поле дата оба параметра запишутся

    params = [
        ("color", "blue"),
        ("color", "green")
    ]

    response = requests.get(f"{base_url}/get", params=params)

    assert response.status_code == 200
    data = response.json()
    assert data["args"]["color"] == ["blue","green"]


def test_post_json(base_url):
    # метод POST, передача данных в теле запроса в формате json

    payload = {
        "course": "Python",
        "length": 14,
        "available": True
    }

    response = requests.post(f"{base_url}/post", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["json"] == payload


def test_post_with_get_returns_404(base_url):
    # проверяю что два метода сразу выдают код 404

    response = requests.post(f"{base_url}/get")

    assert response.status_code == 404


def test_delete(base_url):
    #проверяю метод DELETE

    response = requests.delete(f"{base_url}/delete")

    assert response.status_code == 200
    data = response.json()
    assert data["url"] == f"{base_url}/delete"    


def test_post_form(base_url):
    # проверяю отправку данных в форме x-www-form-urlencoded

    form_data = {
        "username": "Daria",
        "course": "Python"
    }

    response = requests.post(f"{base_url}/post", data=form_data)

    assert response.status_code == 200
    data = response.json()
    assert data["form"] == form_data


def test_post_text(base_url):
    # передача текста методом POST

    text = "Hello, Postman!"

    response = requests.post(
        f"{base_url}/post", data=text, headers={"Content-Type": "text/plain"})

    assert response.status_code == 200
    data = response.json()
    assert data["data"] == text  


def test_custom_headers(base_url):
    # добавление пользовательских headers
    
    headers = {
        "Course": "Python",
        "Student": "Daria"
    }

    response = requests.get(f"{base_url}/get", headers=headers)

    assert response.status_code == 200
    data = response.json()
    assert data["headers"]["course"] == "Python"
    assert data["headers"]["student"] == "Daria"    