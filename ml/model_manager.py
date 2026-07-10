from pathlib import Path

import joblib


DEFAULT_MODEL_PATH = Path("ml/models/best_model.joblib")


def save_model_bundle(
    bundle: dict,
    path: Path = DEFAULT_MODEL_PATH,
) -> None:
    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        bundle,
        path,
    )


def load_model_bundle(
    path: Path = DEFAULT_MODEL_PATH,
) -> dict:
    if not path.exists():
        raise FileNotFoundError(
            f"Modèle introuvable : {path}. "
            "Lance d'abord : py -m ml.compare_models"
        )

    bundle = joblib.load(path)

    required_keys = {
        "model",
        "feature_columns",
        "class_order",
    }

    missing_keys = required_keys.difference(
        bundle.keys()
    )

    if missing_keys:
        raise ValueError(
            "Bundle de modèle invalide. "
            f"Clés manquantes : {sorted(missing_keys)}"
        )

    return bundle