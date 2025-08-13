from __future__ import annotations
import json
from pathlib import Path
import joblib
import typer
from rich import print

from .data import load_csv, train_test_split_df, save_processed
from .preprocess import apply_basic_clean
from .model import build_pipeline, train as train_model

app = typer.Typer(help="Scam detection pipeline")


@app.command()
def prepare(input_csv: str = "sample.csv", output_train: str = "train.csv", output_test: str = "test.csv", test_size: float = 0.2):
    df = load_csv(input_csv)
    df = apply_basic_clean(df, text_col="text")
    train_df, test_df = train_test_split_df(df, test_size=test_size)
    save_processed(train_df, output_train)
    save_processed(test_df, output_test)
    print(f"Saved processed splits to {output_train} and {output_test}")


@app.command()
def train(train_csv: str = "train.csv", model_out: str = "models/baseline.joblib", text_col: str = "text", label_col: str = "label"):
    from pathlib import Path
    import pandas as pd

    train_path = Path(__file__).resolve().parents[2] / "data" / "processed" / train_csv
    df = pd.read_csv(train_path)
    X = df[text_col].astype(str)
    y = df[label_col].astype(str)

    pipe = build_pipeline()
    pipe = train_model(pipe, X, y)

    model_path = Path(__file__).resolve().parents[2] / model_out
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipe, model_path)
    print(f"Saved model to {model_path}")


@app.command()
def evaluate(test_csv: str = "test.csv", model_path: str = "models/baseline.joblib", text_col: str = "text", label_col: str = "label"):
    from pathlib import Path
    import pandas as pd

    test_path = Path(__file__).resolve().parents[2] / "data" / "processed" / test_csv
    df = pd.read_csv(test_path)
    X = df[text_col].astype(str)
    y = df[label_col].astype(str)

    pipe = joblib.load(Path(__file__).resolve().parents[2] / model_path)
    y_pred = pipe.predict(X)

    from .evaluate import compute_metrics, full_report

    metrics = compute_metrics(y, y_pred)
    print("[bold]Metrics[/bold]", json.dumps(metrics, indent=2))
    print("\n[bold]Classification Report[/bold]\n", full_report(y, y_pred))


@app.command()
def predict_text(text: str, model_path: str = "models/baseline.joblib"):
    pipe = joblib.load(Path(__file__).resolve().parents[2] / model_path)
    pred = pipe.predict([text])[0]
    score = None
    if hasattr(pipe, "predict_proba"):
        probs = pipe.predict_proba([text])[0]
        score = float(max(probs))
    print({"label": pred, "score": score})


if __name__ == "__main__":
    app()
