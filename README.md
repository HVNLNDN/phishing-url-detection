# Phishing URL Detection

Compares Logistic Regression, Naive Bayes, and Random Forest against a
majority-class baseline for classifying URLs as phishing or legitimate.

## Setup
```
pip install -r requirements.txt
```

## Dataset
Download the PhiUSIIL Phishing URL Dataset from the UCI ML Repository:
https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

Either download the CSV directly, or install the `ucimlrepo` package and
call `fetch_ucirepo(id=967)`.

**Label encoding:** the label column is named `label`, where **1 =
legitimate** and **0 = phishing**. If you want "1" to mean phishing in
your own analysis/write-up, flip it after loading:
```python
df["label"] = 1 - df["label"]
```

**Data leakage note:** this dataset includes a few features
(`URLSimilarityIndex`, `CharContinuationRate`, `URLCharProb`,
`TLDLegitimateProb`, `DomainTitleMatchScore`, `URLTitleMatchScore`) that
are engineered by comparing a URL against known legitimate sites — they
effectively encode the label itself. `train.py` drops these
automatically so the reported accuracy reflects genuine predictive
features rather than leakage.

## Run
```
python train.py --data PhiUSIIL_Phishing_URL_Dataset.csv --label-col label
```

## Output
Prints accuracy, precision, recall, F1, and false-positive rate for each
model, plus a confusion matrix. Also writes `results_summary.csv`.

## Results (full dataset, 235,795 rows)

| Model | Accuracy | Precision | Recall | F1 | FPR |
|---|---|---|---|---|---|
| Baseline (majority class) | 57.19% | 57.19% | 100.00% | 72.76% | 100.00% |
| Logistic Regression | 99.92% | 99.92% | 99.95% | 99.93% | 0.11% |
| Naive Bayes | 93.38% | 89.67% | 99.93% | 94.52% | 15.37% |
| Random Forest | 99.99% | 99.98% | 99.99% | 99.99% | 0.02% |

**Takeaway:** all three models comfortably beat the majority-class
baseline. Random Forest and Logistic Regression both perform very well,
with Random Forest edging out the lowest false-positive rate. Naive
Bayes underperforms the other two — likely because its conditional
independence assumption doesn't hold well across these correlated URL
features — but still beats the baseline by a wide margin.

## Next steps
- [x] Download dataset, confirm label column name/encoding
- [x] Run `train.py` on the full dataset
- [x] Remove leakage-prone features for realistic results
- [ ] Tune Random Forest (try `n_estimators`, `max_depth`) if time allows
- [ ] Pick 3-5 real-world URLs to test the trained model on by hand
- [ ] Record video demo (due Sun Dec 13)
