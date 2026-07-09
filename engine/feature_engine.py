from engine.team_statistics import TeamStatisticsEngine


class FeatureEngine:
    def __init__(self):
        self.team_stats_engine = TeamStatisticsEngine()

    def build_match_features(self, home_team: str, away_team: str):
        home_stats = self.team_stats_engine.get_team_stats(home_team)
        away_stats = self.team_stats_engine.get_team_stats(away_team)

        if home_stats.get("played", 0) == 0 or away_stats.get("played", 0) == 0:
            return {
                "home_team": home_team,
                "away_team": away_team,
                "available": False,
                "message": "Pas assez de données pour générer les features."
            }

        features = {
            "home_team": home_team,
            "away_team": away_team,
            "available": True,

            "home_form_score": home_stats["form_score"],
            "away_form_score": away_stats["form_score"],
            "form_diff": round(home_stats["form_score"] - away_stats["form_score"], 3),

            "home_attack_score": home_stats["attack_score"],
            "away_attack_score": away_stats["attack_score"],
            "attack_diff": round(home_stats["attack_score"] - away_stats["attack_score"], 3),

            "home_defense_score": home_stats["defense_score"],
            "away_defense_score": away_stats["defense_score"],
            "defense_diff": round(home_stats["defense_score"] - away_stats["defense_score"], 3),

            "home_avg_goals_for": home_stats["avg_goals_for"],
            "away_avg_goals_for": away_stats["avg_goals_for"],
            "avg_goals_for_diff": round(home_stats["avg_goals_for"] - away_stats["avg_goals_for"], 3),

            "home_avg_goals_against": home_stats["avg_goals_against"],
            "away_avg_goals_against": away_stats["avg_goals_against"],
            "avg_goals_against_diff": round(
                home_stats["avg_goals_against"] - away_stats["avg_goals_against"],
                3
            ),

            "home_clean_sheets": home_stats["clean_sheets"],
            "away_clean_sheets": away_stats["clean_sheets"],
            "clean_sheets_diff": home_stats["clean_sheets"] - away_stats["clean_sheets"],

            "home_btts": home_stats["btts"],
            "away_btts": away_stats["btts"],
            "btts_diff": home_stats["btts"] - away_stats["btts"],
        }

        return features


if __name__ == "__main__":
    engine = FeatureEngine()
    print(engine.build_match_features("France", "Brésil"))