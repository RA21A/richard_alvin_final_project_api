import os
import requests
from config.config import *


def test_create_favorite_airport():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}
    payload = {
        "note": "sudah di update nih",
    }
    response = requests.patch(
        f"{base_url}/favorites/49000", headers=headers, json=payload
    )
    assert response.status_code == 404
    print(response.status_code)
    print(response.text)


def test_update_airport_note_valid_id():
    headers = {"Authorization": (f"Bearer token={os.environ['AIRPORTGAP_TOKEN']}")}

    create_payload = {"airport_id": "KIX", "note": "Original airport note"}

    # Create favorite sebagai precondition
    create_response = requests.post(
        f"{base_url}favorites", headers=headers, data=create_payload, timeout=15
    )

    assert create_response.status_code == 201

    favorite_id = create_response.json()["data"]["id"]

    try:
        payload = {"note": "Updated airport note"}

        # Update favorite note
        response = requests.patch(
            f"{base_url}favorites/{favorite_id}",
            headers=headers,
            data=payload,
            timeout=15,
        )

        assert response.status_code == 200

        json_response = response.json()

        assert json_response["data"]["id"] == favorite_id

        assert json_response["data"]["attributes"]["note"] == payload["note"]

        print(response.status_code)
        print(response.text)

    finally:
        # Cleanup test data
        cleanup = requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert cleanup.status_code in (204, 404)
