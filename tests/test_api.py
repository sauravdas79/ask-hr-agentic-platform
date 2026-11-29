from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_leave_balance_demo():
    response = client.post("/chat", json={"message": "What is my leave balance?", "employee_id": "E1001"})
    assert response.status_code == 200
    assert response.json()["data"]["annual_leave_balance_days"] == 18
