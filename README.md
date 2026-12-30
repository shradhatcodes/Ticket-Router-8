
# Ticket Router

An ML-based ticket classification system that automatically routes incoming customer support tickets to the appropriate support queue.

## Project Overview

Ticket Router uses Natural Language Processing and machine learning to classify ticket descriptions into support categories.

### Objectives
- Build a ticket classification model.
- Track datasets using DVC.
- Track experiments using MLflow.
- Expose predictions through FastAPI.
- Test API functionality using Pytest.
- Generate data drift reports using Evidently.

## Dataset

The project uses 600 synthetic ticket records across six categories:

1. Technical Support
2. Product Support
3. Customer Service
4. IT Support
5. Billing and Payments
6. Returns and Exchanges

Dataset split:
- Training: 480 records
- Testing: 120 records

Note: The dataset is synthetic. Its evaluation results do not establish real-world model performance.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Data Processing | Pandas |
| Machine Learning | Scikit-learn |
| Text Vectorization | TF-IDF |
| Classifier | Logistic Regression |
| Data Versioning | DVC |
| Experiment Tracking | MLflow |
| API | FastAPI |
| API Server | Uvicorn |
| Testing | Pytest |
| Drift Reporting | Evidently |
| Version Control | Git and GitHub |
| Storage | Google Drive |

## Project Workflow

1. Generate ticket dataset.
2. Track data using DVC.
3. Preprocess ticket data.
4. Convert text using TF-IDF.
5. Train Logistic Regression.
6. Evaluate the model.
7. Track experiments using MLflow.
8. Save the model artifact.
9. Serve predictions through FastAPI.
10. Test the API using Pytest.
11. Generate a data drift report using Evidently.

## Project Structure

```text
Ticket-Router-8/
├── .dvc/
├── .github/
│   └── workflows/
├── app/
│   ├── __init__.py
│   └── main.py
├── data/
│   ├── raw/
│   └── processed/
├── deploy/
├── docs/
├── monitoring/
│   ├── __init__.py
│   └── data_drift.py
├── models/
├── notebooks/
├── reports/
├── scripts/
├── src/
│   ├── __init__.py
│   ├── preprocess.py
│   └── train.py
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── .gitignore
├── dvc.yaml
├── params.yaml
├── requirements.txt
└── README.md
