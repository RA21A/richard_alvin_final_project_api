import os
import requests
from config.config import *


def test_create_favorite_airport():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}
    payload = {"airport_id": "NRT", "note": "good airport"}
    response = requests.post(f"{base_url}favorites", headers=headers, json=payload)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 201


def test_create_favorite_missing_airport_id():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}

    payload = {"note": "Invalid favorite data"}

    response = requests.post(
        f"{base_url}favorites", headers=headers, data=payload, timeout=15
    )

    # Cleanup jika API ternyata membuat resource
    if response.status_code == 201:
        favorite_id = response.json()["data"]["id"]

        cleanup = requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert cleanup.status_code == 204

    assert response.status_code == 422
    print(response.status_code)
    print(response.text)
