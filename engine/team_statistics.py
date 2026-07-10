from core.cache import cache
from core.database import get_session
from models.match import Match


class TeamStatisticsEngine:

    def get_team_matches(
        self,
        team_name: str,
        limit: int = 10,
        venue: str | None = None,
        before_date=None,
    ):
        session = get_session()

        try:
            query = (
                session.query(Match)
                .filter(
                    (Match.home_team_name == team_name)
                    | (Match.away_team_name == team_name)
                )
                .filter(Match.home_score.isnot(None))
                .filter(Match.away_score.isnot(None))
            )

            if before_date is not None:
                query = query.filter(Match.match_date < before_date)

            if venue == "home":
                query = query.filter(
                    Match.home_team_name == team_name
                )

            elif venue == "away":
                query = query.filter(
                    Match.away_team_name == team_name
                )

            return (
                query
                .order_by(Match.match_date.desc())
                .limit(limit)
                .all()
            )

        finally:
            session.close()

    def get_rest_days(
        self,
        team_name: str,
        before_date,
        maximum_days: int = 30,
    ) -> int:
        if before_date is None:
            return 7

        matches = self.get_team_matches(
            team_name=team_name,
            limit=1,
            before_date=before_date,
        )

        if not matches:
            return 7

        last_match_date = matches[0].match_date
        rest_days = (before_date - last_match_date).days

        return max(
            0,
            min(rest_days, maximum_days),
        )

    def get_team_stats(
        self,
        team_name: str,
        limit: int = 10,
        venue: str | None = None,
        before_date=None,
    ):
        date_key = (
            before_date.isoformat()
            if before_date
            else "latest"
        )

        cache_key = (
            f"team_stats:{team_name}:{limit}:"
            f"{venue}:{date_key}"
        )

        cached = cache.get(cache_key)

        if cached is not None:
            return cached

        matches = self.get_team_matches(
            team_name=team_name,
            limit=limit,
            venue=venue,
            before_date=before_date,
        )

        if not matches:
            result = {
                "team": team_name,
                "played": 0,
                "message": "Pas assez de données.",
            }

            cache.set(cache_key, result)
            return result

        wins = 0
        draws = 0
        losses = 0

        goals_for = 0
        goals_against = 0

        clean_sheets = 0
        btts = 0
        over_25 = 0

        form = []

        for match in matches:
            if match.home_team_name == team_name:
                goals_scored = match.home_score
                goals_conceded = match.away_score
            else:
                goals_scored = match.away_score
                goals_conceded = match.home_score

            goals_for += goals_scored
            goals_against += goals_conceded

            if goals_conceded == 0:
                clean_sheets += 1

            if goals_scored > 0 and goals_conceded > 0:
                btts += 1

            if goals_scored + goals_conceded > 2.5:
                over_25 += 1

            if goals_scored > goals_conceded:
                wins += 1
                form.append("W")

            elif goals_scored == goals_conceded:
                draws += 1
                form.append("D")

            else:
                losses += 1
                form.append("L")

        win_streak = 0

        for result in form:
            if result == "W":
                win_streak += 1
            else:
                break

        unbeaten_streak = 0

        for result in form:
            if result in ("W", "D"):
                unbeaten_streak += 1
            else:
                break

        played = len(matches)
        points = wins * 3 + draws
        max_points = played * 3

        avg_goals_for = goals_for / played
        avg_goals_against = goals_against / played

        form_score = points / max_points

        attack_score = min(
            (avg_goals_for / 3) * 100,
            100,
        )

        defense_score = max(
            100 - ((avg_goals_against / 3) * 100),
            0,
        )

        result = {
            "team": team_name,
            "played": played,
            "wins": wins,
            "draws": draws,
            "losses": losses,

            "goals_for": goals_for,
            "goals_against": goals_against,

            "avg_goals_for": round(
                avg_goals_for,
                2,
            ),

            "avg_goals_against": round(
                avg_goals_against,
                2,
            ),

            "clean_sheets": clean_sheets,
            "clean_sheet_rate": round(
                clean_sheets / played,
                2,
            ),

            "btts": btts,
            "btts_rate": round(
                btts / played,
                2,
            ),

            "over_25": over_25,
            "over_25_rate": round(
                over_25 / played,
                2,
            ),

            "form": "".join(form),
            "form_score": round(
                form_score,
                2,
            ),

            "win_streak": win_streak,
            "unbeaten_streak": unbeaten_streak,

            "attack_score": round(
                attack_score,
                2,
            ),

            "defense_score": round(
                defense_score,
                2,
            ),
        }

        cache.set(cache_key, result)
        return result


if __name__ == "__main__":
    engine = TeamStatisticsEngine()

    print(
        engine.get_team_stats(
            team_name="France",
            limit=10,
        )
    )