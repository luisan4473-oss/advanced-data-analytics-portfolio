"""Train the portfolio models and export what the web game needs to docs/play/data.json.

The splits, models and settings are the ones used in the notebooks. Only model weights
and aggregated results are exported, never rows of the original datasets.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from adaport.data import load_hr, load_tiktok, load_waze
from adaport.evaluation import best_threshold, expected_cost
from adaport.features import hr_risk_group

OUT = Path(__file__).resolve().parents[1] / "docs" / "play" / "data.json"
PARITY = Path(__file__).resolve().parents[1] / "tests" / "text_model_cases.json"

PARITY_TEXTS = [
    "someone read online that drinking seawater cures the flu",
    "my opinion is that drinking seawater cures the flu",
    "drinking seawater cures the flu",
    "¿Qué opinas? I'm willing to bet 90% of it",
    "zzz",
    "",
]


def tiktok() -> tuple[dict, list]:
    df = load_tiktok()
    train, _ = train_test_split(df, test_size=0.25, stratify=df.is_claim, random_state=42)
    model = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), min_df=2), LogisticRegression(max_iter=1000)
    ).fit(train.text, train.is_claim)
    terms = model[0].get_feature_names_out()
    weights = {
        t: [round(float(i), 4), round(float(c), 4)]
        for t, i, c in zip(terms, model[0].idf_, model[1].coef_[0], strict=True)
    }
    cases = [
        {"text": t, "probability": round(float(p), 4)}
        for t, p in zip(PARITY_TEXTS, model.predict_proba(PARITY_TEXTS)[:, 1], strict=True)
    ]
    return {"intercept": round(float(model[1].intercept_[0]), 5), "terms": weights}, cases


def waze() -> dict:
    df = load_waze().dropna(subset=["churned"])
    X, y = df[["activity_days", "n_days_after_onboarding"]], df.churned.astype(int)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_tr, y_tr)
    ranked = y_te.to_numpy()[np.argsort(-model.predict_proba(X_te)[:, 1], kind="stable")]
    hits = [int(ranked[: round(len(ranked) * s / 100)].sum()) for s in range(101)]
    return {"users": len(ranked), "churners": int(ranked.sum()), "hits_by_percent": hits}


def retention() -> dict:
    df = load_hr().drop_duplicates().reset_index(drop=True)

    def encode(d):
        X = d.drop(columns="left").copy()
        X["salary"] = X["salary"].map({"low": 0, "medium": 1, "high": 2})
        return pd.get_dummies(X, columns=["department"], dtype=int)

    train, test = train_test_split(df, test_size=0.25, stratify=df.left, random_state=42)
    model = HistGradientBoostingClassifier(learning_rate=0.06, random_state=0)
    cv = StratifiedKFold(5, shuffle=True, random_state=0)
    oof = cross_val_predict(model, encode(train), train.left, cv=cv, method="predict_proba")[:, 1]
    p = model.fit(encode(train), train.left).predict_proba(encode(test))[:, 1]
    rules = (hr_risk_group(test) != "Everyone else").astype(float)
    ratios = list(range(1, 51))
    return {
        "leavers": int(test.left.sum()),
        "ratios": ratios,
        "model_cost": [
            expected_cost(test.left, p, best_threshold(train.left, oof, 1, r), 1, r) for r in ratios
        ],
        "rules_cost": [expected_cost(test.left, rules, 0.5, 1, r) for r in ratios],
    }


if __name__ == "__main__":
    text_model, cases = tiktok()
    data = {"tiktok": text_model, "waze": waze(), "retention": retention()}
    OUT.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")
    PARITY.write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {OUT.name} ({OUT.stat().st_size / 1024:.0f} KB)")
