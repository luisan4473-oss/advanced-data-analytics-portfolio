"""Replay the last six months of project 10 day by day for the KPI page in docs/kpi/."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from adaport.campaigns import GOALS, KEYS, SEGMENTS, replay, simulate

OUT = Path(__file__).resolve().parents[1] / "docs" / "kpi" / "data.json"
FIELDS = ["month_to_date", "projection", "run_rate", "real", "usual_gain", "conversions"]


def main() -> None:
    plan, rows = simulate()
    months = pd.period_range("2024-09", "2026-06", freq="M")
    past = replay(plan, rows, months, range(1, 32))
    views = []
    for keys in ([], ["segment"], ["goal"], KEYS):
        view = past.groupby(["month", "day", *keys])[FIELDS].sum().reset_index()
        for missing in set(KEYS) - set(keys):
            view[missing] = "All"
        view["ratio"] = view["real"] / view["projection"]
        # intervals use only the months that had already finished
        for month in months[-6:]:
            now = view[view["month"] == month].copy()
            before = view[view["month"] < month].groupby("day")["ratio"]
            now["low"] = now["projection"] * now["day"].map(before.quantile(0.1))
            now["high"] = now["projection"] * now["day"].map(before.quantile(0.9))
            now[["low", "high"]] = now[["low", "high"]].clip(lower=now["month_to_date"], axis=0)
            views.append(now)
    table = pd.concat(views)
    inside = table["real"].between(table["low"], table["high"])[table["day"].isin([5, 10, 15, 20])]
    print(
        f"{len(table):,} rows. The 80% range contained the real end in {inside.mean():.0%} of cases"
    )
    data = {}
    columns = ["month_to_date", "projection", "low", "high", "run_rate", "conversions"]
    for (month, segment, goal), g in table.sort_values("day").groupby(["month", *KEYS]):
        data.setdefault(str(month), {})[f"{segment}|{goal}"] = {
            "real": round(g["real"].iloc[0]),
            "usual": round(g["usual_gain"].iloc[0]),
            "days": np.rint(g[columns]).astype(int).to_numpy().tolist(),
        }
    out = {"segments": SEGMENTS, "goals": GOALS, "months": data}
    OUT.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Saved {OUT} ({OUT.stat().st_size / 1e3:.0f} KB)")


if __name__ == "__main__":
    main()
