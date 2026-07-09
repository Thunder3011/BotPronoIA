from schemas.team_data import TeamData


class TeamValidator:

    @staticmethod
    def validate(team: TeamData):

        if not team.name:
            raise ValueError("Le nom de l'équipe est obligatoire.")

        return True