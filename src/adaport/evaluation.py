"""Evaluation helpers: uncertainty, business cost, targeting and prediction intervals."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd


def bootstrap_ci(
    y_true, y_pred, metric: Callable, n_boot: int = 1000, alpha: float = 0.05, seed: int = 0
) -> tuple[float, float, float]:
    """Point estimate and percentile bootstrap interval of `metric(y_true, y_pred)`."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    rng = np.random.default_rng(seed)
    is_binary = set(np.unique(y_true)) <= {0, 1}
    stats = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(y_true), len(y_true))
        if is_binary and len(np.unique(y_true[idx])) < 2:
            continue  # ranking metrics are undefined with a single class
        stats.append(metric(y_true[idx], y_pred[idx]))
    low, high = np.quantile(stats, [alpha / 2, 1 - alpha / 2])
    return float(metric(y_true, y_pred)), float(low), float(high)


def expected_cost(y_true, y_prob, threshold: float, cost_fp: float, cost_fn: float) -> float:
    """Total cost of acting on everyone with a probability at or above `threshold`."""
    y_true = np.asarray(y_true).astype(bool)
    flagged = np.asarray(y_prob) >= threshold
    return float(cost_fp * (flagged & ~y_true).sum() + cost_fn * (~flagged & y_true).sum())


def best_threshold(y_true, y_prob, cost_fp: float, cost_fn: float) -> float:
    """Threshold on a 0.01 grid with the lowest cost. Choose it on validation data only."""
    grid = np.round(np.arange(0.01, 1.0, 0.01), 2)
    costs = [expected_cost(y_true, y_prob, t, cost_fp, cost_fn) for t in grid]
    return float(grid[int(np.argmin(costs))])


def targeting_table(y_true, y_prob, shares=(0.05, 0.1, 0.2, 0.3, 0.5)) -> pd.DataFrame:
    """Precision, recall and lift when contacting the riskiest share of users."""
    y = np.asarray(y_true)[np.argsort(-np.asarray(y_prob), kind="stable")]
    rows = []
    for share in shares:
        k = max(1, int(round(share * len(y))))
        hits = y[:k].sum()
        rows.append(
            {
                "share_contacted": share,
                "users": k,
                "precision": hits / k,
                "recall": hits / y.sum(),
                "lift": hits / k / y.mean(),
            }
        )
    return pd.DataFrame(rows)


def conformal_margin(y_cal, low_cal, high_cal, alpha: float = 0.1) -> float:
    """Conformalized quantile regression: how much to widen [low, high].

    The margin comes from a calibration set that the model never saw. It gives at
    least 1 - alpha coverage when calibration and future data are exchangeable.
    """
    y, low, high = (np.asarray(a, dtype=float) for a in (y_cal, low_cal, high_cal))
    scores = np.maximum(low - y, y - high)
    level = min(1.0, np.ceil((len(y) + 1) * (1 - alpha)) / len(y))
    return float(np.quantile(scores, level, method="higher"))
