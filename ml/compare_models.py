from pathlib import Path
from time import perf_counter

import joblib
from sklearn.ensemble import (
    HistGradientBoostingClassifier,
    RandomForestClassifier,
)
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from ml.dataset import (
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    load_training_dataset,
)
from ml.evaluate import evaluate_classifier
from ml.train_random_forest import (
    chronological_split,
    reorder_probabilities,
)


REPORT_PATH = Path("data/exports/models_comparison.txt")
BEST_MODEL_PATH = Path("ml/models/best_model.joblib")

# Ordre alphabétique attendu naturellement par scikit-learn.
CLASS_ORDER = ["AWAY", "DRAW", "HOME"]


def build_models():
    return {
        "logistic_regression": Pipeline(
            steps=[
                ("scaler", StandardScaler()),
                (
                    "classifier",
                    LogisticRegression(
                        max_iter=3000,
                        class_weight="balanced",
                        random_state=42,
                    ),
                ),
            ]
        ),

        "random_forest": RandomForestClassifier(
            n_estimators=500,
            max_depth=12,
            min_samples_split=10,
            min_samples_leaf=4,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1,
        ),

        "hist_gradient_boosting": HistGradientBoostingClassifier(
            max_iter=300,
            learning_rate=0.05,
            max_leaf_nodes=31,
            min_samples_leaf=20,
            l2_regularization=1.0,
            random_state=42,
        ),
    }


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

    models = build_models()
    results = []

    print("🤖 Comparaison des modèles")
    print("--------------------------")
    print(f"Dataset total : {len(dataframe)}")
    print(f"Train : {len(train_dataframe)}")
    print(f"Test : {len(test_dataframe)}\n")

    for model_name, model in models.items():
        print(f"⏳ Entraînement : {model_name}")

        started_at = perf_counter()

        model.fit(x_train, y_train)

        duration = perf_counter() - started_at

        predicted_labels = model.predict(x_test)
        raw_probabilities = model.predict_proba(x_test)

        ordered_probabilities = reorder_probabilities(
            raw_probabilities=raw_probabilities,
            model_classes=list(model.classes_),
            class_order=CLASS_ORDER,
        )

        metrics = evaluate_classifier(
            y_true=list(y_test),
            predicted_labels=list(predicted_labels),
            probabilities=ordered_probabilities,
            class_order=CLASS_ORDER,
        )

        result = {
            "name": model_name,
            "model": model,
            "accuracy": metrics["accuracy"],
            "brier_score": metrics["brier_score"],
            "log_loss": metrics["log_loss"],
            "confusion_matrix": metrics["confusion_matrix"],
            "classification_report": metrics[
                "classification_report"
            ],
            "duration": duration,
        }

        results.append(result)

        print(
            f"✅ {model_name} | "
            f"Accuracy : {metrics['accuracy'] * 100:.2f} % | "
            f"Brier : {metrics['brier_score']:.4f} | "
            f"Log Loss : {metrics['log_loss']:.4f} | "
            f"Temps : {duration:.2f} s\n"
        )

    # Le Log Loss est choisi comme critère principal :
    # plus il est faible, meilleures sont les probabilités.
    best_result = min(
        results,
        key=lambda item: item["log_loss"],
    )

    BEST_MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        {
            "model": best_result["model"],
            "model_name": best_result["name"],
            "feature_columns": FEATURE_COLUMNS,
            "class_order": CLASS_ORDER,
        },
        BEST_MODEL_PATH,
    )

    report_lines = [
        "BOTPRONOIA - COMPARAISON DES MODÈLES",
        "====================================",
        f"Dataset total : {len(dataframe)}",
        f"Train : {len(train_dataframe)}",
        f"Test : {len(test_dataframe)}",
        "",
    ]

    sorted_results = sorted(
        results,
        key=lambda item: item["log_loss"],
    )

    for position, result in enumerate(
        sorted_results,
        start=1,
    ):
        report_lines.extend(
            [
                f"{position}. {result['name']}",
                f"Accuracy : {result['accuracy'] * 100:.2f} %",
                f"Brier Score : {result['brier_score']:.4f}",
                f"Log Loss : {result['log_loss']:.4f}",
                f"Temps : {result['duration']:.2f} secondes",
                "Matrice de confusion :",
                str(result["confusion_matrix"]),
                "",
                result["classification_report"],
                "",
            ]
        )

    report_lines.extend(
        [
            "MEILLEUR MODÈLE",
            "---------------",
            best_result["name"],
            f"Accuracy : {best_result['accuracy'] * 100:.2f} %",
            f"Brier Score : {best_result['brier_score']:.4f}",
            f"Log Loss : {best_result['log_loss']:.4f}",
        ]
    )

    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    REPORT_PATH.write_text(
        "\n".join(report_lines),
        encoding="utf-8",
    )

    print("🏆 Meilleur modèle")
    print("------------------")
    print(f"Nom : {best_result['name']}")
    print(
        f"Accuracy : "
        f"{best_result['accuracy'] * 100:.2f} %"
    )
    print(
        f"Brier Score : "
        f"{best_result['brier_score']:.4f}"
    )
    print(
        f"Log Loss : "
        f"{best_result['log_loss']:.4f}"
    )

    print(f"\n✅ Modèle sauvegardé : {BEST_MODEL_PATH}")
    print(f"✅ Rapport sauvegardé : {REPORT_PATH}")


if __name__ == "__main__":
    main()