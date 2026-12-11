from fastapi.testclient import TestClient

from app.main import app


def test_health():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_rejects_local_source_url():
    response = TestClient(app).post("/api/videos", data={"source_url": "http://127.0.0.1/video"})
    assert response.status_code == 400
