from core.database import get_session
from engine.elo_engine import EloEngine
from models.team import Team


class EloService:
    def __init__(self):
        self.elo_engine = EloEngine()

    def get_team_rating(self, team: Team) -> float:
        return team.elo_rating if team.elo_rating is not None else 1500

    def update_after_match(self, match):
        if match.home_score is None or match.away_score is None:
            return None

        session = get_session()

        try:
            home_team = session.query(Team).filter(Team.id == match.home_team_id).first()
            away_team = session.query(Team).filter(Team.id == match.away_team_id).first()

            if not home_team or not away_team:
                return None

            home_rating = self.get_team_rating(home_team)
            away_rating = self.get_team_rating(away_team)

            result = self.elo_engine.calculate_match_elos(
                home_rating=home_rating,
                away_rating=away_rating,
                home_score=match.home_score,
                away_score=match.away_score
            )

            home_team.elo_rating = result["home_new_rating"]
            away_team.elo_rating = result["away_new_rating"]

            session.commit()

            return result

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()