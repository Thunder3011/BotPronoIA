from dataclasses import dataclass
from typing import Optional


@dataclass
class CompetitionData:
    source: str

    external_id: Optional[str]

    name: str

    sport: str

    country: Optional[str]

    season: Optional[str]