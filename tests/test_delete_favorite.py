import os
import token
import requests
from config.config import *


def test_delete_favorite_valid_id(token):
    headers = {"Authorization": f"Bearer token={token}"}

    payload = {"airport_id": "KIX", "note": "Favorite to delete"}

    # Create favorite sebagai precondition
    create_response = requests.post(
        f"{base_url}favorites", headers=headers, data=payload, timeout=15
    )

    assert create_response.status_code == 201

    favorite_id = create_response.json()["data"]["id"]

    try:
        # Delete favorite
        response = requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert response.status_code == 204
        assert response.content == b""

        # Verify favorite sudah terhapus
        verification = requests.get(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert verification.status_code == 404

        print(response.status_code)

    finally:
        cleanup = requests.delete(
            f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
        )

        assert cleanup.status_code in (204, 404)


def test_delete_favorite_invalid_id(token):
    headers = {"Authorization": f"Bearer token={token}"}

    favorite_id = 0

    # Pastikan ID tidak tersedia
    verification = requests.get(
        f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
    )

    assert verification.status_code == 404

    response = requests.delete(
        f"{base_url}favorites/{favorite_id}", headers=headers, timeout=15
    )

    assert response.status_code == 404
    print(response.status_code)
    print(response.text)
