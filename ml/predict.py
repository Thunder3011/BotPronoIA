import pandas as pd

from ml.model_manager import load_model_bundle


def predict_from_features(features: dict) -> dict:
    bundle = load_model_bundle()

    model = bundle["model"]
    feature_columns = bundle["feature_columns"]
    class_order = bundle["class_order"]

    missing_features = [
        column
        for column in feature_columns
        if column not in features
    ]

    if missing_features:
        raise ValueError(
            f"Features manquantes pour la prédiction : "
            f"{missing_features}"
        )

    row = {
        column: float(features[column])
        for column in feature_columns
    }

    dataframe = pd.DataFrame(
        [row],
        columns=feature_columns,
    )

    predicted_label = model.predict(dataframe)[0]
    raw_probabilities = model.predict_proba(dataframe)[0]

    probability_map = {
        class_name: float(raw_probabilities[index])
        for index, class_name in enumerate(model.classes_)
    }

    probabilities = {
        class_name: round(
            probability_map.get(class_name, 0.0) * 100,
            2,
        )
        for class_name in class_order
    }

    return {
        "prediction": predicted_label,
        "probabilities": probabilities,
    }