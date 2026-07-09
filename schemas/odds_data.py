from dataclasses import dataclass
from typing import Optional


@dataclass
class OddsData:
    source: str

    bookmaker: str

    market: str

    home_odds: Optional[float]

    draw_odds: Optional[float]

    away_odds: Optional[float]