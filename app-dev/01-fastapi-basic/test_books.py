from http import HTTPStatus
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient

import main


class CreateBookTests(TestCase):
    def test_invalid_publication_year_returns_422(self):
        with TestClient(main.app) as client:
            response = client.post(
                "/books",
                json={"title": "파이썬 실습 노트", "author": "김지현", "year": 1899},
            )

        self.assertEqual(response.status_code, HTTPStatus.UNPROCESSABLE_ENTITY)
        self.assertIn(
            ["body", "year"], [error["loc"] for error in response.json()["detail"]]
        )

    def test_create_book_then_get_it_by_returned_id(self):
        book = {"title": "파이썬 실습 노트", "author": "김지현", "year": 2024}
        with patch.object(main, "books", main.books.copy()), TestClient(main.app) as client:
            create_response = client.post("/books", json=book)
            self.assertEqual(create_response.status_code, HTTPStatus.CREATED)
            created_book = create_response.json()
            book_id = created_book["id"]

            get_response = client.get(f"/books/{book_id}")

        self.assertEqual(get_response.status_code, HTTPStatus.OK)
        self.assertEqual(get_response.json(), created_book)
