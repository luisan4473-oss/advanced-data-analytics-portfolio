"""Supplier payments: monthly totals, invoices still open, and one-step-ahead budgets."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge

from adaport.data import RAW_DIR


def load_payments(path: Path = RAW_DIR / "montgomery_hhs_payments.csv") -> pd.DataFrame:
    """Payments by payment date, invoice date and category. Amounts in dollars."""
    if not Path(path).exists():
        raise FileNotFoundError(f"{path} not found. Run: python scripts/download_payments.py")
    df = pd.read_csv(path, parse_dates=["payment_date", "inv_date"])
    df["month"] = df["payment_date"].dt.to_period("M")
    return df


def monthly_total(payments: pd.DataFrame) -> pd.Series:
    """Paid per month, with zero in months without payments."""
    total = payments.groupby("month")["amount"].sum()
    return total.reindex(
        pd.period_range(total.index.min(), total.index.max(), freq="M"), fill_value=0
    )


def open_invoices(payments: pd.DataFrame, months: pd.PeriodIndex, min_age: int = 0) -> pd.Series:
    """Amount already invoiced and not yet paid when each month starts.

    Only invoices dated at least `min_age` days before the month are counted, because an
    invoice needs some days to arrive and be registered.
    """
    out = {}
    for month in months:
        start = month.start_time
        known = payments["inv_date"] < start - pd.Timedelta(days=min_age)
        out[month] = payments.loc[known & (payments["payment_date"] >= start), "amount"].sum()
    return pd.Series(out, dtype=float)


def backtest(actual: pd.Series, method: Callable, start: str) -> pd.Series:
    """Forecast every month from `start` using only the months before it.

    `method(past, month)` receives the history up to the previous month.
    """
    months = actual.index[actual.index >= pd.Period(start, "M")]
    return pd.Series({m: method(actual[actual.index < m], m) for m in months}, dtype=float)


def wape(actual: pd.Series, forecast: pd.Series) -> float:
    """Total absolute error as a share of the total paid."""
    return float((actual[forecast.index] - forecast).abs().sum() / actual[forecast.index].sum())


def budget_with_reserve(
    actual: pd.Series, forecast: pd.Series, level: float, window: int = 36, min_history: int = 24
) -> pd.Series:
    """Budget that should cover `level` of the months, learned from past forecast errors only."""
    ratio = actual[forecast.index] / forecast
    budget = {}
    for i in range(min_history, len(forecast)):
        past = ratio.iloc[max(0, i - window) : i]
        budget[forecast.index[i]] = forecast.iloc[i] * np.quantile(past, level, method="higher")
    return pd.Series(budget, dtype=float)


def season_index(past: pd.Series, shrink: float = 0.5) -> pd.Series:
    """Usual log distance of each calendar month from the average of the 12 months before it."""
    distance = np.log(past / past.rolling(12).mean().shift(1)).dropna()
    by_month = distance.groupby(distance.index.month).mean().reindex(range(1, 13), fill_value=0)
    return shrink * (by_month - by_month.mean())


def regression_method(extra: pd.Series | None = None, penalty: float = 1.0) -> Callable:
    """History, season and last months combined in a ridge regression, fitted on the past only.

    `extra` is an amount known when the month starts, such as open invoices.
    """

    def describe(past: pd.Series, month: pd.Period) -> tuple[float, list[float]]:
        year = past.iloc[-12:].mean()
        season = season_index(past, shrink=1)[month.month] if len(past) >= 36 else 0.0
        x = [np.log(past.iloc[-3:].mean() / year), np.log(past.iloc[-1] / year), season]
        if extra is not None:
            x.append(np.log(extra[month] / year))
        return year, x

    def method(past: pd.Series, month: pd.Period) -> float:
        rows, target = [], []
        for m in past.index[36:]:
            level, x = describe(past[past.index < m], m)
            rows.append(x)
            target.append(np.log(past[m] / level))
        model = Ridge(alpha=penalty).fit(rows, target)
        level, x = describe(past, month)
        return level * np.exp(model.predict([x])[0])

    return method
