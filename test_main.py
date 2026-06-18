"""Tests for FastAPI checksum endpoints."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_welcome_message() -> None:
    """Root endpoint should return welcome message with participant name."""

    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert "message" in body
    assert "Built by participant:" in body["message"]


def test_generate_checksum_success() -> None:
    """POST /generate should return deterministic SHA-256 checksum."""

    response = client.post("/generate", json={"text": "hello"})
    assert response.status_code == 200
    assert response.json() == {
        "checksum": "2cf24dba5fb0a30e26e83b2ac5b9e29e"
        "1b161e5c1fa7425e73043362938b9824"
    }


def test_generate_checksum_missing_text() -> None:
    """POST /generate should fail when text field is missing."""

    response = client.post("/generate", json={})
    assert response.status_code == 422


def test_generate_checksum_empty_text() -> None:
    """POST /generate should fail when text is empty."""

    response = client.post("/generate", json={"text": ""})
    assert response.status_code == 422
