from fastapi.testclient import TestClient

from app.api.fastapi_app import app

client = TestClient(app)

HTTP_OK = 200


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == HTTP_OK
    assert response.json() == {"status": "ok"}


def test_model_info() -> None:
    response = client.get("/model-info")
    assert response.status_code == HTTP_OK
    assert response.json()["name"] == "Linear Regression"


def test_predict() -> None:
    response = client.post("/predict", json={"area": 50, "rooms": 2})
    assert response.status_code == HTTP_OK
    assert "predicted_price" in response.json()
