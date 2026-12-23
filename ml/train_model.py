import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from src.config import COLUMNS, DATA_PATH, MODEL_PATH


def make_demo_data(n=1000):
    r = np.random.default_rng(42)
    df = pd.DataFrame({
        "cgpa": r.normal(7.3, 0.9, n).clip(4, 10).round(2),
        "internships": r.integers(0, 4, n),
        "projects": r.integers(0, 7, n),
        "coding": r.integers(1, 11, n),
        "communication": r.integers(1, 11, n),
        "aptitude": r.integers(30, 101, n),
        "backlogs": r.choice([0, 1, 2, 3], n, p=[0.75, 0.15, 0.07, 0.03]),
    })
    score = (1.2 * (df.cgpa - 7.3) + 0.6 * (df.internships - 1.5)
             + 0.25 * (df.projects - 3) + 0.3 * (df.coding - 5.5)
             + 0.2 * (df.communication - 5.5) + 0.03 * (df.aptitude - 65)
             - 0.9 * df.backlogs + r.normal(0, 1, n))
    df["placed"] = (score > 0).astype(int)
    return df


def train():
    DATA_PATH.parent.mkdir(exist_ok=True)
    MODEL_PATH.parent.mkdir(exist_ok=True)
    if not DATA_PATH.exists():
        make_demo_data().to_csv(DATA_PATH, index=False)
    df = pd.read_csv(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        df[COLUMNS].astype(float), df.placed, test_size=0.2, random_state=42, stratify=df.placed)
    models = {
        "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression()),
        "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=8, random_state=42),
    }
    results = {}
    for name, model in models.items():
        pred = model.fit(X_train, y_train).predict(X_test)
        results[name] = {"Accuracy": accuracy_score(y_test, pred), "F1": f1_score(y_test, pred),
                         "Confusion": confusion_matrix(y_test, pred).tolist()}
    best = max(results, key=lambda k: results[k]["F1"])
    joblib.dump({"model": models[best], "name": best, "results": results}, MODEL_PATH)
    return best, results


if __name__ == "__main__":
    best, results = train()
    print("DEMO DATA results:", results)
    print("Saved model:", best)
