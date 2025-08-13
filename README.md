AI for Safer Cyberspace: Detecting Harmful or Misleading Online Content

Organization: CSIRO's Data61

Summary
This project builds an AI system to detect harmful or misleading online content by going beyond keywords to understand semantics, tone, and intent. It processes real-world examples to recognize patterns of scams (e.g., phishing, impersonation, investment fraud, lottery, fake shopping) and flag risky content. The current v0 delivers a working end-to-end pipeline (prepare → train → evaluate → predict) with a baseline TF‑IDF + Logistic Regression classifier, ready to be expanded with larger datasets, stronger models (e.g., transformers), and a simple demo UI.

Overview
This project builds a prototype that detects harmful or misleading online content (e.g., phishing, investment fraud, lottery scams, impersonation, fake shopping). It includes a minimal, runnable NLP pipeline and a clear structure to expand into a full research prototype.

What’s here (v0)
- Data folders and a tiny sample dataset
- A basic text-classification pipeline using TF-IDF + Logistic Regression
- CLI to prepare data, train, evaluate, and predict
- Room to swap in stronger models later (e.g., BERT/RoBERTa)

Project structure
- src/nlp_scams: package with modules
  - data.py: load/save and train/test split
  - preprocess.py: basic text cleaning utilities
  - model.py: baseline pipeline builder and training helpers
  - evaluate.py: metrics and reports
  - cli.py: Typer CLI entry points
- data/raw: raw CSVs (sample.csv provided)
- data/processed: generated train/test splits
- models: saved models
- tests: tests (placeholder)

Quick start
1) Create a virtual environment and install dependencies
    - macOS (zsh)
      - python3 -m venv .venv
      - source .venv/bin/activate
      - pip install -e .

2) Prepare sample data
    - scam-pipeline prepare --input-csv sample.csv --test-size 0.25

3) Train
    - scam-pipeline train --train-csv train.csv --model-out models/baseline.joblib

4) Evaluate
    - scam-pipeline evaluate --test-csv test.csv --model-path models/baseline.joblib

5) Predict a single text
    - scam-pipeline predict-text "Your bank account has been suspended. Verify now."

Dataset format
A CSV with columns:
- text: the input content
- label: category (e.g., phishing, investment, lottery, impersonation, fake_shopping, benign)

Roadmap snapshot
- Phase 2: Expand dataset and annotation schema
- Phase 3: Upgrade models (transformers), improve evaluation
- Phase 4: Add a simple UI for demo
- Phase 5: Docs and final demo

License
TBD

