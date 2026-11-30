import os
import requests
from config.config import *


def test_clear_all_favorite():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}
    response = requests.delete(f"{base_url}favorites/clear_all", headers=headers)
    assert response.status_code == 204


def test_clear_all_favorite_without_token():
    response = requests.delete(f"{base_url}favorites/clear_all", timeout=15)

    assert response.status_code == 401
    print(response.status_code)
    print(response.text)
