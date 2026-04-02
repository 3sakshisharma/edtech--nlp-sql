from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    res = client.get("/")
    assert res.status_code == 200

def test_query():
    res = client.post("/query", json={
        "question": "list students"
    })
    assert res.status_code == 200
    assert "result" in res.json()