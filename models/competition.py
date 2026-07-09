from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base


class Competition(Base):
    __tablename__ = "competitions"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    sport = Column(String, default="football")
    country = Column(String, nullable=True)

    sportmonks_id = Column(String, nullable=True, index=True)
    api_football_id = Column(String, nullable=True, index=True)
    football_data_id = Column(String, nullable=True, index=True)

    seasons = relationship("Season", back_populates="competition")