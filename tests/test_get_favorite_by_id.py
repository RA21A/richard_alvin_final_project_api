import os
import requests
from config.config import *


def test_get_favorite_by_id():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}

    payload = {"airport_id": "KIX", "note": "QA GET favorite test"}

    # Create favorite sebagai precondition
    create_response = requests.post(
        f"{base_url}favorites", headers=headers, data=payload, timeout=15
    )

    assert create_response.status_code == 201

    favorite_id = create_response.json()["data"]["id"]

    try:
        # Get favorite by ID
        response = requests.get(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert response.status_code == 200

        json_response = response.json()

        assert json_response["data"]["id"] == favorite_id
        assert json_response["data"]["type"] == "favorite"

        print(response.status_code)
        print(response.text)

    finally:
        # Cleanup test data
        cleanup = requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert cleanup.status_code in (204, 404)


def test_get_favorite_invalid_id():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}

    favorite_id = 0

    response = requests.get(
        f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
    )

    assert response.status_code == 404
    print(response.status_code)
    print(response.text)
