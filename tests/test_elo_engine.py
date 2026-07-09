from engine.elo_engine import EloEngine


def test_expected_score_equal_ratings():
    elo = EloEngine()
    result = elo.expected_score(1500, 1500)
    assert round(result, 2) == 0.50


def test_home_win_increases_home_rating():
    elo = EloEngine()

    result = elo.calculate_match_elos(
        home_rating=1500,
        away_rating=1500,
        home_score=2,
        away_score=1
    )

    assert result["home_new_rating"] > 1500
    assert result["away_new_rating"] < 1500