"""ENEMDU, Ecuador's national employment survey: loading, sampling errors and the income account."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from adaport.data import RAW_DIR

PROVINCES = dict(
    enumerate(
        "Azuay,Bolívar,Cañar,Carchi,Cotopaxi,Chimborazo,El Oro,Esmeraldas,Guayas,Imbabura,Loja,"
        "Los Ríos,Manabí,Morona Santiago,Napo,Pastaza,Pichincha,Tungurahua,Zamora Chinchipe,"
        "Galápagos,Sucumbíos,Orellana,Santo Domingo,Santa Elena".split(","),
        start=1,
    )
)
CODES = {
    "p02": "sex",
    "p03": "age",
    "p04": "relationship",
    "p06": "marital_status",
    "p10a": "education",
    "p15": "ethnicity",
    "p42": "job_type",
    "p51a": "hours_main",
    "p51b": "hours_second",
    "p51c": "hours_other",
    "area": "area",
    "prov": "province",
    "condact": "activity",
    "empleo": "employed",
    "secemp": "sector",
    "grupo1": "occupation",
    "rama1": "industry",
    "ingrl": "labor_income",
    "fexp": "weight",
}
IDS = {"upm": "upm", "estrato": "stratum", "id_hogar": "household"}
NOT_REPORTED = 999_999
WEEKS_PER_MONTH = 52 / 12
STEPS = ["employed", "earning", "hours", "hourly"]


def load_enemdu(path: Path = RAW_DIR / "BDDenemdu_personas_2025_anual.csv") -> pd.DataFrame:
    """One row per person, with readable names. Monthly income in dollars, weekly hours.

    `income` is 0 for people without labor income, including business owners who spent
    more than they earned (code -1). It is missing for those who did not report it.
    """
    if not Path(path).exists():
        raise FileNotFoundError(f"{path} not found. Run: python scripts/download_enemdu.py")
    names = CODES | IDS
    df = pd.read_csv(path, sep=";", usecols=list(names), dtype=str, encoding="utf-8-sig")
    df = df.rename(columns=names)
    for col in CODES.values():
        df[col] = pd.to_numeric(df[col].str.strip().str.replace(",", "."))
    df["employed"] = df["employed"].eq(1).astype(int)
    df["woman"] = df["sex"].eq(2).astype(int)
    df["income"] = df["labor_income"].fillna(0).clip(lower=0)
    df.loc[df["labor_income"] == NOT_REPORTED, "income"] = np.nan
    df["earning"] = (df["income"] > 0).astype(int)
    df["hours"] = df[["hours_main", "hours_second", "hours_other"]].sum(axis=1)
    youngest = df[df["relationship"] == 3].groupby("household")["age"].min()
    df["youngest_child"] = df["household"].map(youngest)
    return df


def bootstrap_weights(df: pd.DataFrame, n_boot: int = 300, seed: int = 0) -> pd.DataFrame:
    """Replicate multipliers per sampling unit (Rao-Wu bootstrap for stratified clusters).

    In each stratum with m units, m - 1 are drawn with replacement and rescaled by
    m / (m - 1). This respects that neighbors in the same unit resemble each other.
    """
    rng = np.random.default_rng(seed)
    units = df[["stratum", "upm"]].drop_duplicates().sort_values(["stratum", "upm"])
    parts = []
    for _, group in units.groupby("stratum"):
        m = len(group)
        draws = rng.multinomial(m - 1, np.full(m, 1 / m), size=n_boot).T
        parts.append(pd.DataFrame(draws * m / (m - 1), index=group["upm"]))
    return pd.concat(parts)


def account_totals(df: pd.DataFrame) -> pd.DataFrame:
    """Weighted totals per sampling unit: all that is needed to build the account."""
    w = df["weight"]
    totals = pd.DataFrame(
        {
            "adults": w,
            "employed": w * df["employed"],
            "earning": w * df["earning"],
            "hours": w * df["hours"] * df["earning"],
            "income": w * df["income"],
        }
    )
    return totals.groupby(df["upm"]).sum()


def income_account(t: pd.Series | pd.DataFrame):
    """Split income per adult into four factors whose product is exactly that income.

    income per adult = share employed x share of them earning x hours x hourly income
    """
    return {
        "per_adult": t["income"] / t["adults"],
        "employed": t["employed"] / t["adults"],
        "earning": t["earning"] / t["employed"],
        "hours": t["hours"] / t["earning"],
        "hourly": t["income"] / t["hours"] / WEEKS_PER_MONTH,
    }


def compare_sexes(df: pd.DataFrame, weights: pd.DataFrame) -> pd.DataFrame:
    """Income account for men and women, their ratio and its 95% bootstrap interval.

    `contribution` is the share of the total (log) gap that each factor accounts for.
    """
    point, boot = {}, {}
    for name, value in {"men": 0, "women": 1}.items():
        totals = account_totals(df[df["woman"] == value])
        point[name] = pd.Series(income_account(totals.sum()))
        # rows: replicates, columns: totals
        replicated = weights.reindex(totals.index).T.to_numpy() @ totals.to_numpy()
        boot[name] = pd.DataFrame(income_account(pd.DataFrame(replicated, columns=totals.columns)))
    out = pd.DataFrame(point)
    out["ratio"] = out["women"] / out["men"]
    ratios = boot["women"] / boot["men"]
    out["low"], out["high"] = ratios.quantile(0.025), ratios.quantile(0.975)
    out["contribution"] = np.log(out["ratio"]) / np.log(out.loc["per_adult", "ratio"])
    return out


def weighted_quantile(values, weights, q) -> np.ndarray:
    """Smallest value at which the cumulative weight reaches each share in `q`."""
    values, weights = np.asarray(values, float), np.asarray(weights, float)
    order = np.argsort(values, kind="stable")
    cumulative = np.cumsum(weights[order])
    position = np.searchsorted(cumulative, np.asarray(q) * cumulative[-1])
    return values[order][np.minimum(position, len(values) - 1)]
