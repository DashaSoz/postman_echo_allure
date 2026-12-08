
import requests
import pytest
import allure


@pytest.fixture
def base_url():
    return "https://postman-echo.com"


@allure.title("GET request with query parameters")
@allure.description(
    "Verify that the GET endpoint correctly receives and returns "
    "query parameters."
)
def test_get(base_url):

    params = {
        "name": "TestUser",
        "age": "36"
    }

    with allure.step("Send GET request with query parameters"):
        response = requests.get(
            f"{base_url}/get",
            params=params,
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify returned query parameters"):
        data = response.json()
        assert data["args"] == params


@allure.title("GET request with repeated query parameters")
@allure.description(
    "Verify that multiple values of the same query parameter "
    "are correctly returned in the response."
)
def test_get_repeated_params(base_url):

    params = [
        ("color", "blue"),
        ("color", "green")
    ]

    with allure.step("Send GET request with repeated parameters"):
        response = requests.get(
            f"{base_url}/get",
            params=params,
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify both parameter values are returned"):
        data = response.json()
        assert data["args"]["color"] == ["blue", "green"]


@allure.title("POST request with JSON payload")
@allure.description(
    "Verify that the POST endpoint correctly receives and returns "
    "JSON data."
)
def test_post_json(base_url):

    payload = {
        "course": "Python",
        "length": 14,
        "available": True
    }

    with allure.step("Send POST request with JSON payload"):
        response = requests.post(
            f"{base_url}/post",
            json=payload,
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify returned JSON data"):
        data = response.json()
        assert data["json"] == payload


@allure.title("POST request to GET endpoint returns 404")
@allure.description(
    "Verify that sending a POST request to the GET endpoint "
    "returns the expected 404 status code."
)
def test_post_to_get_endpoint_returns_404(base_url):

    with allure.step("Send POST request to GET endpoint"):
        response = requests.post(
            f"{base_url}/get",
            timeout=10
        )

    with allure.step("Verify response status code is 404"):
        assert response.status_code == 404


@allure.title("DELETE request to delete endpoint")
@allure.description(
    "Verify that the DELETE endpoint processes the request "
    "and returns the correct URL."
)
def test_delete(base_url):

    with allure.step("Send DELETE request"):
        response = requests.delete(
            f"{base_url}/delete",
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify the returned request URL"):
        data = response.json()
        assert data["url"] == f"{base_url}/delete"


@allure.title("POST request with form data")
@allure.description(
    "Verify that the POST endpoint correctly receives "
    "and returns x-www-form-urlencoded data."
)
def test_post_form(base_url):

    form_data = {
        "username": "TestUser",
        "course": "Python"
    }

    with allure.step("Send POST request with form data"):
        response = requests.post(
            f"{base_url}/post",
            data=form_data,
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify returned form data"):
        data = response.json()
        assert data["form"] == form_data


@allure.title("POST request with plain text payload")
@allure.description(
    "Verify that the POST endpoint correctly receives "
    "and returns plain text data."
)
def test_post_text(base_url):

    text = "Hello, Postman!"

    with allure.step("Send POST request with plain text"):
        response = requests.post(
            f"{base_url}/post",
            data=text,
            headers={"Content-Type": "text/plain"},
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify returned text data"):
        data = response.json()
        assert data["data"] == text


@allure.title("GET request with custom headers")
@allure.description(
    "Verify that custom HTTP headers are correctly sent "
    "and returned by the endpoint."
)
def test_custom_headers(base_url):

    headers = {
        "Course": "Python",
        "Student": "TestUser"
    }

    with allure.step("Send GET request with custom headers"):
        response = requests.get(
            f"{base_url}/get",
            headers=headers,
            timeout=10
        )

    with allure.step("Verify response status code is 200"):
        assert response.status_code == 200

    with allure.step("Verify custom headers in the response"):
        data = response.json()
        assert data["headers"]["course"] == "Python"
        assert data["headers"]["student"] == "TestUser"
