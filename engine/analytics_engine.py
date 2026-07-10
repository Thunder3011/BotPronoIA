from collections import defaultdict

from core.database import get_session
from models.match import Match


class AnalyticsEngine:

    def __init__(self):
        self.session = get_session()

    def matches_per_competition(self):
        competitions = defaultdict(int)

        matches = (
            self.session.query(Match)
            .all()
        )

        for match in matches:
            if match.competition:
                competition_name = match.competition.name
            else:
                competition_name = "Inconnue"

            competitions[competition_name] += 1

        return dict(
            sorted(
                competitions.items(),
                key=lambda item: item[1],
                reverse=True,
            )
        )

    def matches_per_season(self):
        seasons = defaultdict(int)

        matches = (
            self.session.query(Match)
            .all()
        )

        for match in matches:
            if match.season:
                season_name = match.season.name
            else:
                season_name = "Inconnue"

            seasons[season_name] += 1

        return dict(
            sorted(
                seasons.items(),
                key=lambda item: item[1],
                reverse=True,
            )
        )

    def database_summary(self):
        matches_count = self.session.query(Match).count()

        competitions = self.matches_per_competition()
        seasons = self.matches_per_season()

        known_competitions = [
            name for name in competitions
            if name != "Inconnue"
        ]

        known_seasons = [
            name for name in seasons
            if name != "Inconnue"
        ]

        return {
            "matches": matches_count,
            "competitions": len(known_competitions),
            "seasons": len(known_seasons),
        }

    def close(self):
        self.session.close()