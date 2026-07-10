import math

from core.database import get_session
from engine.prediction_engine import PredictionEngine
from models.match import Match


class BacktestingEngine:

    def __init__(self):
        self.prediction_engine = PredictionEngine()

    def run(self, limit: int = 1000):
        session = get_session()

        try:
            matches = (
                session.query(Match)
                .filter(Match.home_score.isnot(None))
                .filter(Match.away_score.isnot(None))
                .order_by(Match.match_date.asc())
                .limit(limit)
                .all()
            )

            total = 0
            correct = 0

            brier_total = 0
            log_loss_total = 0

            predicted_counts = {
                "HOME": 0,
                "DRAW": 0,
                "AWAY": 0,
            }

            real_counts = {
                "HOME": 0,
                "DRAW": 0,
                "AWAY": 0,
            }

            confusion_matrix = {
                "HOME": {
                    "HOME": 0,
                    "DRAW": 0,
                    "AWAY": 0,
                },
                "DRAW": {
                    "HOME": 0,
                    "DRAW": 0,
                    "AWAY": 0,
                },
                "AWAY": {
                    "HOME": 0,
                    "DRAW": 0,
                    "AWAY": 0,
                },
            }

            for match in matches:
                prediction = self.prediction_engine.predict(
                    home_team=match.home_team_name,
                    away_team=match.away_team_name,
                    before_date=match.match_date,
                )

                if not prediction.get("available"):
                    continue

                predicted_result = self.get_predicted_result(
                    prediction
                )

                real_result = self.get_real_result(match)

                probabilities = self.get_probabilities(
                    prediction
                )

                actual = self.get_actual_vector(
                    real_result
                )

                total += 1

                predicted_counts[predicted_result] += 1
                real_counts[real_result] += 1

                confusion_matrix[predicted_result][real_result] += 1

                if predicted_result == real_result:
                    correct += 1

                brier_total += self.brier_score(
                    probabilities,
                    actual,
                )

                log_loss_total += self.log_loss(
                    probabilities,
                    actual,
                )

            return {
                "tested_matches": total,
                "correct_predictions": correct,

                "accuracy": (
                    0
                    if total == 0
                    else round((correct / total) * 100, 2)
                ),

                "brier_score": (
                    0
                    if total == 0
                    else round(brier_total / total, 4)
                ),

                "log_loss": (
                    0
                    if total == 0
                    else round(log_loss_total / total, 4)
                ),

                "predicted_counts": predicted_counts,
                "real_counts": real_counts,
                "confusion_matrix": confusion_matrix,
            }

        finally:
            session.close()

    def get_predicted_result(self, prediction):
        home = prediction["home_win_probability"]
        draw = prediction["draw_probability"]
        away = prediction["away_win_probability"]

        if home >= draw and home >= away:
            return "HOME"

        if away >= home and away >= draw:
            return "AWAY"

        return "DRAW"

    def get_real_result(self, match):
        if match.home_score > match.away_score:
            return "HOME"

        if match.home_score < match.away_score:
            return "AWAY"

        return "DRAW"

    def get_probabilities(self, prediction):
        return {
            "HOME": prediction["home_win_probability"] / 100,
            "DRAW": prediction["draw_probability"] / 100,
            "AWAY": prediction["away_win_probability"] / 100,
        }

    def get_actual_vector(self, real_result):
        return {
            "HOME": 1 if real_result == "HOME" else 0,
            "DRAW": 1 if real_result == "DRAW" else 0,
            "AWAY": 1 if real_result == "AWAY" else 0,
        }

    def brier_score(self, probabilities, actual):
        return sum(
            (
                probabilities[result]
                - actual[result]
            ) ** 2
            for result in probabilities
        )

    def log_loss(self, probabilities, actual):
        epsilon = 1e-15
        loss = 0

        for result in probabilities:
            probability = min(
                max(probabilities[result], epsilon),
                1 - epsilon,
            )

            loss += (
                actual[result]
                * math.log(probability)
            )

        return -loss


if __name__ == "__main__":
    engine = BacktestingEngine()
    print(engine.run(limit=5000))