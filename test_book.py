import os
import json
import sys
import pytest

# Allow import from project root
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app, BOOKS_FILE

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def setup_function():
    # Reset books.json before each test
    with open(BOOKS_FILE, "w") as f:
        json.dump([], f)

# -------------------------------
# TEST: Librarian can add book
# -------------------------------
def test_add_book_as_librarian(client):
    with client.session_transaction() as sess:
        sess["role"] = "librarian"

    response = client.post(
        "/add_book",
        data={
            "title": "Python Basics",
            "author": "Guido",
            "category": "Programming",
            "quantity": "5"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    with open(BOOKS_FILE, "r") as f:
        books = json.load(f)

    assert len(books) == 1
    assert books[0]["title"] == "Python Basics"
    assert books[0]["issued"] == 0

# -------------------------------
# TEST: Student cannot add book
# -------------------------------
def test_add_book_as_student(client):
    with client.session_transaction() as sess:
        sess["role"] = "student"

    response = client.post(
        "/add_book",
        data={
            "title": "Unauthorized Book",
            "author": "Hacker",
            "category": "Hack",
            "quantity": "1"
        }
    )

    assert response.status_code == 302  # redirect

    with open(BOOKS_FILE, "r") as f:
        books = json.load(f)

    assert len(books) == 0

