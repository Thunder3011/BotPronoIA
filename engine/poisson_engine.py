import math


class PoissonEngine:

    def poisson_probability(self, goals: int, expected_goals: float) -> float:
        return (math.exp(-expected_goals) * expected_goals ** goals) / math.factorial(goals)

    def score_probabilities(
        self,
        home_expected_goals: float,
        away_expected_goals: float,
        max_goals: int = 5
    ):
        probabilities = {}

        for home_goals in range(max_goals + 1):
            for away_goals in range(max_goals + 1):
                home_prob = self.poisson_probability(home_goals, home_expected_goals)
                away_prob = self.poisson_probability(away_goals, away_expected_goals)

                probabilities[(home_goals, away_goals)] = home_prob * away_prob

        return probabilities

    def match_probabilities(
        self,
        home_expected_goals: float,
        away_expected_goals: float,
        max_goals: int = 5
    ):
        scores = self.score_probabilities(
            home_expected_goals,
            away_expected_goals,
            max_goals
        )

        home_win = 0
        draw = 0
        away_win = 0

        for (home_goals, away_goals), probability in scores.items():
            if home_goals > away_goals:
                home_win += probability
            elif home_goals == away_goals:
                draw += probability
            else:
                away_win += probability

        most_likely_score = max(scores, key=scores.get)

        return {
            "home_win_probability": round(home_win * 100, 2),
            "draw_probability": round(draw * 100, 2),
            "away_win_probability": round(away_win * 100, 2),
            "most_likely_score": most_likely_score,
            "score_probabilities": {
                f"{home}-{away}": round(prob * 100, 2)
                for (home, away), prob in scores.items()
            }
        }


if __name__ == "__main__":
    engine = PoissonEngine()

    result = engine.match_probabilities(
        home_expected_goals=1.8,
        away_expected_goals=1.1
    )

    print(result)