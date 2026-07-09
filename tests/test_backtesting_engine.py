from engine.backtesting_engine import BacktestingEngine


def test_backtesting_returns_metrics():
    engine = BacktestingEngine()

    result = engine.run(limit=10)

    assert "tested_matches" in result
    assert "accuracy" in result
    assert "brier_score" in result
    assert "log_loss" in result