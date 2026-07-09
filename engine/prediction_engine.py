from engine.feature_engine import FeatureEngine
from engine.poisson_engine import PoissonEngine


class PredictionEngine:
    def __init__(self):
        self.feature_engine = FeatureEngine()
        self.poisson_engine = PoissonEngine()

    def predict(self, home_team: str, away_team: str):
        features = self.feature_engine.build_match_features(home_team, away_team)

        if not features.get("available"):
            return {
                "home_team": home_team,
                "away_team": away_team,
                "available": False,
                "message": features.get("message", "Pas assez de données.")
            }

        home_expected_goals = max(features["home_avg_goals_for"], 0.2)
        away_expected_goals = max(features["away_avg_goals_for"], 0.2)

        poisson = self.poisson_engine.match_probabilities(
            home_expected_goals=home_expected_goals,
            away_expected_goals=away_expected_goals
        )

        home_score = 50
        away_score = 50

        home_score += features["form_diff"] * 20
        home_score += features["attack_diff"] * 0.25
        home_score += features["defense_diff"] * 0.25
        home_score += features["avg_goals_for_diff"] * 5
        home_score -= features["avg_goals_against_diff"] * 5

        away_score = 100 - home_score

        home_score = max(min(home_score, 80), 20)
        away_score = max(min(away_score, 80), 20)

        draw_probability = poisson["draw_probability"]

        remaining = 100 - draw_probability
        total_team_score = home_score + away_score

        home_win = remaining * (home_score / total_team_score)
        away_win = remaining * (away_score / total_team_score)

        confidence = abs(home_win - away_win) + max(
            features["home_form_score"],
            features["away_form_score"]
        ) * 20

        explanations = self.generate_explanations(features, home_team, away_team)

        return {
            "home_team": home_team,
            "away_team": away_team,
            "available": True,
            "home_win_probability": round(home_win, 2),
            "draw_probability": round(draw_probability, 2),
            "away_win_probability": round(away_win, 2),
            "predicted_score": f"{poisson['most_likely_score'][0]}-{poisson['most_likely_score'][1]}",
            "confidence": round(min(confidence, 100), 2),
            "features": features,
            "explanations": explanations
        }

    def generate_explanations(self, features, home_team, away_team):
        explanations = []

        if features["form_diff"] > 0:
            explanations.append(f"{home_team} a une meilleure forme récente.")
        elif features["form_diff"] < 0:
            explanations.append(f"{away_team} a une meilleure forme récente.")

        if features["attack_diff"] > 0:
            explanations.append(f"{home_team} a une meilleure dynamique offensive.")
        elif features["attack_diff"] < 0:
            explanations.append(f"{away_team} a une meilleure dynamique offensive.")

        if features["defense_diff"] > 0:
            explanations.append(f"{home_team} semble plus solide défensivement.")
        elif features["defense_diff"] < 0:
            explanations.append(f"{away_team} semble plus solide défensivement.")

        if not explanations:
            explanations.append("Les deux équipes sont statistiquement proches.")

        return explanations


if __name__ == "__main__":
    engine = PredictionEngine()
    print(engine.predict("France", "Brésil"))