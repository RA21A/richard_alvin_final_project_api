import requests
from config.config import *


def test_get_airport_id():
    response = requests.get(f"{base_url}airports")
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)


def test_get_airports_invalid_simulation():
    headers = {"X-Simulate": "invalid"}

    response = requests.get(f"{base_url}airports", headers=headers, timeout=15)

    assert response.status_code == 400
    print(response.status_code)
    print(response.text)
