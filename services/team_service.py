from models.team import Team


def get_or_create_team(session, name: str, country: str | None = None):
    team = session.query(Team).filter(Team.name == name).first()

    if team:
        return team

    team = Team(
        name=name,
        country=country
    )

    session.add(team)
    session.commit()
    session.refresh(team)

    return team