"""Unit tests for the FastAPI web application."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "running"
    assert data["health_url"] == "/health"


def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "timestamp" in data


def test_system_info() -> None:
    response = client.get("/api/info")
    assert response.status_code == 200
    data = response.json()
    assert "hostname" in data
    assert "python_version" in data


def test_greet() -> None:
    response = client.get("/api/greet/Jenkins")
    assert response.status_code == 200
    assert "Hello, Jenkins!" in response.json()["message"]
