import pytest
import tempfile
import os
from app import create_app


@pytest.fixture
def client():

    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        "TESTING": True,
        "DATABASE": db_path,
        "SECRET_KEY": "test-secret-key-for-pytest-123456"
    })

    with app.test_client() as client:
        yield client

    os.close(db_fd)
    os.unlink(db_path)


def test_user_registration(client):

    response = client.post("/auth/register", json={
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "python123"
    })

    assert response.status_code == 201
def test_duplicate_registration(client):

    user_data = {
        "name": "Test User",
        "email": "duplicate@example.com",
        "password": "python123"
    }

    first_response = client.post(
        "/auth/register",
        json=user_data
    )

    second_response = client.post(
        "/auth/register",
        json=user_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409
def test_user_login(client):
    # First, register a user
    client.post("/auth/register", json={
        "name": "Login User",
        "email": "login@example.com",
        "password": "python123"
    })

    # Then, try to log in
    response = client.post("/auth/login", json={
        "email": "login@example.com",
        "password": "python123"
    })

    assert response.status_code == 200
    assert "access_token" in response.get_json()
def test_invalid_login(client):

    response = client.post("/auth/login", json={
        "email": "wrong@example.com",
        "password": "wrongpassword"
    })

    assert response.status_code == 401