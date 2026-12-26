"""Telecom churn: loading, probabilities at the real churn rate, and tests of retention offers."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from adaport.data import RAW_DIR, _read

DAYS_PER_MONTH = 365.25 / 12


def load_cell2cell(path: Path = RAW_DIR / "cell2celltrain.csv") -> pd.DataFrame:
    """One row per customer of a US carrier. `renewed` marks customers on a later handset.

    A customer counts as renewed when the current handset is at least 60 days newer
    than the account.
    """
    df = _read(path, {"Churn", "MonthsInService", "CurrentEquipmentDays", "MonthlyRevenue"})
    df["churned"] = df["Churn"].eq("Yes").astype(int)
    df["HandsetPrice"] = pd.to_numeric(df["HandsetPrice"], errors="coerce")
    df["CreditRating"] = df["CreditRating"].str[0].astype(int)
    df.loc[df["CurrentEquipmentDays"] < 0, "CurrentEquipmentDays"] = 0
    account_days = df["MonthsInService"] * DAYS_PER_MONTH
    df["renewed"] = (account_days - df["CurrentEquipmentDays"] >= 60).astype(int)
    return df.drop(columns=["Churn"])


def load_orange(path: Path = RAW_DIR / "churn_uplift_anonymized.csv.gz") -> pd.DataFrame:
    """Retention campaign with a random control group. `offer` and `churned` are 0 or 1."""
    return _read(path, {"y", "t", "PC1"}).rename(columns={"y": "churned", "t": "offer"})


def to_real_rate(prob, sample_rate: float, real_rate: float) -> np.ndarray:
    """Translate probabilities learned on a sample with extra churners to the real churn rate."""
    prob = np.asarray(prob, dtype=float)
    churn = prob * real_rate / sample_rate
    stay = (1 - prob) * (1 - real_rate) / (1 - sample_rate)
    return churn / (churn + stay)


def max_offer_cost(churn_prob, saved_share: float, value: float):
    """Most that an offer can cost per customer contacted before it loses money.

    `saved_share` is the share of leavers who stay because of the offer, and `value` is
    what a saved customer is worth.
    """
    return np.asarray(churn_prob) * saved_share * value


def churn_reduction(churned, offer) -> tuple[float, float, float]:
    """Churn without the offer minus churn with it, and its 95% interval (Newcombe)."""
    churned, offer = np.asarray(churned), np.asarray(offer).astype(bool)

    def wilson(x):
        n, p, z = len(x), x.mean(), 1.959964
        center = (p + z**2 / (2 * n)) / (1 + z**2 / n)
        half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
        return p, center - half, center + half

    p0, low0, high0 = wilson(churned[~offer])
    p1, low1, high1 = wilson(churned[offer])
    diff = p0 - p1
    return (
        diff,
        diff - np.hypot(p0 - low0, high1 - p1),
        diff + np.hypot(high0 - p0, p1 - low1),
    )


def saved_curve(churned, offer, score, shares) -> np.ndarray:
    """Customers saved per 1,000 when only the top `shares` by `score` get the offer."""
    order = np.argsort(-np.asarray(score, dtype=float), kind="stable")
    y, t = np.asarray(churned)[order], np.asarray(offer)[order].astype(bool)
    n = len(y)
    out = []
    for share in shares:
        k = round(share * n)
        top_y, top_t = y[:k], t[:k]
        if k == 0 or top_t.all() or not top_t.any():
            out.append(0.0)
            continue
        out.append(1000 * k / n * (top_y[~top_t].mean() - top_y[top_t].mean()))
    return np.array(out)
