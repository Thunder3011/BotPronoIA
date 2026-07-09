from schemas.team_data import TeamData


def normalize_openfootball_team(name: str) -> TeamData:
    return TeamData(
        source="openfootball",
        external_id=None,
        name=name,
        country=None,
        fifa_code=None,
        logo_url=None,
    )