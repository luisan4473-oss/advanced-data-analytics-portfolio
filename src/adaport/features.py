"""Feature builders that only learn from training data."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.model_selection import KFold


class RouteEncoder(BaseEstimator, TransformerMixin):
    """Historical average distance and duration of each taxi route, without leakage.

    `fit_transform` encodes each training trip out of fold, so a trip never
    contributes to its own feature. `transform` encodes new trips with averages
    from the full training set.

    Rare and unseen routes fall back to an additive estimate from their pickup and
    drop-off zones. `smoothing` is the number of trips at which the route's own
    average and that fallback get equal weight.
    `n_backfit` is how many times the two zone effects are refined against each other.
    """

    def __init__(
        self,
        targets=("trip_distance", "duration_min"),
        smoothing=0.1,
        n_backfit=5,
        n_splits=5,
        seed=0,
    ):
        self.targets = targets
        self.smoothing = smoothing
        self.n_backfit = n_backfit
        self.n_splits = n_splits
        self.seed = seed

    def _shrunk_mean(self, values: pd.Series, keys: pd.Series) -> pd.Series:
        g = values.groupby(keys).agg(["sum", "size"])
        return g["sum"] / (g["size"] + self.smoothing)

    def _learn(self, X: pd.DataFrame) -> dict:
        tables = {}
        for t in self.targets:
            mean = X[t].mean()
            pu = do = pd.Series(dtype=float)
            # Backfitting: each zone effect is learned after removing the other one.
            for _ in range(self.n_backfit):
                rest = X[t] - mean - X["do_zone"].map(do).fillna(0.0).astype(float)
                pu = self._shrunk_mean(rest, X["pu_zone"])
                rest = X[t] - mean - X["pu_zone"].map(pu).astype(float)
                do = self._shrunk_mean(rest, X["do_zone"])
            tables[t] = {"mean": mean, "pu": pu, "do": do}
            residual = X[t] - self._fallback(X, tables[t])
            tables[t]["route"] = self._shrunk_mean(residual, X["od_pair"])
        return tables

    @staticmethod
    def _fallback(X: pd.DataFrame, table: dict) -> pd.Series:
        pu = X["pu_zone"].map(table["pu"]).fillna(0.0)
        do = X["do_zone"].map(table["do"]).fillna(0.0)
        return table["mean"] + pu + do

    def _apply(self, X: pd.DataFrame, tables: dict) -> pd.DataFrame:
        out = {}
        for t in self.targets:
            route = X["od_pair"].map(tables[t]["route"]).fillna(0.0)
            out[f"route_{t}"] = self._fallback(X, tables[t]) + route
        return pd.DataFrame(out, index=X.index)

    def fit(self, X: pd.DataFrame, y=None):
        self.tables_ = self._learn(X)
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        return self._apply(X, self.tables_)

    def fit_transform(self, X: pd.DataFrame, y=None, **_) -> pd.DataFrame:
        self.fit(X)
        folds = KFold(self.n_splits, shuffle=True, random_state=self.seed).split(X)
        parts = [self._apply(X.iloc[te], self._learn(X.iloc[tr])) for tr, te in folds]
        return pd.concat(parts).loc[X.index]


def pickup_time_features(pickup_at: pd.Series) -> pd.DataFrame:
    """Calendar features known the moment the passenger gets in."""
    hour = pickup_at.dt.hour + pickup_at.dt.minute / 60
    return pd.DataFrame(
        {
            "hour_sin": np.sin(2 * np.pi * hour / 24),
            "hour_cos": np.cos(2 * np.pi * hour / 24),
            "weekday": pickup_at.dt.day_of_week,
            "is_weekend": (pickup_at.dt.day_of_week >= 5).astype(int),
        },
        index=pickup_at.index,
    )


def hr_risk_group(d: pd.DataFrame) -> pd.Series:
    """Rounded version of the three high-risk branches of the retention decision tree."""
    disengaged = (d.satisfaction <= 0.47) & (d.projects <= 2) & d.evaluation.between(0.45, 0.57)
    burned_out = (d.satisfaction <= 0.11) & (d.projects >= 3)
    high_performers = (
        (d.satisfaction > 0.7)
        & (d.tenure_years >= 5)
        & (d.evaluation > 0.8)
        & (d.monthly_hours > 215)
    )
    return pd.Series(
        np.select(
            [disengaged, burned_out, high_performers],
            ["Disengaged", "Burned out", "High performers"],
            "Everyone else",
        ),
        index=d.index,
    )


def matches_tip_button(d: pd.DataFrame, percent: float) -> pd.Series:
    """True when a card tip is exactly what a "`percent`% tip" button would charge.

    Both meter vendors apply the percentage to the whole bill (fare, surcharges, taxes
    and tolls). Vendor 1 then rounds down to 5 cents and vendor 2 rounds to the cent.
    Everything is computed in cents to avoid floating-point surprises.
    """
    parts = ["fare_amount", "extra", "mta_tax", "improvement_surcharge", "tolls_amount"]
    bill = (d[parts].sum(axis=1) * 100).round()
    tip = (d["tip_amount"] * 100).round()
    exact = (bill * percent / 100).round(4)
    vendor_1 = tip == (exact // 5) * 5
    vendor_2 = (tip - exact).abs() <= 0.5
    return vendor_1.where(d["VendorID"] == 1, vendor_2) & (tip > 0)
