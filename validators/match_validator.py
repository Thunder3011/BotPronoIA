from schemas.match_data import MatchData


class MatchValidator:

    @staticmethod
    def validate(match: MatchData):

        if not match.external_id:
            raise ValueError("external_id obligatoire pour un match.")

        if not match.home_team:
            raise ValueError("home_team obligatoire.")

        if not match.away_team:
            raise ValueError("away_team obligatoire.")

        if match.home_team == match.away_team:
            raise ValueError("Une équipe ne peut pas jouer contre elle-même.")

        if not match.match_date:
            raise ValueError("match_date obligatoire.")

        if match.home_score is not None and match.home_score < 0:
            raise ValueError("home_score ne peut pas être négatif.")

        if match.away_score is not None and match.away_score < 0:
            raise ValueError("away_score ne peut pas être négatif.")

        return True