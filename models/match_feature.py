from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from core.database import Base


class MatchFeature(Base):
    __tablename__ = "match_features"
    __table_args__ = (
        UniqueConstraint(
            "match_id",
            name="uq_match_features_match_id",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(
        Integer,
        ForeignKey("matches.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    home_form_score = Column(Float, nullable=True)
    away_form_score = Column(Float, nullable=True)
    form_diff = Column(Float, nullable=True)

    home_attack_score = Column(Float, nullable=True)
    away_attack_score = Column(Float, nullable=True)
    attack_diff = Column(Float, nullable=True)

    home_defense_score = Column(Float, nullable=True)
    away_defense_score = Column(Float, nullable=True)
    defense_diff = Column(Float, nullable=True)

    home_avg_goals_for = Column(Float, nullable=True)
    away_avg_goals_for = Column(Float, nullable=True)

    home_avg_goals_against = Column(Float, nullable=True)
    away_avg_goals_against = Column(Float, nullable=True)

    home_clean_sheet_rate = Column(Float, nullable=True)
    away_clean_sheet_rate = Column(Float, nullable=True)

    home_btts_rate = Column(Float, nullable=True)
    away_btts_rate = Column(Float, nullable=True)

    home_over_25_rate = Column(Float, nullable=True)
    away_over_25_rate = Column(Float, nullable=True)

    venue_form_diff = Column(Float, nullable=True)

    # Permettra d’ajouter de nouvelles features sans migration immédiate.
    features_json = Column(JSONB, nullable=False, default=dict)

    calculated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    match = relationship("Match")