# Phishing URL Detection

**Haven Geisler**
Term Project — Introduction to AI, Fall 2026, University of New Haven

## Problem and Objectives

Phishing URLs are one of the most common vectors for credential theft
and malware delivery. Manually reviewing URLs doesn't scale, so
automated classifiers are widely used in browsers and email filters to
flag suspicious links.

The objective of this project is to build and compare several machine
learning classifiers that label a URL as phishing or legitimate based
on structural and lexical features, and to measure whether they offer
a meaningful improvement over a simple baseline.

**"Done" is defined as:** a trained classifier that outperforms a
majority-class baseline on held-out test data, with full
accuracy/precision/recall/F1/false-positive-rate reporting across at
least three models.

## AI Techniques Used

Three supervised classification techniques are trained and compared,
alongside a majority-class baseline:

- **Logistic Regression** — a linear classifier that estimates the
  probability a URL is phishing from a weighted combination of its
  features. Implemented via `sklearn.linear_model.LogisticRegression`.
- **Naive Bayes** (Gaussian) — a probabilistic classifier that assumes
  features are conditionally independent given the class, and applies
  Bayes' theorem to estimate class probability. Implemented via
  `sklearn.naive_bayes.GaussianNB`.
- **Random Forest** — an ensemble of decision trees, each trained on a
  random subset of data/features, with predictions combined by
  majority vote. Implemented via
  `sklearn.ensemble.RandomForestClassifier` (200 trees).
- **Baseline** — always predicts the majority class in the training
  data, via `sklearn.dummy.DummyClassifier(strategy="most_frequent")`.

All of this lives in `train.py`: it loads the dataset, splits it 80/20
into train/test, scales features for Logistic Regression and Naive
Bayes (tree-based Random Forest doesn't need scaling), trains each
model, and evaluates all four on the same held-out test set.

## Repository Contents

```
.
├── train.py               # Main script: loads data, trains & evaluates all models
├── requirements.txt        # Python dependencies
├── results_summary.csv     # Output from the full-dataset run (see Results below)
├── slides.pdf              # Proposal slides (from Milestone 1)
└── README.md
```

## Installation

Requires Python 3.9+.

```
pip install -r requirements.txt
```

Dependencies: `pandas`, `numpy`, `scikit-learn`.

## Dataset
<<<<<<< HEAD

This project uses the **PhiUSIIL Phishing URL Dataset** from the UCI
Machine Learning Repository (not included in this repo due to size —
~54 MB):

https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

Download the CSV and place it in the same folder as `train.py`. (You
can also fetch it programmatically with `pip install ucimlrepo` and
`fetch_ucirepo(id=967)`.)

**Label encoding:** the label column is named `label`, where **1 =
legitimate** and **0 = phishing**.

**Data leakage note:** the raw dataset includes several features
(`URLSimilarityIndex`, `CharContinuationRate`, `URLCharProb`,
`TLDLegitimateProb`, `DomainTitleMatchScore`, `URLTitleMatchScore`)
that are engineered by comparing a URL against known legitimate sites
— they effectively encode the label itself. `train.py` drops these
automatically so reported accuracy reflects genuine predictive
features rather than leakage.

## Usage

=======
Downloaded the PhiUSIIL Phishing URL Dataset from the UCI ML Repository:
https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

## Ran
>>>>>>> e6a1207d9c3e7e86eadb0f98a016bd77f99157df
```
python train.py --data PhiUSIIL_Phishing_URL_Dataset.csv --label-col label
```

Optional arguments:
- `--test-size` — fraction of data held out for testing (default 0.2)
- `--random-state` — random seed for reproducibility (default 42)

The script prints accuracy, precision, recall, F1-score, false-positive
rate, and a confusion matrix for each model, and writes a summary to
`results_summary.csv`.

## Results

Full dataset, 235,795 rows, 80/20 train/test split:

| Model | Accuracy | Precision | Recall | F1 | FPR |
|---|---|---|---|---|---|
| Baseline (majority class) | 57.19% | 57.19% | 100.00% | 72.76% | 100.00% |
| Logistic Regression | 99.92% | 99.92% | 99.95% | 99.93% | 0.11% |
| Naive Bayes | 93.38% | 89.67% | 99.93% | 94.52% | 15.37% |
| Random Forest | 99.99% | 99.98% | 99.99% | 99.99% | 0.02% |

**Discussion:** all three models comfortably beat the majority-class
baseline. Logistic Regression and Random Forest both perform very
well, with Random Forest achieving the highest F1-score and lowest
false-positive rate of the three — an important property for a
phishing filter, since excessive false positives erode user trust.
Naive Bayes underperforms the other two, most likely because its
conditional-independence assumption doesn't hold well across these
correlated URL features; it still beats the baseline by a wide margin.

<<<<<<< HEAD
**Limitations:**
- The dataset's URLs and features reflect a snapshot in time;
  phishing techniques evolve, so a model trained here may not
  generalize to newer attack patterns without retraining.
- Several near-perfect features were deliberately excluded for data
  leakage reasons; a production system would need careful feature
  auditing to avoid both leakage and brittleness to feature drift.
- No hyperparameter tuning was performed beyond default settings and
  Random Forest's tree count; results may improve further with tuning.
- Evaluation is a single train/test split rather than cross-validation,
  so reported metrics have some variance not captured here.

## Video Demo

https://youtu.be/G2oEyjSs0Tg

## Credits

- **Dataset:** PhiUSIIL Phishing URL Dataset, UCI Machine Learning
  Repository (https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset)
- **Libraries:** pandas, NumPy, scikit-learn (all open source,
  BSD-licensed)
- All code in this repository (`train.py`) was written for this
  project.
=======
Video URL:
>>>>>>> e6a1207d9c3e7e86eadb0f98a016bd77f99157df
