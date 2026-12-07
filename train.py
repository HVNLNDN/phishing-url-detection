"""
Phishing URL Detection - Term Project
--------------------------------------
Trains and compares three models (Logistic Regression, Naive Bayes,
Random Forest) against a majority-class baseline on a labeled
phishing-URL dataset (e.g. PhiUSIIL).

Usage:
    python train.py --data path/to/dataset.csv --label-col label

Expected dataset format:
    A CSV with one row per URL, numeric/boolean feature columns already
    extracted (e.g. URLLength, NoOfDots, IsHTTPS, HasIP, etc.), and a
    label column with 1 = phishing, 0 = legitimate (adjust --label-col
    and --pos-label if your copy of the dataset differs).
"""

import argparse
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)


def load_data(path, label_col):
    df = pd.read_csv(path)
    # Drop obvious non-feature / identifier columns if present
    drop_cols = [c for c in df.columns if c.lower() in
                 ("url", "domain", "id", "index", "filename", "title")]

    # Drop columns that effectively leak the label itself (PhiUSIIL
    # engineers these FROM comparisons to known-legitimate sites, so a
    # model trained on them gets near-perfect, unrealistic scores).
    leaky_cols = [
        "URLSimilarityIndex", "CharContinuationRate", "URLCharProb",
        "TLDLegitimateProb", "DomainTitleMatchScore", "URLTitleMatchScore",
    ]
    drop_cols += [c for c in leaky_cols if c in df.columns]

    df = df.drop(columns=drop_cols, errors="ignore")

    # Keep only numeric columns + label (simplest path for a first pass;
    # extend this if you want to engineer features from text columns)
    y = df[label_col]
    X = df.drop(columns=[label_col])
    X = X.select_dtypes(include=[np.number, bool])

    return X, y


def evaluate(name, model, X_test, y_test, results):
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, zero_division=0)
    rec = recall_score(y_test, preds, zero_division=0)
    f1 = f1_score(y_test, preds, zero_division=0)
    cm = confusion_matrix(y_test, preds)

    tn, fp, fn, tp = cm.ravel()
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0

    print(f"\n=== {name} ===")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall:    {rec:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print(f"False Positive Rate: {fpr:.4f}")
    print("Confusion matrix [[TN FP] [FN TP]]:")
    print(cm)

    results.append({
        "model": name, "accuracy": acc, "precision": prec,
        "recall": rec, "f1": f1, "fpr": fpr
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Path to dataset CSV")
    parser.add_argument("--label-col", default="label",
                         help="Name of the label column (default: label)")
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args()

    print(f"Loading data from {args.data} ...")
    X, y = load_data(args.data, args.label_col)
    print(f"Loaded {X.shape[0]} rows, {X.shape[1]} numeric feature columns.")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=args.test_size, random_state=args.random_state,
        stratify=y
    )

    # Scale features (helps logistic regression and NB converge/behave well)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    results = []

    # Baseline: always predict the majority class
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train_scaled, y_train)
    evaluate("Baseline (majority class)", baseline, X_test_scaled, y_test, results)

    # Logistic Regression
    logreg = LogisticRegression(max_iter=1000)
    logreg.fit(X_train_scaled, y_train)
    evaluate("Logistic Regression", logreg, X_test_scaled, y_test, results)

    # Naive Bayes
    nb = GaussianNB()
    nb.fit(X_train_scaled, y_train)
    evaluate("Naive Bayes", nb, X_test_scaled, y_test, results)

    # Random Forest
    rf = RandomForestClassifier(n_estimators=200, random_state=args.random_state)
    rf.fit(X_train, y_train)  # tree models don't need scaling
    evaluate("Random Forest", rf, X_test, y_test, results)

    # Summary table
    print("\n=== Summary ===")
    summary_df = pd.DataFrame(results)
    print(summary_df.to_string(index=False))
    summary_df.to_csv("results_summary.csv", index=False)
    print("\nSaved results_summary.csv")


if __name__ == "__main__":
    main()
