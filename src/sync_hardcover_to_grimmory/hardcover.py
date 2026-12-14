from dataclasses import dataclass

from gql import Client, gql
from gql.transport.requests import RequestsHTTPTransport

from .enums import ReadingStatus


@dataclass
class Book:
    slug: str
    rating: int | None
    status: ReadingStatus

class Hardcover:
    __access_token: str
    __base_url: str = "https://api.hardcover.app/v1/graphql"

    def __init__(self, access_token):
        self.__access_token = access_token

    @property
    def client(self) -> Client:
        transport = RequestsHTTPTransport(
            url=self.__base_url,
            verify=True,
            retries=3,
            headers={"Authorization": f"Bearer {self.__access_token}"},
        )
        return Client(transport=transport, fetch_schema_from_transport=False)

    def get_me(self):
        query = gql("""query { me { id, username } }""")
        result = self.client.execute(query)
        return result["me"][0]["id"]

    def get_all_books(self):
        user_id = self.get_me()

        query = gql(
            """
            query get_books($user_id: Int!, $offset: Int = 0, $limit: Int = 100) {
                user_books(
                    where: { user_id: {_eq: $user_id} }
                    distinct_on: book_id 
                    limit: $limit
                    offset: $offset
                ) {
                    book {
                        id
                        slug
                    }
                    status_id
                    rating
                }
            }
        """,
        )
        query.variable_values = {"user_id": user_id, "limit": 100, "offset": 0}

        books_by_slug = {}

        while True:
            result = self.client.execute_sync(query)
            if len(result["user_books"]) == 0:
                break
            query.variable_values["offset"] = (
                query.variable_values["offset"] + query.variable_values["limit"]
            )

            for book in result["user_books"]:
                slug = book["book"]["slug"]
                status = ReadingStatus.by_hardcover(book["status_id"])

                if status == ReadingStatus.UNSET:
                    continue

                books_by_slug[slug] = Book(
                        slug=book["book"]["slug"],
                        rating=book.get("rating"),
                        status=status
                        )

        return books_by_slug
