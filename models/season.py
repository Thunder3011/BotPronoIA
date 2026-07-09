from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base


class Season(Base):
    __tablename__ = "seasons"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    competition_id = Column(Integer, ForeignKey("competitions.id"))

    competition = relationship("Competition", back_populates="seasons")
    matches = relationship("Match", back_populates="season")