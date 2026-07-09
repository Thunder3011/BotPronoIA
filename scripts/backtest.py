from engine.backtesting_engine import BacktestingEngine


def main():
    engine = BacktestingEngine()
    result = engine.run(limit=5000)

    print("📊 Résultat du backtest")
    print("----------------------")
    print(f"Matchs testés : {result['tested_matches']}")
    print(f"Bons pronostics : {result['correct_predictions']}")
    print(f"Accuracy : {result['accuracy']} %")
    print(f"Brier Score : {result['brier_score']}")
    print(f"Log Loss : {result['log_loss']}")

    print("\n📌 Prédictions")
    print("----------------------")
    print(result["predicted_counts"])

    print("\n📌 Résultats réels")
    print("----------------------")
    print(result["real_counts"])

    print("\n📌 Matrice de confusion")
    print("----------------------")
    print("              Réel HOME | Réel DRAW | Réel AWAY")

    for predicted, row in result["confusion_matrix"].items():
        print(
            f"Prédit {predicted:<4} "
            f"{row['HOME']:>10} | {row['DRAW']:>9} | {row['AWAY']:>9}"
        )


if __name__ == "__main__":
    main()