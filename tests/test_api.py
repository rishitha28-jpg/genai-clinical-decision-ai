from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_root():
    """
    Test root endpoint
    """
    response = client.get("/")

    assert response.status_code == 200
    data = response.json()

    assert "message" in data
    assert data["status"] == "healthy"


def test_analyze_success():
    """
    Test valid analyze request
    """
    response = client.post(
        "/api/v1/analyze",
        json={"question": "Patient has fever and cough"}
    )

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "success"
    assert "data" in data
    assert "response" in data["data"]


def test_analyze_empty_input():
    """
    Test empty input handling
    """
    response = client.post(
        "/api/v1/analyze",
        json={"question": ""}
    )

    assert response.status_code == 400


def test_analyze_invalid_payload():
    """
    Test missing field
    """
    response = client.post(
        "/api/v1/analyze",
        json={}
    )

    assert response.status_code == 422  # validation error