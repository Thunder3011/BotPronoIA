from sqlalchemy.orm import Session

from models.team import Team
from schemas.team_data import TeamData


class TeamRepository:

    def __init__(self, session: Session):
        self.session = session

    def get_by_name(self, name: str):

        return (
            self.session.query(Team)
            .filter(Team.name == name)
            .first()
        )

    def save(self, team_data: TeamData):

        team = self.get_by_name(team_data.name)

        if team:

            if team_data.country:
                team.country = team_data.country

            if team_data.logo_url:
                team.logo_url = team_data.logo_url

            return team

        team = Team(
            name=team_data.name,
            country=team_data.country,
            logo_url=team_data.logo_url
        )

        self.session.add(team)

        return team