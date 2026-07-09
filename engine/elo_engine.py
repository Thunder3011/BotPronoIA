class EloEngine:
    def __init__(self, k_factor: int = 32, default_rating: int = 1500):
        self.k_factor = k_factor
        self.default_rating = default_rating

    def expected_score(self, rating_a: float, rating_b: float) -> float:
        return 1 / (1 + 10 ** ((rating_b - rating_a) / 400))

    def update_rating(self, rating: float, expected: float, actual: float) -> float:
        return rating + self.k_factor * (actual - expected)

    def calculate_match_elos(
        self,
        home_rating: float,
        away_rating: float,
        home_score: int,
        away_score: int
    ):
        expected_home = self.expected_score(home_rating, away_rating)
        expected_away = self.expected_score(away_rating, home_rating)

        if home_score > away_score:
            actual_home = 1
            actual_away = 0
        elif home_score < away_score:
            actual_home = 0
            actual_away = 1
        else:
            actual_home = 0.5
            actual_away = 0.5

        new_home_rating = self.update_rating(home_rating, expected_home, actual_home)
        new_away_rating = self.update_rating(away_rating, expected_away, actual_away)

        return {
            "home_new_rating": round(new_home_rating, 2),
            "away_new_rating": round(new_away_rating, 2),
            "home_expected": round(expected_home, 4),
            "away_expected": round(expected_away, 4),
        }


if __name__ == "__main__":
    elo = EloEngine()

    result = elo.calculate_match_elos(
        home_rating=1600,
        away_rating=1500,
        home_score=2,
        away_score=1
    )

    print(result)