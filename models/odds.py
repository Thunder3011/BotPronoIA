from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from core.database import Base


class Odds(Base):
    __tablename__ = "odds"

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)

    bookmaker = Column(String, nullable=False)
    market = Column(String, nullable=False)

    home_odds = Column(Float, nullable=True)
    draw_odds = Column(Float, nullable=True)
    away_odds = Column(Float, nullable=True)

    over_25 = Column(Float, nullable=True)
    under_25 = Column(Float, nullable=True)
    btts_yes = Column(Float, nullable=True)
    btts_no = Column(Float, nullable=True)

    captured_at = Column(DateTime(timezone=True), nullable=True)

    match = relationship("Match")