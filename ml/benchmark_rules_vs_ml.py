from pathlib import Path

import joblib

from engine.prediction_engine import PredictionEngine
from ml.dataset import (
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    load_training_dataset,
)
from ml.evaluate import evaluate_classifier
from ml.train_random_forest import chronological_split, reorder_probabilities


MODEL_PATH = Path("ml/models/best_model.joblib")
CLASS_ORDER = ["AWAY", "DRAW", "HOME"]


def rules_probabilities(prediction):
    return [
        prediction["away_win_probability"] / 100,
        prediction["draw_probability"] / 100,
        prediction["home_win_probability"] / 100,
    ]


def rules_label(prediction):
    probabilities = {
        "HOME": prediction["home_win_probability"],
        "DRAW": prediction["draw_probability"],
        "AWAY": prediction["away_win_probability"],
    }

    return max(probabilities, key=probabilities.get)


def main():
    dataframe = load_training_dataset()

    _, test_dataframe = chronological_split(
        dataframe=dataframe,
        test_ratio=0.20,
    )

    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]

    x_test = test_dataframe[FEATURE_COLUMNS]
    y_test = list(test_dataframe[TARGET_COLUMN])

    ml_labels = list(model.predict(x_test))

    ml_probabilities = reorder_probabilities(
        raw_probabilities=model.predict_proba(x_test),
        model_classes=list(model.classes_),
        class_order=CLASS_ORDER,
    )

    ml_metrics = evaluate_classifier(
        y_true=y_test,
        predicted_labels=ml_labels,
        probabilities=ml_probabilities,
        class_order=CLASS_ORDER,
    )

    prediction_engine = PredictionEngine()

    rules_labels = []
    rules_probs = []
    valid_y_test = []

    print("⚙️ Évaluation du moteur à règles...")

    for index, row in test_dataframe.iterrows():
        prediction = prediction_engine.predict(
            home_team=row["home_team"],
            away_team=row["away_team"],
            before_date=row["match_date"].to_pydatetime(),
        )

        if not prediction.get("available"):
            continue

        rules_labels.append(rules_label(prediction))
        rules_probs.append(rules_probabilities(prediction))
        valid_y_test.append(row[TARGET_COLUMN])

    rules_metrics = evaluate_classifier(
        y_true=valid_y_test,
        predicted_labels=rules_labels,
        probabilities=rules_probs,
        class_order=CLASS_ORDER,
    )

    print("\n📊 Comparaison équitable")
    print("------------------------")

    print("\nMoteur à règles")
    print(f"Matchs : {len(valid_y_test)}")
    print(f"Accuracy : {rules_metrics['accuracy'] * 100:.2f} %")
    print(f"Brier Score : {rules_metrics['brier_score']:.4f}")
    print(f"Log Loss : {rules_metrics['log_loss']:.4f}")

    print("\nMeilleur modèle ML")
    print(f"Modèle : {bundle['model_name']}")
    print(f"Matchs : {len(y_test)}")
    print(f"Accuracy : {ml_metrics['accuracy'] * 100:.2f} %")
    print(f"Brier Score : {ml_metrics['brier_score']:.4f}")
    print(f"Log Loss : {ml_metrics['log_loss']:.4f}")


if __name__ == "__main__":
    main()