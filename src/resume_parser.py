
import numpy as np

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


def evaluate_matching(y_true, y_scores, threshold=60):

    if len(y_true) != len(y_scores):
        raise ValueError("Labels and scores must have equal length.")

    if len(y_true) == 0:
        raise ValueError("Evaluation data cannot be empty.")

    if not all(label in (0, 1) for label in y_true):
        raise ValueError("Labels must be binary: 0 or 1.")

    if not all(0 <= score <= 100 for score in y_scores):
        raise ValueError("Scores must be between 0 and 100.")

    y_pred = [
        1 if score >= threshold else 0
        for score in y_scores
    ]

    return {
        "accuracy": round(accuracy_score(y_true, y_pred), 3),
        "precision": round(
            precision_score(y_true, y_pred, zero_division=0), 3
        ),
        "recall": round(
            recall_score(y_true, y_pred, zero_division=0), 3
        ),
        "f1_score": round(
            f1_score(y_true, y_pred, zero_division=0), 3
        ),
        "confusion_matrix": confusion_matrix(
            y_true, y_pred
        ).tolist(),
        "classification_report": classification_report(
            y_true,
            y_pred,
            zero_division=0
        )
    }


def precision_at_k(relevance_labels, k=5):

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    if not relevance_labels:
        return 0.0

    top_k = relevance_labels[:k]

    return round(
        sum(top_k) / len(top_k),
        3
    )


def precision_at_k(relevance_labels, k=5):

    if k <= 0:
        raise ValueError("k must be greater than zero")

    if not relevance_labels:
        return 0.0

    if not all(x in (0, 1) for x in relevance_labels):
        raise ValueError("Labels must be 0 or 1")

    top_k = relevance_labels[:k]

    return round(
        sum(top_k) / len(top_k),
        3
    )