from engine.backtesting_engine import BacktestingEngine


def main():
    engine = BacktestingEngine()
    result = engine.run(limit=1000)

    print("📊 Résultat du backtest")
    print("----------------------")
    print(f"Matchs testés : {result['tested_matches']}")
    print(f"Bons pronostics : {result['correct_predictions']}")
    print(f"Accuracy : {result['accuracy']} %")
    print(f"Brier Score : {result['brier_score']}")
    print(f"Log Loss : {result['log_loss']}")


if __name__ == "__main__":
    main()