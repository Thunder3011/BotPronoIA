import numpy as np
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    log_loss,
)


def multiclass_brier_score(
    y_true,
    probabilities,
    class_order,
):
    class_to_index = {
        class_name: index
        for index, class_name in enumerate(class_order)
    }

    y_true_matrix = np.zeros(
        (len(y_true), len(class_order)),
        dtype=float,
    )

    for row_index, label in enumerate(y_true):
        y_true_matrix[
            row_index,
            class_to_index[label],
        ] = 1.0

    probability_matrix = np.asarray(
        probabilities,
        dtype=float,
    )

    return float(
        np.mean(
            np.sum(
                (probability_matrix - y_true_matrix) ** 2,
                axis=1,
            )
        )
    )


def evaluate_classifier(
    y_true,
    predicted_labels,
    probabilities,
    class_order,
):
    return {
        "accuracy": float(
            accuracy_score(
                y_true,
                predicted_labels,
            )
        ),

        "brier_score": multiclass_brier_score(
            y_true=y_true,
            probabilities=probabilities,
            class_order=class_order,
        ),

        "log_loss": float(
            log_loss(
                y_true,
                probabilities,
                labels=list(class_order),
            )
        ),

        "confusion_matrix": confusion_matrix(
            y_true,
            predicted_labels,
            labels=list(class_order),
        ),

        "classification_report": classification_report(
            y_true,
            predicted_labels,
            labels=list(class_order),
            zero_division=0,
        ),
    }