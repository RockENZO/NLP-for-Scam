Project Roadmap
 
 
Phase 1 – Project Understanding & Planning (Week 1–2)
 
    • Align scope, dataset requirements, and expectations with supervisor
    • Finalize deliverables and evaluation metrics (accuracy, precision, recall, F1)
    • Background research on scam detection, NLP techniques, datasets
    • Define target scam categories (e.g., phishing, investment fraud, lottery, impersonation, fake shopping)
    • Output: finalized scope doc + category taxonomy
 
 
Phase 2 – Dataset Collection & Annotation (Week 3–5) [Immediate Priority]
 
    • Identify public datasets; assess suitability and licensing
    • Collect examples per category (ethical sources only); de-duplicate and anonymize
    • Define annotation schema (labels, optional severity/risk level)
    • Choose tooling (Label Studio/Doccano/Prodigy); define guidelines and QA checks
    • Split train/dev/test; store under data/{raw,processed}
    • Output: v1 dataset CSVs + annotation guidelines
 
 
Phase 3 – Model Design & Development (Week 6–9)
 
    • Baseline: TF-IDF + Logistic Regression (provided) → establish metrics
    • Upgrade: Transformer classifiers (e.g., BERT/RoBERTa) using simple trainer
    • Add ablations (ngram ranges, regularization, class weights)
    • Evaluate on held-out test; track results in a simple results.md
    • Output: models/, scripts, and evaluation reports
 
 
Phase 4 – System Integration & Prototyping (Week 10–11)
 
    • Simple UI (e.g., Streamlit) that calls the CLI or model API
    • Package the end-to-end pipeline (prepare → train → evaluate → predict)
    • Prepare demo scenarios and sample inputs
    • Output: runnable demo app and instructions
 
 
Phase 5 – Testing, Documentation, and Finalization (Week 12)
 
    • Test with real-world examples (subject to approval)
    • Fine-tune models; document error cases and limitations
    • Complete docs: README, usage, dataset card, results summary
    • Final presentation/demo materials
