from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from core.database import Base


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)

    home_win_probability = Column(Float, nullable=True)
    draw_probability = Column(Float, nullable=True)
    away_win_probability = Column(Float, nullable=True)

    predicted_home_score = Column(Float, nullable=True)
    predicted_away_score = Column(Float, nullable=True)

    confidence_score = Column(Float, nullable=True)
    model_version = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=True)

    match = relationship("Match")