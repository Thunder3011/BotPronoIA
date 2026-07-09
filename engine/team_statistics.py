from core.database import get_session
from models.match import Match
from core.cache import cache


class TeamStatisticsEngine:

    def get_team_matches(self, team_name: str, limit: int = 10):
        session = get_session()

        try:
            return (
                session.query(Match)
                .filter(
                    (Match.home_team_name == team_name) |
                    (Match.away_team_name == team_name)
                )
                .filter(Match.home_score.isnot(None))
                .filter(Match.away_score.isnot(None))
                .order_by(Match.match_date.desc())
                .limit(limit)
                .all()
            )
        finally:
            session.close()

    def get_team_stats(self, team_name: str, limit: int = 10):
        cache_key = f"team_stats:{team_name}:{limit}"
        cached = cache.get(cache_key)

        if cached:
            return cached

        matches = self.get_team_matches(team_name, limit)

        if not matches:
            return {
                "team": team_name,
                "played": 0,
                "message": "Pas assez de données."
            }

        wins = draws = losses = 0
        goals_for = goals_against = 0
        clean_sheets = 0
        btts = 0
        form = []

        for match in matches:
            if match.home_team_name == team_name:
                gf = match.home_score
                ga = match.away_score
            else:
                gf = match.away_score
                ga = match.home_score

            goals_for += gf
            goals_against += ga

            if ga == 0:
                clean_sheets += 1

            if gf > 0 and ga > 0:
                btts += 1

            if gf > ga:
                wins += 1
                form.append("W")
            elif gf == ga:
                draws += 1
                form.append("D")
            else:
                losses += 1
                form.append("L")

        played = len(matches)
        points = wins * 3 + draws
        max_points = played * 3

        avg_goals_for = goals_for / played
        avg_goals_against = goals_against / played

        form_score = points / max_points
        attack_score = min(avg_goals_for / 3 * 100, 100)
        defense_score = max(100 - (avg_goals_against / 3 * 100), 0)

        result = {
            "team": team_name,
            "played": played,
            "wins": wins,
            "draws": draws,
            "losses": losses,
            "goals_for": goals_for,
            "goals_against": goals_against,
            "avg_goals_for": round(avg_goals_for, 2),
            "avg_goals_against": round(avg_goals_against, 2),
            "clean_sheets": clean_sheets,
            "btts": btts,
            "form": "".join(form),
            "form_score": round(form_score, 2),
            "attack_score": round(attack_score, 2),
            "defense_score": round(defense_score, 2),
        }

        cache.set(cache_key, result)
        return result


if __name__ == "__main__":
    engine = TeamStatisticsEngine()
    print(engine.get_team_stats("France"))