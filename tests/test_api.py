from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import MagicMock, patch
from decimal import Decimal
from datetime import datetime

client = TestClient(app)

def test_health_check():
    mock_connection = MagicMock()

    with patch("app.main.get_connection", return_value=mock_connection):
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    mock_connection.close.assert_called_once()

def test_create_transfer():
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchone.side_effect = [
        (1,),
        (1,),
        (
            11,
            1,
            1,
            Decimal("100.00"),
            Decimal("3.00"),
            Decimal("103.00"),
            "PENDING",
            datetime(2026, 12, 10, 10, 0, 0)
        )
    ]

    with patch("app.main.get_connection", return_value=mock_connection):
        response = client.post(
            "/transfers",
            json={
                "customerId": 1,
                "recipientId": 1,
                "amount": "100.00"
            }
        )

    assert response.status_code == 201
    assert response.json()["amount"] == "100.00"
    assert response.json()["fee"] == "3.00"
    assert response.json()["total"] == "103.00"
    assert response.json()["status"] == "PENDING"

def test_create_transfer_invalid_amount():
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchone.side_effect = [
        (1,),
        (1,)
    ]

    with patch("app.main.get_connection", return_value=mock_connection):
        response = client.post(
            "/transfers",
            json={
                "customerId": 1,
                "recipientId": 1,
                "amount": "5.00"
            }
        )

    assert response.status_code == 400
    assert response.json()["detail"] == "Transfer amount must be between 10 and 1000"