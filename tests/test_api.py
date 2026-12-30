
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    # Context manager triggers FastAPI startup and shutdown.
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def valid_payload():
    return {
        "area_sqft": 2000,
        "bedrooms": 4,
        "age_years": 3,
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["model_name"] == "house_price_prediction"
    assert data["model_version"] == "1.0.0"
    assert "commit_sha" in data
    assert isinstance(data["commit_sha"], str)
    assert data["commit_sha"]


def test_valid_prediction(client, valid_payload):
    response = client.post("/predict", json=valid_payload)

    assert response.status_code == 200
    assert response.json()["predicted_price"] > 0
    assert response.json()["model_version"] == "1.0.0"


@pytest.mark.parametrize(
    "missing_field",
    ["area_sqft", "bedrooms", "age_years"],
)
def test_missing_required_field_returns_422(
    client, valid_payload, missing_field
):
    payload = valid_payload.copy()
    del payload[missing_field]

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize(
    ("field", "invalid_value"),
    [
        ("area_sqft", "not-a-number"),
        ("bedrooms", "four"),
        ("age_years", "old"),
        ("bedrooms", 2.5),
    ],
)
def test_invalid_data_type_returns_422(
    client, valid_payload, field, invalid_value
):
    payload = valid_payload.copy()
    payload[field] = invalid_value

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize(
    ("field", "invalid_value"),
    [
        ("area_sqft", 0),
        ("area_sqft", 10001),
        ("bedrooms", 0),
        ("bedrooms", 11),
        ("age_years", -1),
        ("age_years", 101),
    ],
)
def test_out_of_range_values_return_422(
    client, valid_payload, field, invalid_value
):
    payload = valid_payload.copy()
    payload[field] = invalid_value

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize("invalid_payload", [[], "invalid", None])
def test_non_object_payload_returns_422(client, invalid_payload):
    response = client.post("/predict", json=invalid_payload)

    assert response.status_code == 422
