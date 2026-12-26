"""New vehicles in Ecuador (SRI open data): cleaning, and tests of sales seasons."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from adaport.data import RAW_DIR

YEARS = range(2018, 2027)
COLUMNS = (
    "category vehicle_id transaction brand model country model_year vehicle_class subclass weight "
    "value processed service engine fuel bought canton"
).split()
PERSON = 19  # position of the owner type, which exists from 2021
MONTHS = "ene feb mar abr may jun jul ago sep oct nov dic".split()
MONTH_NUMBER = {name: str(i) for i, name in enumerate(MONTHS, start=1)} | {
    "jan": "1",
    "apr": "4",
    "aug": "8",
    "sept": "9",
    "dec": "12",
}
REGIONS = {"1": "Coast", "2": "Highlands", "3": "Amazon"}


def parse_dates(text: pd.Series) -> pd.Series:
    """Day-first dates in the formats SRI has used: 28/12/2018 21:50, 27-Nov-20, 2-dic-21."""
    parts = text.str.split(" ").str[0].str.lower().str.split(r"[-/]", regex=True, expand=True)
    day, month, year = parts[0], parts[1].replace(MONTH_NUMBER), pd.to_numeric(parts[2])
    year = year.where(year > 99, 2000 + year)
    dates = pd.DataFrame({"year": year, "month": pd.to_numeric(month), "day": pd.to_numeric(day)})
    return pd.to_datetime(dates, errors="coerce")


def read_sri(source, year: int, encoding: str) -> pd.DataFrame:
    """Read one yearly file. Column names change between years but positions do not."""
    positions = [*range(len(COLUMNS)), *([PERSON] if year >= 2021 else [])]
    df = pd.read_csv(
        source, sep=";", header=None, skiprows=1, usecols=positions, dtype=str, encoding=encoding
    )
    df = df.set_axis([*COLUMNS, *(["owner"] if year >= 2021 else [])], axis=1)
    df["value"] = pd.to_numeric(df["value"].str.replace(",", "."))
    df["bought"] = parse_dates(df["bought"])
    df["processed"] = parse_dates(df["processed"])
    # until 2025 the canton is a code whose first digit is the region
    df["region"] = df["canton"].str[0].map(REGIONS)
    df["company"] = df["owner"].ne("NATURAL") if "owner" in df else np.nan
    return df


def private_cars(df: pd.DataFrame, min_value: float = 10_000) -> pd.DataFrame:
    """Cars, SUVs and pickups for private use above `min_value`, one row per vehicle."""
    keep = (
        df["vehicle_class"].isin(["JEEP", "AUTOMOVIL", "CAMIONETA"])
        & df["weight"].eq("LIVIANO")
        & df["service"].eq("PAR")
        & df["value"].gt(min_value)
    )
    columns = ["bought", "value", "region", "company", "brand", "fuel"]
    return df[keep].sort_values("processed").drop_duplicates("vehicle_id")[columns]


def load_cars(path: Path = RAW_DIR / "sri_private_cars.csv.gz") -> pd.DataFrame:
    """Clean file written by scripts/download_vehicles.py."""
    if not Path(path).exists():
        raise FileNotFoundError(f"{path} not found. Run: python scripts/download_vehicles.py")
    return pd.read_csv(path, parse_dates=["bought"], dtype={"region": "str", "company": "float"})


def per_day(cars: pd.DataFrame, start: str, end: str) -> pd.Series:
    """Cars bought per calendar day, by month. Comparing days avoids penalizing February."""
    months = pd.period_range(start, end, freq="M")
    counts = cars.groupby(cars["bought"].dt.to_period("M")).size().reindex(months, fill_value=0)
    return counts / months.days_in_month


def season_lifts(
    rate: pd.Series, months: list[int], skip: list[str] = (), width: int = 3
) -> pd.Series:
    """How far each year's season is above the `width` months before and after it.

    Periods in `skip` are never used, neither as season nor as comparison. Years without
    the full season, or with fewer than `width` comparison months, are left out.
    """
    rate = rate.drop(pd.PeriodIndex(list(skip), freq="M"), errors="ignore")
    lifts = {}
    for year in sorted(set(rate.index.year)):
        season = [pd.Period(year=year, month=m, freq="M") for m in months]
        around = [season[0] - k for k in range(1, width + 1)]
        around += [season[-1] + k for k in range(1, width + 1)]
        around = [m for m in around if m in rate.index]
        if all(m in rate.index for m in season) and len(around) >= width + 1:
            lifts[year] = rate[season].mean() / rate[around].mean() - 1
    return pd.Series(lifts, dtype=float)


def mean_interval(x: pd.Series, alpha: float = 0.05) -> dict[str, float]:
    """Mean across years with a Student t interval: few years, so wide intervals."""
    half = stats.t.ppf(1 - alpha / 2, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    p = stats.ttest_1samp(x, 0).pvalue
    return {"lift": x.mean(), "low": x.mean() - half, "high": x.mean() + half, "p": p}
