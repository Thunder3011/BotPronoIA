class EloHistoryEngine:

    def __init__(
        self,
        default_rating: float = 1500.0,
        k_factor: float = 32.0,
        home_advantage: float = 60.0,
    ):
        self.default_rating = default_rating
        self.k_factor = k_factor
        self.home_advantage = home_advantage

    @staticmethod
    def expected_score(
        rating_a: float,
        rating_b: float,
    ) -> float:
        return 1 / (
            1 + 10 ** ((rating_b - rating_a) / 400)
        )

    def build_match_snapshots(self, matches) -> dict:
        ratings = {}
        snapshots = {}

        for match in matches:
            home_name = match.home_team_name
            away_name = match.away_team_name

            home_elo = ratings.get(
                home_name,
                self.default_rating,
            )

            away_elo = ratings.get(
                away_name,
                self.default_rating,
            )

            adjusted_home_elo = (
                home_elo + self.home_advantage
            )

            expected_home = self.expected_score(
                adjusted_home_elo,
                away_elo,
            )

            expected_away = 1 - expected_home

            snapshots[match.id] = {
                "home_elo": round(home_elo, 2),
                "away_elo": round(away_elo, 2),
                "elo_diff": round(
                    home_elo - away_elo,
                    2,
                ),
                "elo_expected_home": round(
                    expected_home,
                    4,
                ),
                "elo_expected_away": round(
                    expected_away,
                    4,
                ),
            }

            if (
                match.home_score is None
                or match.away_score is None
            ):
                continue

            if match.home_score > match.away_score:
                actual_home = 1.0
                actual_away = 0.0

            elif match.home_score < match.away_score:
                actual_home = 0.0
                actual_away = 1.0

            else:
                actual_home = 0.5
                actual_away = 0.5

            ratings[home_name] = (
                home_elo
                + self.k_factor
                * (actual_home - expected_home)
            )

            ratings[away_name] = (
                away_elo
                + self.k_factor
                * (actual_away - expected_away)
            )

        return snapshots