from engine.team_statistics import TeamStatisticsEngine


def test_team_statistics_no_data():
    engine = TeamStatisticsEngine()

    result = engine.get_team_stats("EquipeQuiNExistePas123")

    assert result["played"] == 0
    assert "message" in result