#!/usr/bin/env -S uv run --script
# pylint: disable=C0114,C0116,C0115
# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "gql>=4.4.0",
#     "requests>=2.34.2",
# ]
# ///

from __future__ import annotations

import argparse
import json
import logging
import os
import urllib.parse
from dataclasses import dataclass

import requests
from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport

logger = logging.getLogger(__name__)


class EnvDefault(argparse.Action):
    def __init__(self, envvar, required=True, default=None, **kwargs):
        if envvar:
            if envvar in os.environ:
                default = os.environ[envvar]
        if required and default:
            required = False
        super().__init__(default=default, required=required, **kwargs)

    def __call__(self, parser, namespace, values, option_string=None):
        setattr(namespace, self.dest, values)

def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        Parsed argument namespace.
    """
    parser=argparse.ArgumentParser()

    parser.add_argument(
        "-l", "--grimmory-login", action=EnvDefault, envvar='GRIMMORY_USERNAME', 
        help="Specify the login to access grimmory server")

    parser.add_argument(
        "-p", "--grimmory-password", action=EnvDefault, envvar='GRIMMORY_PASSWORD', 
        help="Specify the password to access grimmory server")

    parser.add_argument(
        "-g", "--grimmory-base-url", action=EnvDefault, envvar='GRIMMORY_BASE_URL', 
        help="Specify the url to access grimmory server")

    parser.add_argument(
        "-a", "--hardcover-api-key", action=EnvDefault, envvar='HARDCOVER_API_KEYU', 
        help="Specify the api key to talk to hardcover")

    return parser.parse_args()


def setup_logging(level: str = "info") -> None:
    """Configure root logger and suppress noisy third-party loggers.

    Args:
        level: Logging level as a string (e.g., "debug", "info", "warning").
    """
    logging.basicConfig(
        level=level.upper(),
        format="[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
        handlers=[logging.FileHandler("pysub.log"), logging.StreamHandler()],
    )

@dataclass(frozen=True)
class Config:  # pylint: disable=too-many-instance-attributes
    """Configuration for subtitle generation.

    This dataclass holds all configuration options for transcription and translation.
    Use Config.from_args() to create an instance from parsed command-line arguments.
    """

    grimmory_login: str
    grimmory_password: str
    grimmory_base_url: str
    grimmory_access_token: str
    hardcover_api_key: str

    @classmethod
    def from_args(cls, args: argparse.Namespace) -> Config:
        return cls(
            grimmory_access_token="",
            grimmory_login=args.grimmory_login,
            grimmory_password=args.grimmory_password,
            grimmory_base_url=args.grimmory_base_url,
            hardcover_api_key=args.hardcover_api_key,
        )


def grimmory_login(base_url, username, password):
    response = requests.post(
            f"{base_url}/api/v1/auth/login",
            timeout=10,
            json={"username": username, "password": password})
    response.raise_for_status()
    return response.json()['accessToken']

def grimmory_get_all_books(base_url, access_token):
    params = {'withDescription': 'false', 'stripForListView': 'false'}
    response = requests.get(
            f"{base_url}/api/v1/books?{urllib.parse.urlencode(params)}",
            timeout=10,
            headers={"Authorization": f"Bearer {access_token}"})
    response.raise_for_status()
    return response.json()


def hardcover_get_all_books(access_token):
    transport = AIOHTTPTransport(url="https://countries.trevorblades.com/")
    client = Client(transport=transport)

    query = gql("""
        query {
          continents {
            code
            name
          }
        }
    """)

    result = client.execute(query)

def main() -> None:
    access_token = grimmory_login(
            os.environ["GRIMMORY_BASE_URL"],
            os.environ["GRIMMORY_USERNAME"],
            os.environ["GRIMMORY_PASSWORD"]
            )
    books = grimmory_get_all_books(os.environ["GRIMMORY_BASE_URL"], access_token)
    hardcover_books = {}
    for book in books:
        hardcover_books[book["metadata"]["hardcoverId"]] = book
        print(json.dumps(book, indent=2))




if __name__ == "__main__":
    main()
