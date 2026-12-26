import numpy as np
import pandas as pd
import pytest

from adaport.payables import backtest, budget_with_reserve, monthly_total, open_invoices, wape


@pytest.fixture
def payments():
    df = pd.DataFrame(
        {
            "payment_date": pd.to_datetime(
                ["2024-01-20", "2024-02-10", "2024-02-20", "2024-04-05"]
            ),
            "inv_date": pd.to_datetime(["2024-01-02", "2024-01-10", "2024-02-05", "2024-01-30"]),
            "amount": [10.0, 20.0, 40.0, 80.0],
        }
    )
    df["month"] = df.payment_date.dt.to_period("M")
    return df


def test_months_without_payments_are_zero(payments):
    assert monthly_total(payments).tolist() == [10, 60, 0, 80]


def test_open_invoices_use_only_what_was_known(payments):
    months = pd.period_range("2024-02", "2024-04", freq="M")
    # on February 1: the invoices of January 10 and January 30, not the one of February 5
    assert open_invoices(payments, months).tolist() == [100, 80, 80]
    assert open_invoices(payments, months, min_age=15).tolist() == [20, 80, 80]


def test_backtest_never_shows_the_future():
    actual = pd.Series(np.arange(1.0, 25), index=pd.period_range("2023-01", periods=24, freq="M"))

    def last(past, month):
        assert past.index.max() == month - 1
        return past.iloc[-1]

    forecast = backtest(actual, last, "2024-01")
    assert (actual[forecast.index] - forecast == 1).all()
    assert wape(actual, forecast) == pytest.approx(12 / actual["2024-01":].sum())


def test_reserve_covers_about_the_requested_share():
    rng = np.random.default_rng(0)
    index = pd.period_range("1950-01", periods=900, freq="M")
    actual = pd.Series(rng.lognormal(0, 0.2, 900), index=index)
    budget = budget_with_reserve(actual, pd.Series(1.0, index=index), 0.8, window=100)
    assert (actual[budget.index] <= budget).mean() == pytest.approx(0.8, abs=0.04)
