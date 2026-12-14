
import pytest
from backend.app import create_app


@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_finance.db"

    app = create_app({
        "TESTING": True,
        "DATABASE": str(test_db)
    })

    return app.test_client()


def test_save_transaction(client):
    response = client.post("/transaction", json={
        "id": "TXN101",
        "amount": 50000,
        "invoice_amount": 45000
    })

    assert response.status_code == 201
    assert response.json["id"] == "TXN101"


def test_retrieve_transaction(client):
    client.post("/transaction", json={
        "id": "TXN101",
        "amount": 50000,
        "invoice_amount": 45000
    })

    response = client.get("/transaction/TXN101")

    assert response.status_code == 200
    assert response.json["amount"] == 50000
    assert response.json["invoice_amount"] == 45000


def test_missing_transaction(client):
    response = client.get("/transaction/UNKNOWN")

    assert response.status_code == 404


def test_invalid_transaction(client):
    response = client.post("/transaction", json={
        "id": "TXN102",
        "amount": -500,
        "invoice_amount": 450
    })

    assert response.status_code == 400
