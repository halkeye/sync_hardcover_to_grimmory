from __future__ import annotations

import argparse
import json

import configargparse

from .enums import ReadingStatus
from .grimmory import Grimmory
from .hardcover import Hardcover


class Cli:
    def parse_args(self) -> argparse.Namespace:
        """Parse command-line arguments.

        Returns:
            Parsed argument namespace.
        """
        parser = configargparse.ArgumentParser()

        parser.add_argument(
            "-l",
            "--grimmory-login",
            env_var="GRIMMORY_USERNAME",
            required=True,
            help="Specify the login to access grimmory server",
        )

        parser.add_argument(
            "-p",
            "--grimmory-password",
            required=True,
            env_var="GRIMMORY_PASSWORD",
            help="Specify the password to access grimmory server",
        )

        parser.add_argument(
            "-g",
            "--grimmory-base-url",
            required=True,
            env_var="GRIMMORY_BASE_URL",
            help="Specify the url to access grimmory server",
        )

        parser.add_argument(
            "-a",
            "--hardcover-api-token",
            required=True,
            env_var="HARDCOVER_API_TOKEN",
            help="Specify the api token to talk to hardcover",
        )

        parser.add_argument(
            "-b",
            "--book-id",
            help="Single book id to process",
        )

        parser.add_argument(
            "--verbose",
            help="Verbose",
        )

        return parser.parse_args()

    def main(self) -> None:
        args = self.parse_args()

        grimmory = Grimmory.login(
                args.grimmory_base_url,
                args.grimmory_login,
                args.grimmory_password)

        grimmory_books = grimmory.get_all_books()

        hardcover = Hardcover(args.hardcover_api_token)
        hardcover_books = hardcover.get_all_books()
        print("Found",len(hardcover_books), "books on hardcover")

        for book in grimmory_books:
            if args.book_id and book["id"] != args.book_id:
                continue

            if args.verbose:
                print(json.dumps(book, indent=2))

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

            if grimmory_status == ReadingStatus.UNSET:
                if args.verbose:
                    print("book", book["metadata"]["title"], "old status", grimmory_status, "hardcover status", hardcover_book.status)
                grimmory.update_status(book["id"], hardcover_books[hardcover_id].status)
            elif grimmory_status != hardcover_book.status:
                if args.verbose:
                    print("book", book["metadata"]["title"], "already", grimmory_status)

            if hardcover_book.rating is not None:
                if args.verbose:
                    print("setting rating for book", book["metadata"]["title"], "to", hardcover_book.rating)
                grimmory.update_rating(book["id"], hardcover_book.rating)
