import requests
from config.config import *


def test_airport_distance():
    payload = {"from": "HLP", "to": "NRT"}
    response = requests.post(f"{base_url}/airports/distance", json=payload)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)


def test_airport_distance_missing_destination():
    payload = {"from": "HLP"}

    response = requests.post(f"{base_url}airports/distance", data=payload, timeout=15)

    assert response.status_code == 422
    print(response.status_code)
    print(response.text)
