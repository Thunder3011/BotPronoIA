from copy import deepcopy

import settings.prediction as prediction_settings
from engine.backtesting_engine import BacktestingEngine


class Optimizer:
    def __init__(self):
        self.results = []

    def run(self, limit: int = 5000):
        base_config = deepcopy(prediction_settings.DRAW_CONFIG)

        base_draw_boost_values = [0, 2, 4, 6]
        close_team_threshold_values = [8, 10, 12, 15]
        close_team_draw_boost_values = [6, 8, 10, 12]
        low_scoring_threshold_values = [2.2, 2.4, 2.6]
        low_scoring_draw_boost_values = [4, 6, 8]

        total_tests = (
            len(base_draw_boost_values)
            * len(close_team_threshold_values)
            * len(close_team_draw_boost_values)
            * len(low_scoring_threshold_values)
            * len(low_scoring_draw_boost_values)
        )

        test_number = 0

        for base_draw_boost in base_draw_boost_values:
            for close_team_threshold in close_team_threshold_values:
                for close_team_draw_boost in close_team_draw_boost_values:
                    for low_scoring_threshold in low_scoring_threshold_values:
                        for low_scoring_draw_boost in low_scoring_draw_boost_values:
                            test_number += 1

                            prediction_settings.DRAW_CONFIG.update({
                                "base_draw_boost": base_draw_boost,
                                "close_team_threshold": close_team_threshold,
                                "close_team_draw_boost": close_team_draw_boost,
                                "low_scoring_threshold": low_scoring_threshold,
                                "low_scoring_draw_boost": low_scoring_draw_boost,
                            })

                            result = BacktestingEngine().run(limit=limit)

                            self.results.append({
                                "config": deepcopy(prediction_settings.DRAW_CONFIG),
                                "accuracy": result["accuracy"],
                                "brier_score": result["brier_score"],
                                "log_loss": result["log_loss"],
                                "predicted_counts": result["predicted_counts"],
                                "real_counts": result["real_counts"],
                            })

                            print(
                                f"[{test_number}/{total_tests}] "
                                f"Acc={result['accuracy']} | "
                                f"Brier={result['brier_score']} | "
                                f"LogLoss={result['log_loss']} | "
                                f"Config={prediction_settings.DRAW_CONFIG}"
                            )

        prediction_settings.DRAW_CONFIG.clear()
        prediction_settings.DRAW_CONFIG.update(base_config)

        return self.best_results()

    def best_results(self):
        by_accuracy = sorted(
            self.results,
            key=lambda x: x["accuracy"],
            reverse=True
        )[:5]

        by_log_loss = sorted(
            self.results,
            key=lambda x: x["log_loss"]
        )[:5]

        by_brier = sorted(
            self.results,
            key=lambda x: x["brier_score"]
        )[:5]

        return {
            "best_accuracy": by_accuracy,
            "best_log_loss": by_log_loss,
            "best_brier": by_brier,
        }


if __name__ == "__main__":
    optimizer = Optimizer()
    results = optimizer.run(limit=5000)

    print("\n🏆 Top Accuracy")
    for item in results["best_accuracy"]:
        print(item)

    print("\n🏆 Top Log Loss")
    for item in results["best_log_loss"]:
        print(item)

    print("\n🏆 Top Brier Score")
    for item in results["best_brier"]:
        print(item)