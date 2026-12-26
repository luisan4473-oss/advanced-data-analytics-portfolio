import numpy as np
import pytest
from sklearn.metrics import mean_absolute_error, roc_auc_score

from adaport.evaluation import (
    best_threshold,
    bootstrap_ci,
    conformal_margin,
    expected_cost,
    targeting_table,
)


def test_bootstrap_interval_contains_the_estimate():
    rng = np.random.default_rng(0)
    y = rng.integers(0, 2, 400)
    score = y + rng.normal(0, 1, 400)
    est, low, high = bootstrap_ci(y, score, roc_auc_score, n_boot=200)
    assert low < est < high


def test_bootstrap_works_for_regression():
    y = np.arange(50.0)
    assert bootstrap_ci(y, y + 1, mean_absolute_error, n_boot=50) == pytest.approx((1, 1, 1))


def test_expected_cost_counts_each_error_once():
    y, p = [1, 1, 0, 0], [0.9, 0.2, 0.8, 0.1]
    assert expected_cost(y, p, 0.5, cost_fp=1, cost_fn=10) == 11


def test_costlier_misses_lower_the_threshold():
    rng = np.random.default_rng(1)
    y = rng.integers(0, 2, 2000)
    p = np.clip(0.5 * y + rng.uniform(0, 0.5, 2000), 0, 1) * 0.8 + rng.uniform(0, 0.2, 2000)
    assert best_threshold(y, p, 1, 50) <= best_threshold(y, p, 50, 1)


def test_targeting_table_with_a_perfect_ranking():
    y = np.r_[np.ones(10), np.zeros(90)]
    t = targeting_table(y, y, shares=(0.1, 1.0))
    assert t.loc[0, ["precision", "recall", "lift"]].tolist() == [1, 1, 10]
    assert t.loc[1, "lift"] == 1


def test_conformal_margin_reaches_target_coverage():
    rng = np.random.default_rng(2)
    cal, new = rng.normal(size=4000), rng.normal(size=4000)
    low, high = np.full(4000, -1.0), np.full(4000, 1.0)  # covers about 68%
    m = conformal_margin(cal, low, high, alpha=0.1)
    assert ((new > -1 - m) & (new < 1 + m)).mean() == pytest.approx(0.9, abs=0.02)
