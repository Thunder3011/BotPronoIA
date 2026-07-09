from dataclasses import dataclass
from typing import Optional


@dataclass
class MatchData:
    source: str
    external_id: str
    sport: str
    competition: Optional[str]
    season: Optional[str]

    home_team: str
    away_team: str
    match_date: str

    home_score: Optional[int] = None
    away_score: Optional[int] = None
    status: str = "scheduled"

    stadium: Optional[str] = None
    referee: Optional[str] = None