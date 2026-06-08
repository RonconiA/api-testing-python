import requests


def test_post_success():

    payload = {
        "title": "QA Test",
        "body": "API Automation",
        "userId": 1
    }

    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json=payload
    )

    assert response.status_code == 201


def test_unauthorized():

    response = requests.post(
        "https://reqres.in/api/login"
    )

    assert response.status_code == 401