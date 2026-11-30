import os
import requests
from config.config import *


def test_get_all_favorites():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}

    response = requests.get(f"{base_url}favorites", headers=headers, timeout=15)

    assert response.status_code == 200

    json_response = response.json()
    assert isinstance(json_response["data"], list)

    print(response.status_code)
    print(response.text)


def test_get_all_favorites_without_token():
    response = requests.get(f"{base_url}favorites", timeout=15)

    assert response.status_code == 401
    print(response.status_code)
    print(response.text)
