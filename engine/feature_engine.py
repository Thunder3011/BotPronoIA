from engine.team_statistics import TeamStatisticsEngine


class FeatureEngine:
    def __init__(self):
        self.team_stats_engine = TeamStatisticsEngine()

    def build_match_features(self, home_team: str, away_team: str):
        home_stats = self.team_stats_engine.get_team_stats(home_team, limit=10)
        away_stats = self.team_stats_engine.get_team_stats(away_team, limit=10)

        home_home_stats = self.team_stats_engine.get_team_stats(home_team, limit=10, venue="home")
        away_away_stats = self.team_stats_engine.get_team_stats(away_team, limit=10, venue="away")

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

            "home_clean_sheet_rate": home_stats["clean_sheet_rate"],
            "away_clean_sheet_rate": away_stats["clean_sheet_rate"],
            "clean_sheet_rate_diff": round(
                home_stats["clean_sheet_rate"] - away_stats["clean_sheet_rate"],
                3
            ),

            "home_btts_rate": home_stats["btts_rate"],
            "away_btts_rate": away_stats["btts_rate"],
            "btts_rate_diff": round(home_stats["btts_rate"] - away_stats["btts_rate"], 3),

            "home_over_25_rate": home_stats["over_25_rate"],
            "away_over_25_rate": away_stats["over_25_rate"],
            "over_25_rate_diff": round(
                home_stats["over_25_rate"] - away_stats["over_25_rate"],
                3
            ),

            "home_win_streak": home_stats["win_streak"],
            "away_win_streak": away_stats["win_streak"],
            "win_streak_diff": home_stats["win_streak"] - away_stats["win_streak"],

            "home_unbeaten_streak": home_stats["unbeaten_streak"],
            "away_unbeaten_streak": away_stats["unbeaten_streak"],
            "unbeaten_streak_diff": (
                home_stats["unbeaten_streak"] - away_stats["unbeaten_streak"]
            ),

            "home_home_form_score": home_home_stats.get("form_score", 0),
            "away_away_form_score": away_away_stats.get("form_score", 0),
            "venue_form_diff": round(
                home_home_stats.get("form_score", 0) - away_away_stats.get("form_score", 0),
                3
            ),
        }

        return features


if __name__ == "__main__":
    engine = FeatureEngine()
    print(engine.build_match_features("France", "Brésil"))