
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    # Context manager triggers FastAPI startup and shutdown
    with TestClient(app) as test_client:
        yield test_client


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["model_version"] == "1.0.0"


def test_valid_prediction(client):
    payload = {
        "area_sqft": 2000,
        "bedrooms": 4,
        "age_years": 3,
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert response.json()["predicted_price"] > 0
    assert response.json()["model_version"] == "1.0.0"


def test_invalid_prediction(client):
    payload = {
        "area_sqft": -100,
        "bedrooms": 4,
        "age_years": 3,
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
