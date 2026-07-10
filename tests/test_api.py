from fastapi.testclient import TestClient

from api.app import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "BotPronoIA API",
    }


def test_predict_rejects_identical_teams():
    response = client.post(
        "/predict",
        json={
            "home_team": "Arsenal",
            "away_team": "Arsenal",
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Les deux équipes doivent être différentes."
    )


def test_predict_rejects_empty_team_name():
    response = client.post(
        "/predict",
        json={
            "home_team": "",
            "away_team": "Chelsea",
        },
    )

    assert response.status_code == 422