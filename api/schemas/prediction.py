from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    home_team: str = Field(min_length=1)
    away_team: str = Field(min_length=1)


class PredictionResponse(BaseModel):
    home_team: str
    away_team: str

    home_win_probability: float
    draw_probability: float
    away_win_probability: float

    predicted_result: str
    model_name: str