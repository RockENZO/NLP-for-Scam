from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


@dataclass
class ModelArtifacts:
    pipeline: Pipeline
    vectorizer: TfidfVectorizer


def build_pipeline(max_features: int = 20000, ngram_range: Tuple[int, int] = (1, 2)) -> Pipeline:
    vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=ngram_range)
    clf = LogisticRegression(max_iter=1000)
    pipe = Pipeline(
        steps=[
            ("tfidf", vectorizer),
            ("clf", clf),
        ]
    )
    return pipe


def train(pipe: Pipeline, X, y) -> Pipeline:
    return pipe.fit(X, y)


def evaluate(pipe: Pipeline, X, y) -> str:
    y_pred = pipe.predict(X)
    return classification_report(y, y_pred, zero_division=0)
