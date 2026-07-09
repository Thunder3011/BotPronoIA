from dataclasses import dataclass
from typing import Optional


@dataclass
class TeamData:
    source: str

    external_id: Optional[str]

    name: str
    country: Optional[str]

    fifa_code: Optional[str]

    logo_url: Optional[str]