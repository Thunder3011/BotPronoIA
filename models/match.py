from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)

    external_id = Column(String, unique=True, index=True, nullable=True)
    source = Column(String, nullable=True)
    sport = Column(String, default="football")

    competition_id = Column(Integer, ForeignKey("competitions.id"), nullable=True)
    season_id = Column(Integer, ForeignKey("seasons.id"), nullable=True)

    home_team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)
    away_team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)

    venue_id = Column(Integer, ForeignKey("venues.id"), nullable=True)
    referee_id = Column(Integer, ForeignKey("referees.id"), nullable=True)

    home_team_name = Column(String, nullable=False)
    away_team_name = Column(String, nullable=False)

    match_date = Column(DateTime(timezone=True), nullable=False)
    status = Column(String, default="scheduled")

    home_score = Column(Integer, nullable=True)
    away_score = Column(Integer, nullable=True)

    home_xg = Column(Float, nullable=True)
    away_xg = Column(Float, nullable=True)

    home_odds = Column(Float, nullable=True)
    draw_odds = Column(Float, nullable=True)
    away_odds = Column(Float, nullable=True)

    competition = relationship("Competition")
    season = relationship("Season", back_populates="matches")

    home_team = relationship(
        "Team",
        foreign_keys=[home_team_id],
        back_populates="home_matches"
    )

    away_team = relationship(
        "Team",
        foreign_keys=[away_team_id],
        back_populates="away_matches"
    )

    venue = relationship("Venue")
    referee = relationship("Referee")