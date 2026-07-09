from core.database import get_session
from models.match import Match
from core.cache import cache


class TeamStatisticsEngine:

    def get_team_matches(self, team_name: str, limit: int = 10, venue: str | None = None):
        session = get_session()

        try:
            query = (
                session.query(Match)
                .filter(
                    (Match.home_team_name == team_name) |
                    (Match.away_team_name == team_name)
                )
                .filter(Match.home_score.isnot(None))
                .filter(Match.away_score.isnot(None))
                .order_by(Match.match_date.desc())
                .limit(limit)
            )

            matches = query.all()

            if venue == "home":
                matches = [m for m in matches if m.home_team_name == team_name]

            if venue == "away":
                matches = [m for m in matches if m.away_team_name == team_name]

            return matches

        finally:
            session.close()

    def get_team_stats(self, team_name: str, limit: int = 10, venue: str | None = None):
        cache_key = f"team_stats:{team_name}:{limit}:{venue}"
        cached = cache.get(cache_key)

        if cached:
            return cached

        matches = self.get_team_matches(team_name, limit, venue)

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
        over_25 = 0
        form = []

        current_win_streak = 0
        current_unbeaten_streak = 0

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

            if gf + ga > 2.5:
                over_25 += 1

            if gf > ga:
                wins += 1
                form.append("W")
            elif gf == ga:
                draws += 1
                form.append("D")
            else:
                losses += 1
                form.append("L")

        for result in form:
            if result == "W":
                current_win_streak += 1
            else:
                break

        for result in form:
            if result in ("W", "D"):
                current_unbeaten_streak += 1
            else:
                break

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
            "clean_sheet_rate": round(clean_sheets / played, 2),

            "btts": btts,
            "btts_rate": round(btts / played, 2),

            "over_25": over_25,
            "over_25_rate": round(over_25 / played, 2),

            "form": "".join(form),
            "form_score": round(form_score, 2),

            "win_streak": current_win_streak,
            "unbeaten_streak": current_unbeaten_streak,

            "attack_score": round(attack_score, 2),
            "defense_score": round(defense_score, 2),
        }

        cache.set(cache_key, result)
        return result


if __name__ == "__main__":
    engine = TeamStatisticsEngine()

    print("Stats générales France")
    print(engine.get_team_stats("France", limit=10))

    print("\nStats domicile France")
    print(engine.get_team_stats("France", limit=10, venue="home"))

    print("\nStats extérieur France")
    print(engine.get_team_stats("France", limit=10, venue="away"))