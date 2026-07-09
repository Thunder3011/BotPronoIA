from dataclasses import dataclass
from typing import Optional


@dataclass
class PlayerData:
    source: str

    external_id: Optional[str]

    name: str

    team: Optional[str]

    nationality: Optional[str]

    age: Optional[int]

    position: Optional[str]