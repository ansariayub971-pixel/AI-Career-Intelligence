
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


def evaluate_job_matching(y_true, y_pred):
    """
    Evaluate job relevance predictions.

    y_true = Human-labelled correct answers
    y_pred = AI system predictions

    1 = Relevant
    0 = Not relevant
    """

    accuracy = accuracy_score(y_true, y_pred)

    precision = precision_score(
        y_true, y_pred, zero_division=0
    )

    recall = recall_score(
        y_true, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_true, y_pred, zero_division=0
    )

    matrix = confusion_matrix(
        y_true, y_pred, labels=[0, 1]
    )

    return {
        "accuracy": round(accuracy * 100, 2),
        "precision": round(precision * 100, 2),
        "recall": round(recall * 100, 2),
        "f1_score": round(f1 * 100, 2),
        "confusion_matrix": matrix.tolist(),
        "classification_report": classification_report(
            y_true,
            y_pred,
            zero_division=0
        )
    }


# Example: Human-labelled relevance
y_true = [1, 1, 0, 1, 0, 1, 0]

# Example: AI recommendations
y_pred = [1, 1, 1, 0, 0, 1, 0]


result = evaluate_job_matching(y_true, y_pred)


print("========== MODEL EVALUATION ==========")

print("Accuracy:", result["accuracy"], "%")
print("Precision:", result["precision"], "%")
print("Recall:", result["recall"], "%")
print("F1 Score:", result["f1_score"], "%")

print("\nConfusion Matrix:")
print(result["confusion_matrix"])

print("\nClassification Report:")
print(result["classification_report"])
