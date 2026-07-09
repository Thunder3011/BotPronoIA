from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from core.database import Base


class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    position = Column(String, nullable=True)
    nationality = Column(String, nullable=True)

    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)

    age = Column(Integer, nullable=True)
    market_value = Column(Float, nullable=True)

    sportmonks_id = Column(String, nullable=True, index=True)
    api_football_id = Column(String, nullable=True, index=True)

    team = relationship("Team")