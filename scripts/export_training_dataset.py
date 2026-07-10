import csv
from pathlib import Path

from core.database import get_session
from models.match import Match
from models.match_feature import MatchFeature


OUTPUT_PATH = Path("data/exports/training_dataset.csv")


def get_result_label(home_score: int, away_score: int) -> str:
    if home_score > away_score:
        return "HOME"

    if home_score < away_score:
        return "AWAY"

    return "DRAW"


def main():
    session = get_session()

    try:
        rows = (
            session.query(Match, MatchFeature)
            .join(
                MatchFeature,
                MatchFeature.match_id == Match.id,
            )
            .filter(Match.home_score.isnot(None))
            .filter(Match.away_score.isnot(None))
            .order_by(Match.match_date.asc())
            .all()
        )

        OUTPUT_PATH.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        fieldnames = [
            "match_id",
            "match_date",
            "competition",
            "season",
            "home_team",
            "away_team",

            "home_form_score",
            "away_form_score",
            "form_diff",

            "home_attack_score",
            "away_attack_score",
            "attack_diff",

            "home_defense_score",
            "away_defense_score",
            "defense_diff",

            "home_avg_goals_for",
            "away_avg_goals_for",

            "home_avg_goals_against",
            "away_avg_goals_against",

            "home_clean_sheet_rate",
            "away_clean_sheet_rate",

            "home_btts_rate",
            "away_btts_rate",

            "home_over_25_rate",
            "away_over_25_rate",

            "venue_form_diff",

            "home_score",
            "away_score",
            "result",

            "home_rest_days",
            "away_rest_days",
            "rest_days_diff",

            "home_form_3",
            "away_form_3",
            "form_3_diff",

            "home_form_5",
            "away_form_5",
            "form_5_diff",

            "home_form_10",
            "away_form_10",
            "form_10_diff",

            "home_elo",
            "away_elo",
            "elo_diff",
            "elo_expected_home",
            "elo_expected_away",
        ]

        with OUTPUT_PATH.open(
            mode="w",
            newline="",
            encoding="utf-8",
        ) as csv_file:
            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames,
            )

            writer.writeheader()

            exported = 0

            for match, feature in rows:
                writer.writerow(
                    {
                        "match_id": match.id,
                        "match_date": match.match_date.isoformat(),

                        "competition": (
                            match.competition.name
                            if match.competition
                            else "Unknown"
                        ),

                        "season": (
                            match.season.name
                            if match.season
                            else "Unknown"
                        ),

                        "home_team": match.home_team_name,
                        "away_team": match.away_team_name,

                        "home_form_score": feature.home_form_score,
                        "away_form_score": feature.away_form_score,
                        "form_diff": feature.form_diff,

                        "home_attack_score": feature.home_attack_score,
                        "away_attack_score": feature.away_attack_score,
                        "attack_diff": feature.attack_diff,

                        "home_defense_score": feature.home_defense_score,
                        "away_defense_score": feature.away_defense_score,
                        "defense_diff": feature.defense_diff,

                        "home_avg_goals_for": feature.home_avg_goals_for,
                        "away_avg_goals_for": feature.away_avg_goals_for,

                        "home_avg_goals_against": (
                            feature.home_avg_goals_against
                        ),

                        "away_avg_goals_against": (
                            feature.away_avg_goals_against
                        ),

                        "home_clean_sheet_rate": (
                            feature.home_clean_sheet_rate
                        ),

                        "away_clean_sheet_rate": (
                            feature.away_clean_sheet_rate
                        ),

                        "home_btts_rate": feature.home_btts_rate,
                        "away_btts_rate": feature.away_btts_rate,

                        "home_over_25_rate": feature.home_over_25_rate,
                        "away_over_25_rate": feature.away_over_25_rate,

                        "venue_form_diff": feature.venue_form_diff,

                        "home_score": match.home_score,
                        "away_score": match.away_score,

                        "result": get_result_label(
                            home_score=match.home_score,
                            away_score=match.away_score,
                        ),

                        "home_rest_days": feature.features_json.get(
                         "home_rest_days",
                          7,
                        ),

                        "away_rest_days": feature.features_json.get(
                          "away_rest_days",
                        7,
                        ),

                        "rest_days_diff": feature.features_json.get(
                        "rest_days_diff",
                         0,
                        ),

                        "home_form_3": feature.features_json.get("home_form_3", 0),
                        "away_form_3": feature.features_json.get("away_form_3", 0),
                        "form_3_diff": feature.features_json.get("form_3_diff", 0),

                        "home_form_5": feature.features_json.get("home_form_5", 0),
                        "away_form_5": feature.features_json.get("away_form_5", 0),
                        "form_5_diff": feature.features_json.get("form_5_diff", 0),

                        "home_form_10": feature.features_json.get("home_form_10", 0),
                        "away_form_10": feature.features_json.get("away_form_10", 0),
                        "form_10_diff": feature.features_json.get("form_10_diff", 0),

                        "home_elo": feature.features_json.get(
                        "home_elo",
                        1500,
                        ),

                        "away_elo": feature.features_json.get(
                        "away_elo",
                        1500,
                        ),

                        "elo_diff": feature.features_json.get(
                        "elo_diff",
                        0,
                        ),

                        "elo_expected_home": feature.features_json.get(
                        "elo_expected_home",
                        0.5,
                        ),

                        "elo_expected_away": feature.features_json.get(
                        "elo_expected_away",
                        0.5,
                        ),
                    }
                )

                exported += 1

        print("📦 Export du dataset terminé")
        print("---------------------------")
        print(f"Lignes exportées : {exported}")
        print(f"Fichier : {OUTPUT_PATH}")

    finally:
        session.close()


if __name__ == "__main__":
    main()