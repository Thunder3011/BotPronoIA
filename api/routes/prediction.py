from fastapi import APIRouter, HTTPException

from api.schemas.prediction import (
    PredictionRequest,
    PredictionResponse,
)
from engine.feature_engine import FeatureEngine
from ml.predict import predict_from_features


router = APIRouter(
    prefix="/predict",
    tags=["Prediction"],
)

feature_engine = FeatureEngine()


@router.post(
    "",
    response_model=PredictionResponse,
)
def predict_match(
    request: PredictionRequest,
):
    if request.home_team == request.away_team:
        raise HTTPException(
            status_code=400,
            detail="Les deux équipes doivent être différentes.",
        )

    features = feature_engine.build_match_features(
        home_team=request.home_team,
        away_team=request.away_team,
    )

    if not features.get("available"):
        raise HTTPException(
            status_code=404,
            detail=features.get(
                "message",
                "Données insuffisantes.",
            ),
        )

    result = predict_from_features(features)

    probabilities = result["probabilities"]

    return PredictionResponse(
        home_team=request.home_team,
        away_team=request.away_team,

        home_win_probability=probabilities["HOME"],
        draw_probability=probabilities["DRAW"],
        away_win_probability=probabilities["AWAY"],

        predicted_result=result["prediction"],
        model_name="best_model",
    )