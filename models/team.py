from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from core.database import Base


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, unique=True, nullable=False, index=True)
    country = Column(String, nullable=True)
    fifa_code = Column(String, nullable=True)

    sportmonks_id = Column(String, nullable=True, index=True)
    api_football_id = Column(String, nullable=True, index=True)
    football_data_id = Column(String, nullable=True, index=True)

    logo_url = Column(String, nullable=True)

    elo_rating = Column(Float, nullable=True)
    fifa_ranking = Column(Integer, nullable=True)
    market_value = Column(Float, nullable=True)
    coach = Column(String, nullable=True)

    home_matches = relationship(
        "Match",
        foreign_keys="Match.home_team_id",
        back_populates="home_team"
    )

    away_matches = relationship(
        "Match",
        foreign_keys="Match.away_team_id",
        back_populates="away_team"
    )