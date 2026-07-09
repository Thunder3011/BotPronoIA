from engine.poisson_engine import PoissonEngine


def test_poisson_probability_positive():
    engine = PoissonEngine()
    result = engine.poisson_probability(goals=1, expected_goals=1.5)
    assert result > 0


def test_match_probabilities_sum_close_to_100():
    engine = PoissonEngine()

    result = engine.match_probabilities(
        home_expected_goals=1.5,
        away_expected_goals=1.2
    )

    total = (
        result["home_win_probability"]
        + result["draw_probability"]
        + result["away_win_probability"]
    )

    assert 95 <= total <= 100