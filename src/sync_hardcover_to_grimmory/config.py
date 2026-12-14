import argparse

from __future__ import annotations
from dataclasses import dataclass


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
