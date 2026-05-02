import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_librarian_login(client):
    response = client.post(
        "/login",
        data={
            "email": "librarian@example.com",
            "password": "admin123"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Librarian" in response.data or b"Dashboard" in response.data


def test_librarian_dashboard(client):
    response = client.post(
        "/login",
        data={
            "email": "librarian@example.com",
            "password": "admin123"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Librarian" in response.data or b"Dashboard" in response.data


def test_add_book_requires_login(client):
    response = client.post(
        "/add_book",
        data={
            "title": "Test Book",
            "author": "Auto Tester",
            "isbn": "1234567890",
            "quantity": 5
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Sign In" in response.data or b"Login" in response.data
