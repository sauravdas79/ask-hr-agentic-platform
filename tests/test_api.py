from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_leave_balance_demo():
    response = client.post(
        "/chat",
        json={
            "message": "What is my leave balance?",
            "employee_id": "E1001",
        },
    )

    assert response.status_code == 200
    assert response.json()["data"]["annual_leave_balance_days"] == 18


def test_parental_leave_requires_human_review():
    response = client.post(
        "/chat",
        json={
            "message": "Am I eligible for parental leave in India?",
            "employee_id": "E1001",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["intent"] == "benefits"
    assert body["route"] == "benefits_specialist"
    assert body["requires_human_review"] is True
    assert body["data"]["status"] == "human_review_required"


def test_unknown_employee_benefits_request():
    response = client.post(
        "/chat",
        json={
            "message": "Am I eligible for maternity benefits?",
            "employee_id": "UNKNOWN",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["requires_human_review"] is True
    assert body["data"]["status"] == "employee_not_found"
