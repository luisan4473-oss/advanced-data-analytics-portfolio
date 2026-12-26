import numpy as np
import pandas as pd
import pytest

from adaport.churn import (
    churn_reduction,
    load_cell2cell,
    max_offer_cost,
    saved_curve,
    to_real_rate,
)


def test_real_rate_keeps_the_order_and_recovers_the_average():
    assert to_real_rate(0.3, 0.3, 0.02) == pytest.approx(0.02)
    out = to_real_rate([0.1, 0.5, 0.9], 0.3, 0.02)
    assert (np.diff(out) > 0).all()
    assert to_real_rate(0.4, 0.3, 0.3) == pytest.approx(0.4)


def test_offer_breaks_even_at_its_maximum_cost():
    # 5% leave, one in five of them is saved and each is worth 600: 1% of 600
    assert max_offer_cost(0.05, 0.2, 600) == pytest.approx(6)


def test_churn_reduction_matches_a_published_newcombe_example():
    # Newcombe (1998), case a: 56/70 against 48/80 gives 0.2 (0.0524 to 0.3339)
    y = np.r_[np.ones(56), np.zeros(14), np.ones(48), np.zeros(32)]
    offer = np.r_[np.zeros(70), np.ones(80)]
    diff, low, high = churn_reduction(y, offer)
    assert (diff, low, high) == pytest.approx((0.2, 0.0524, 0.3339), abs=1e-4)


def test_saved_curve_finds_the_customers_who_respond():
    rng = np.random.default_rng(0)
    responds = rng.random(40_000) < 0.5
    offer = rng.random(40_000) < 0.5
    y = rng.random(40_000) < np.where(responds & offer, 0.1, 0.3)
    half, everyone = saved_curve(y, offer, responds, [0.5, 1])
    assert half == pytest.approx(100, abs=10)
    assert everyone == pytest.approx(100, abs=10)
    assert saved_curve(y, offer, ~responds, [0.5])[0] == pytest.approx(0, abs=10)


def test_loader_flags_renewed_handsets(tmp_path):
    pd.DataFrame(
        {
            "Churn": ["Yes", "No", "No"],
            "MonthsInService": [20, 20, 7],
            "CurrentEquipmentDays": [600, 100, -5],
            "MonthlyRevenue": [50, 60, 70],
            "HandsetPrice": ["Unknown", "30", "150"],
            "CreditRating": ["1-Highest", "5-Low", "2-High"],
        }
    ).to_csv(tmp_path / "c.csv", index=False)
    d = load_cell2cell(tmp_path / "c.csv")
    assert d.churned.tolist() == [1, 0, 0]
    assert d.renewed.tolist() == [0, 1, 1]
    assert d.CurrentEquipmentDays.min() == 0
    assert np.isnan(d.HandsetPrice[0])
