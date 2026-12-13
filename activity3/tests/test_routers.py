
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_ai_status():
    response = client.get("/ai/status")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI service is available",
        "status": "ready"
    }


def test_login_success():
    response = client.post(
        "/auth/login",
        params={
            "username": "admin",
            "password": "admin123"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"


def test_login_failure():
    response = client.post(
        "/auth/login",
        params={
            "username": "admin",
            "password": "wrong"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Invalid username or password"
