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


def test_predict_returns_ml_prediction(monkeypatch):
    fake_features = {
        "available": True,
        "home_form_score": 0.75,
        "away_form_score": 0.55,
    }

    fake_prediction = {
        "prediction": "HOME",
        "probabilities": {
            "HOME": 54.2,
            "DRAW": 25.3,
            "AWAY": 20.5,
        },
    }

    def fake_build_match_features(
        home_team: str,
        away_team: str,
    ):
        assert home_team == "Arsenal"
        assert away_team == "Chelsea"

        return fake_features

    def fake_predict_from_features(features: dict):
        assert features == fake_features
        return fake_prediction

    monkeypatch.setattr(
        "api.routes.prediction.feature_engine.build_match_features",
        fake_build_match_features,
    )

    monkeypatch.setattr(
        "api.routes.prediction.predict_from_features",
        fake_predict_from_features,
    )

    response = client.post(
        "/predict",
        json={
            "home_team": "Arsenal",
            "away_team": "Chelsea",
        },
    )

    assert response.status_code == 200

    assert response.json() == {
        "home_team": "Arsenal",
        "away_team": "Chelsea",
        "home_win_probability": 54.2,
        "draw_probability": 25.3,
        "away_win_probability": 20.5,
        "predicted_result": "HOME",
        "model_name": "best_model",
    }


def test_predict_returns_404_without_data(monkeypatch):
    def fake_build_match_features(
        home_team: str,
        away_team: str,
    ):
        return {
            "available": False,
            "message": "Pas assez de données.",
        }

    monkeypatch.setattr(
        "api.routes.prediction.feature_engine.build_match_features",
        fake_build_match_features,
    )

    response = client.post(
        "/predict",
        json={
            "home_team": "Equipe inconnue 1",
            "away_team": "Equipe inconnue 2",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Pas assez de données."