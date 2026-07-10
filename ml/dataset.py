from pathlib import Path

import pandas as pd


DATASET_PATH = Path("data/exports/training_dataset.csv")

FEATURE_COLUMNS = [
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
    "home_rest_days",
    "away_rest_days",
    "rest_days_diff",
    "home_elo",
    "away_elo",
    "elo_diff",
    "elo_expected_home",
    "elo_expected_away",
]

TARGET_COLUMN = "result"


def load_training_dataset(path: Path = DATASET_PATH):
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset introuvable : {path}. "
            "Lance d'abord py -m scripts.export_training_dataset"
        )

    dataframe = pd.read_csv(path)

    required_columns = FEATURE_COLUMNS + [
        TARGET_COLUMN,
        "match_date",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colonnes manquantes dans le dataset : {missing_columns}"
        )

    dataframe["match_date"] = pd.to_datetime(
        dataframe["match_date"],
        utc=True,
        errors="coerce",
    )

    dataframe = dataframe.dropna(
        subset=["match_date", TARGET_COLUMN]
    )

    dataframe = dataframe.sort_values(
        "match_date"
    ).reset_index(drop=True)

    dataframe[FEATURE_COLUMNS] = (
        dataframe[FEATURE_COLUMNS]
        .apply(pd.to_numeric, errors="coerce")
        .fillna(0.0)
    )

    return dataframe