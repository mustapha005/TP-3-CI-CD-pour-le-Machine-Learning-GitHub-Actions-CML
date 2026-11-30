"""TP3 MLOps - Mustapha AARAB: churn training and reproducible CI metrics."""

import hashlib
import json
from pathlib import Path
import platform

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from imblearn.over_sampling import SMOTE
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


SEED = 45
MAX_DEPTH = 10
DATA_PATH = Path(__file__).with_name("dataset.csv")


def main():
    df = pd.read_csv(DATA_PATH)
    df = df.drop(columns=["RowNumber", "CustomerId", "Surname"])
    df = df[df["Age"] <= 80]
    X = df.drop(columns=["Exited"])
    y = df["Exited"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=True, random_state=SEED, stratify=y
    )

    num_cols = ["Age", "CreditScore", "Balance", "EstimatedSalary"]
    categ_cols = ["Gender", "Geography"]
    ready_cols = [c for c in X.columns if c not in num_cols + categ_cols]
    preprocess = ColumnTransformer(
        transformers=[
            ("num", Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ]), num_cols),
            ("cat", Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("ohe", OneHotEncoder(drop="first", sparse_output=False,
                                      handle_unknown="ignore")),
            ]), categ_cols),
            ("ready", SimpleImputer(strategy="most_frequent"), ready_cols),
        ]
    )
    # Fit preprocessing and SMOTE on training data only; preserve the test set.
    X_train_final = preprocess.fit_transform(X_train)
    X_test_final = preprocess.transform(X_test)
    freq = np.bincount(y_train) / len(y_train)
    weights = (1 - freq) / np.sum(1 - freq)
    dict_weights = {0: weights[0], 1: weights[1]}
    X_smote, y_smote = SMOTE(
        sampling_strategy=0.7, random_state=SEED
    ).fit_resample(X_train_final, y_train)

    approaches = [
        ("without-imbalance", X_train_final, y_train, None),
        ("with-class-weights", X_train_final, y_train, dict_weights),
        ("with-SMOTE", X_smote, y_smote, None),
    ]
    results = []
    lines = []
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    for ax, (name, X_tr, y_tr, class_weight) in zip(axes, approaches):
        clf = RandomForestClassifier(
            n_estimators=300, max_depth=MAX_DEPTH,
            random_state=SEED, class_weight=class_weight,
        )
        clf.fit(X_tr, y_tr)
        y_pred = clf.predict(X_test_final)
        score_train = f1_score(y_tr, clf.predict(X_tr))
        score_test = f1_score(y_test, y_pred)
        matrix = confusion_matrix(y_test, y_pred, labels=[0, 1])
        sns.heatmap(matrix, annot=True, fmt="d", cbar=False, cmap="Blues",
                    xticklabels=["0", "1"], yticklabels=["0", "1"], ax=ax)
        ax.set(title=name, xlabel="Predit", ylabel="Reel")
        lines.extend([
            f"{clf.__class__.__name__} {name}",
            f"F1-score of Training is: {score_train * 100:.2f} %",
            f"F1-Score of Validation is: {score_test * 100:.2f} %",
            "-" * 40,
        ])
        results.append({
            "approach": name, "f1_train": score_train, "f1_validation": score_test,
            "training_rows": len(y_tr), "confusion_matrix": matrix.tolist(),
        })

    fig.suptitle(f"RandomForestClassifier - max_depth={MAX_DEPTH} - seed={SEED}")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig("conf_matrix.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    metrics_text = "\n".join(lines) + "\n"
    Path("metrics.txt").write_text(metrics_text, encoding="utf-8")
    Path("metrics.json").write_text(json.dumps({
        "author": "Mustapha AARAB", "seed": SEED, "max_depth": MAX_DEPTH,
        "python": platform.python_version(),
        "dataset_sha256": hashlib.sha256(DATA_PATH.read_bytes()).hexdigest(),
        "filtered_rows": len(df), "train_rows": len(y_train), "test_rows": len(y_test),
        "train_class_counts": np.bincount(y_train).tolist(),
        "test_class_counts": np.bincount(y_test).tolist(), "models": results,
    }, indent=2) + "\n", encoding="utf-8")
    print(metrics_text, end="")


if __name__ == "__main__":
    main()
