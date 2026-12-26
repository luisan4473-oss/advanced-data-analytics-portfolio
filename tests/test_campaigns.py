import numpy as np
import pandas as pd
import pytest

from adaport.campaigns import (
    GOALS,
    KEYS,
    SEGMENTS,
    day_weights,
    delay_shares,
    project_campaign,
    run_rate,
    simulate,
)


@pytest.fixture(scope="module")
def company():
    return simulate(months=5, seed=1)


def test_shares_add_to_one():
    assert day_weights(pd.Period("2025-02", "M")).sum() == pytest.approx(1)
    assert delay_shares(3).sum() == pytest.approx(1)
    assert run_rate(100, 10, pd.Period("2025-06", "M")) == 300


def test_simulator_is_complete_and_repeatable(company):
    plan, rows = company
    assert len(plan) == 5 * len(SEGMENTS) * len(GOALS)
    assert (rows.day >= rows.contact_day).all()
    again = simulate(months=5, seed=1)[1]
    pd.testing.assert_frame_equal(rows, again)


def split(company, day):
    plan, rows = company
    month = pd.Period("2023-11", "M")
    one = rows[(rows.segment == "Postpaid") & (rows.goal == "Upgrade")]
    p = plan[(plan.month == month) & (plan.segment == "Postpaid") & (plan.goal == "Upgrade")]
    start = month.start_time
    limit = start + pd.Timedelta(days=day - 1)
    known = one[(one.day <= limit)]
    history = known[(known.contact_day < start) & (known.contact_day >= "2023-08-01")]
    current = known[known.day >= start]
    real = one[(one.day >= start) & (one.day <= month.end_time)].gain.sum()
    return history, current, p.contacts.iloc[0], month, real


def test_projection_on_the_last_day_is_the_real_total(company):
    history, current, planned, month, real = split(company, 30)
    out = project_campaign(history, current, planned, month, 30)
    assert out["projection"] == pytest.approx(real)


def test_projection_is_reasonable_at_mid_month(company):
    history, current, planned, month, real = split(company, 15)
    out = project_campaign(history, current, planned, month, 15)
    assert out["projection"] == pytest.approx(real, rel=0.25)
    assert out["projection"] > out["month_to_date"]


def test_little_evidence_stays_close_to_the_usual_rate(company):
    history, current, planned, month, _ = split(company, 1)
    out = project_campaign(history, current, planned, month, 1, trust=1e9)
    assert out["rate"] == pytest.approx(out["usual_rate"], rel=1e-3)
    assert np.isfinite(out["projection"])
    assert set(KEYS) == {"segment", "goal"}
