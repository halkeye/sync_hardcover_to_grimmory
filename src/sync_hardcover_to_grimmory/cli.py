from __future__ import annotations

import argparse
import json
import os

from .enums import ReadingStatus
from .grimmory import Grimmory
from .hardcover import Hardcover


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

class Cli:
    def parse_args(self) -> argparse.Namespace:
        """Parse command-line arguments.

        Returns:
            Parsed argument namespace.
        """
        parser = argparse.ArgumentParser()

        parser.add_argument(
            "-l",
            "--grimmory-login",
            action=EnvDefault,
            envvar="GRIMMORY_USERNAME",
            help="Specify the login to access grimmory server",
        )

        parser.add_argument(
            "-p",
            "--grimmory-password",
            action=EnvDefault,
            envvar="GRIMMORY_PASSWORD",
            help="Specify the password to access grimmory server",
        )

        parser.add_argument(
            "-g",
            "--grimmory-base-url",
            action=EnvDefault,
            envvar="GRIMMORY_BASE_URL",
            help="Specify the url to access grimmory server",
        )

        parser.add_argument(
            "-a",
            "--hardcover-api-key",
            action=EnvDefault,
            envvar="HARDCOVER_API_KEYU",
            help="Specify the api key to talk to hardcover",
        )

        return parser.parse_args()

    def main(self) -> None:
        grimmory = Grimmory.login(
            os.environ["GRIMMORY_BASE_URL"],
            os.environ["GRIMMORY_USERNAME"],
            os.environ["GRIMMORY_PASSWORD"],
        )

        grimmory_books = grimmory.get_all_books()

        hardcover = Hardcover(os.environ["HARDCOVER_API_TOKEN"])
        hardcover_books = hardcover.get_all_books()
        print("Found",len(hardcover_books), "books on hardcover")

        for book in grimmory_books:
            if book["id"] != 175:
                continue

            # print(json.dumps(book, indent=2))

            if "metadata" not in book:
                print("no metadata for", book["id"])
                continue
            if "hardcoverId" not in book["metadata"]:
                print("no hardcover id for", book["id"])
                continue

            hardcover_id = book["metadata"]["hardcoverId"]
            if hardcover_id not in hardcover_books:
                print("hardcover_id ", hardcover_id, " not found")
                continue

            grimmory_status = ReadingStatus.by_grimmory(book.get("readStatus"))
            hardcover_book = hardcover_books[hardcover_id]

            if grimmory_status != hardcover_book.status:
                print("book", book["metadata"]["title"], "old status", grimmory_status, "hardcover status", hardcover_book.status)
                grimmory.update_status(book["id"], hardcover_books[hardcover_id])
            else:
                print("book", book["metadata"]["title"], "already", grimmory_status)

            if hardcover_book.rating is not None:
                print("setting rating for book", book["metadata"]["title"], "to", hardcover_book.rating)
                grimmory.update_rating(book["id"], hardcover_book.rating)

            # print(json.dumps(book, indent=2))
            # grimmory_status = ReadingStatus.by_grimmory(book["status"])
            # print(grimmory_status)
            # break

            # hardcover_books[hardcover_id] = book
