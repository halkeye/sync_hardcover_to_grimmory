import json
import urllib.parse

import requests

from .enums import ReadingStatus


class Grimmory:
    _base_url: str
    _access_token: str

    @classmethod
    def login(cls, base_url, username, password) -> Grimmory:
        response = requests.post(
            f"{base_url}/api/v1/auth/login",
            timeout=10,
            json={"username": username, "password": password},
        )
        response.raise_for_status()
        ret = Grimmory()
        ret._base_url = base_url
        ret._access_token = response.json()["accessToken"]
        return ret

    def get_all_books(self):
        params = {"withDescription": "false", "stripForListView": "false"}
        response = requests.get(
            f"{self._base_url}/api/v1/books?{urllib.parse.urlencode(params)}",
            timeout=10,
            headers={"Authorization": f"Bearer {self._access_token}"},
        )
        response.raise_for_status()
        return response.json()

    def update_status(self, book_id: int, status: ReadingStatus) -> None:
        if status == ReadingStatus.UNSET:
            return

        body = {"bookIds": [book_id], "status": status.grimmory_value}

        response = requests.post(
            f"{self._base_url}/api/v1/books/status",
            timeout=10,
            json=body,
            headers={"Authorization": f"Bearer {self._access_token}"},
        )
        response.raise_for_status()

    def update_rating(self, book_id: int, rating: int) -> None:
        body = {"ids": [book_id], "rating": rating}

        response = requests.put(
            f"{self._base_url}/api/v1/books/personal-rating",
            timeout=10,
            json=body,
            headers={"Authorization": f"Bearer {self._access_token}"},
        )
        response.raise_for_status()
