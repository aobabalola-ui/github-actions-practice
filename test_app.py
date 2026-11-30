

from app import app, get_balance


def test_get_balance():
    assert get_balance() == 1500


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_balance_api():
    client = app.test_client()
    response = client.get("/balance")
    assert response.status_code == 200
    assert response.json["balance"] == 1500


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"
