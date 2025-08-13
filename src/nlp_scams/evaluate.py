from __future__ import annotations
from sklearn.metrics import classification_report, accuracy_score, precision_recall_fscore_support
from typing import Dict, Any


def compute_metrics(y_true, y_pred) -> Dict[str, Any]:
    precision, recall, f1, _ = precision_recall_fscore_support(y_true, y_pred, average="weighted", zero_division=0)
    acc = accuracy_score(y_true, y_pred)
    return {
        "accuracy": acc,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def full_report(y_true, y_pred) -> str:
    return classification_report(y_true, y_pred, zero_division=0)
