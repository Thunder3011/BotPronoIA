from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    brier_score_loss,
    classification_report,
    confusion_matrix,
    log_loss,
)

from ml.dataset import (
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    load_training_dataset,
)


MODEL_PATH = Path("ml/models/random_forest.joblib")
REPORT_PATH = Path("data/exports/random_forest_report.txt")

CLASS_ORDER = ["HOME", "DRAW", "AWAY"]


def chronological_split(
    dataframe: pd.DataFrame,
    test_ratio: float = 0.20,
):
    split_index = int(len(dataframe) * (1 - test_ratio))

    if split_index <= 0 or split_index >= len(dataframe):
        raise ValueError(
            "Le dataset est trop petit pour effectuer la séparation."
        )

    train_dataframe = dataframe.iloc[:split_index].copy()
    test_dataframe = dataframe.iloc[split_index:].copy()

    return train_dataframe, test_dataframe

def reorder_probabilities(
    raw_probabilities,
    model_classes,
    class_order,
):
    ordered = []

    for row in raw_probabilities:
        probability_map = {
            class_name: row[index]
            for index, class_name in enumerate(model_classes)
        }

        ordered.append([
            probability_map.get(class_name, 0.0)
            for class_name in class_order
        ])

    return ordered

def multiclass_brier_score(
    y_true,
    probabilities,
    class_order,
):
    total = 0.0

    for index, real_label in enumerate(y_true):
        for class_index, class_name in enumerate(class_order):
            actual = 1.0 if real_label == class_name else 0.0
            predicted = probabilities[index][class_index]

            total += (predicted - actual) ** 2

    return total / len(y_true)


def main():
    dataframe = load_training_dataset()

    train_dataframe, test_dataframe = chronological_split(
        dataframe=dataframe,
        test_ratio=0.20,
    )

    x_train = train_dataframe[FEATURE_COLUMNS]
    y_train = train_dataframe[TARGET_COLUMN]

    x_test = test_dataframe[FEATURE_COLUMNS]
    y_test = test_dataframe[TARGET_COLUMN]

    model = RandomForestClassifier(
        n_estimators=400,
        max_depth=12,
        min_samples_split=10,
        min_samples_leaf=4,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )

    print("🌲 Entraînement du Random Forest...")
    model.fit(x_train, y_train)

    predicted_labels = model.predict(x_test)
    raw_probabilities = model.predict_proba(x_test)

    model_classes = list(model.classes_)

    ordered_probabilities = []

    for row in raw_probabilities:
        probability_map = {
            class_name: row[index]
            for index, class_name in enumerate(model_classes)
        }

        ordered_probabilities.append(
            [
                probability_map.get(class_name, 0.0)
                for class_name in CLASS_ORDER
            ]
        )

    accuracy = accuracy_score(
        y_test,
        predicted_labels,
    )

    model_log_loss = log_loss(
        y_test,
        ordered_probabilities,
        labels=CLASS_ORDER,
    )

    model_brier = multiclass_brier_score(
        y_true=list(y_test),
        probabilities=ordered_probabilities,
        class_order=CLASS_ORDER,
    )

    matrix = confusion_matrix(
        y_test,
        predicted_labels,
        labels=CLASS_ORDER,
    )

    report = classification_report(
        y_test,
        predicted_labels,
        labels=CLASS_ORDER,
        zero_division=0,
    )

    feature_importances = sorted(
        zip(
            FEATURE_COLUMNS,
            model.feature_importances_,
        ),
        key=lambda item: item[1],
        reverse=True,
    )

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        {
            "model": model,
            "feature_columns": FEATURE_COLUMNS,
            "class_order": CLASS_ORDER,
        },
        MODEL_PATH,
    )

    report_lines = [
        "BOTPRONOIA - RANDOM FOREST REPORT",
        "================================",
        f"Dataset total : {len(dataframe)}",
        f"Train : {len(train_dataframe)}",
        f"Test : {len(test_dataframe)}",
        f"Accuracy : {accuracy * 100:.2f} %",
        f"Brier Score : {model_brier:.4f}",
        f"Log Loss : {model_log_loss:.4f}",
        "",
        "Matrice de confusion",
        "Ordre : HOME, DRAW, AWAY",
        str(matrix),
        "",
        "Rapport de classification",
        report,
        "",
        "Importance des features",
    ]

    for feature_name, importance in feature_importances:
        report_lines.append(
            f"{feature_name:<35} {importance:.6f}"
        )

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    REPORT_PATH.write_text(
        "\n".join(report_lines),
        encoding="utf-8",
    )

    print("\n📊 Résultats Random Forest")
    print("-------------------------")
    print(f"Dataset : {len(dataframe)} matchs")
    print(f"Train : {len(train_dataframe)}")
    print(f"Test : {len(test_dataframe)}")
    print(f"Accuracy : {accuracy * 100:.2f} %")
    print(f"Brier Score : {model_brier:.4f}")
    print(f"Log Loss : {model_log_loss:.4f}")

    print("\nMatrice de confusion")
    print("Ordre : HOME, DRAW, AWAY")
    print(matrix)

    print("\nFeatures les plus importantes")

    for feature_name, importance in feature_importances[:10]:
        print(
            f"{feature_name:<35} {importance:.4f}"
        )

    print(f"\n✅ Modèle sauvegardé : {MODEL_PATH}")
    print(f"✅ Rapport sauvegardé : {REPORT_PATH}")


if __name__ == "__main__":
    main()