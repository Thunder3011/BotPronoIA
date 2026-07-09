from engine.prediction_engine import PredictionEngine


def test_prediction_not_available_without_data():
    engine = PredictionEngine()

    result = engine.predict(
        "EquipeQuiNExistePas123",
        "AutreEquipeQuiNExistePas456"
    )

    assert result["available"] is False
    assert "message" in result