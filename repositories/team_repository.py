from models.team import Team
from repositories.base_repository import BaseRepository
from schemas.team_data import TeamData


class TeamRepository(BaseRepository):

    def get_by_name(self, name: str):
        return (
            self.session.query(Team)
            .filter(Team.name == name)
            .first()
        )

    def save(self, data: TeamData):
        team = self.get_by_name(data.name)

        if team:
            team.country = data.country or team.country
            team.logo_url = data.logo_url or team.logo_url
            team.fifa_code = data.fifa_code or team.fifa_code
            return team

        team = Team(
            name=data.name,
            country=data.country,
            fifa_code=data.fifa_code,
            logo_url=data.logo_url
        )

        self.add(team)

        # Important : rend l'équipe visible dans la session immédiatement
        # pour éviter les doublons avant le commit.
        self.session.flush()

        return team