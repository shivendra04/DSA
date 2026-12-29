from fastapi.testclient import TestClient

from SystemDesign.RateLimiter.app.main import app


def test_demo_requires_api_key_and_allows_valid_key():
    with TestClient(app) as client:
        unauthorized = client.get("/api/demo")
        assert unauthorized.status_code == 401

        allowed = client.get(
            "/api/demo",
            headers={"X-API-Key": "local-key-user-1"},
        )
        assert allowed.status_code == 200
        assert allowed.json()["user_id"] == "user-1"