from engine.prediction_engine import PredictionEngine
from core.database import get_session
from models.match import Match


class BacktestingEngine:
    def __init__(self):
        self.prediction_engine = PredictionEngine()

    def run(self, limit: int = 100):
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

            for match in matches:
                prediction = self.prediction_engine.predict(
                    match.home_team_name,
                    match.away_team_name
                )

                if not prediction.get("available"):
                    continue

                predicted_result = self.get_predicted_result(prediction)
                real_result = self.get_real_result(match)

                total += 1

                if predicted_result == real_result:
                    correct += 1

            accuracy = 0 if total == 0 else round((correct / total) * 100, 2)

            return {
                "tested_matches": total,
                "correct_predictions": correct,
                "accuracy": accuracy
            }

        finally:
            session.close()

    def get_predicted_result(self, prediction):
        home = prediction["home_win_probability"]
        draw = prediction["draw_probability"]
        away = prediction["away_win_probability"]

        if home >= draw and home >= away:
            return "HOME"
        elif away >= home and away >= draw:
            return "AWAY"
        return "DRAW"

    def get_real_result(self, match):
        if match.home_score > match.away_score:
            return "HOME"
        elif match.home_score < match.away_score:
            return "AWAY"
        return "DRAW"


if __name__ == "__main__":
    engine = BacktestingEngine()
    print(engine.run(limit=100))