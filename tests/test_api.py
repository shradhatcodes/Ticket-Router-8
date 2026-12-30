
from fastapi.testclient import TestClient
from app.main import app

def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_valid_ticket_prediction():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={
                "subject": "Unable to reset password",
                "description": "The reset link is not working."
            }
        )

    assert response.status_code == 200
    assert "predicted_queue" in response.json()


def test_empty_ticket_is_rejected():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={
                "subject": "",
                "description": "Cannot access my account."
            }
        )

    assert response.status_code == 422
