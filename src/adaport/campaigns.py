"""Month-to-date projection of campaign gains, with a simulator to test it.

The simulated company is invented. Its rules are known, so a projection can be compared with
the real end of each month, something that no public dataset allows at this level of detail.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

SEGMENTS = ["Prepaid", "Postpaid", "Family plan", "Small business"]
GOALS = ["Acquisition", "Maintenance", "Upgrade", "Retention"]
KEYS = ["segment", "goal"]
MAX_DELAY = 20
# monthly contacts, conversion rate, dollars per conversion and mean days until it is registered
_SEGMENT = {
    "Prepaid": (60_000, 0.8, 9),
    "Postpaid": (30_000, 1.0, 24),
    "Family plan": (14_000, 1.2, 46),
    "Small business": (6_000, 1.1, 85),
}
_GOAL = {
    "Acquisition": (1.0, 0.020, 1.3, 5.0),
    "Maintenance": (1.4, 0.060, 0.4, 1.0),
    "Upgrade": (0.6, 0.035, 1.6, 3.0),
    "Retention": (0.4, 0.110, 1.0, 1.5),
}


def day_weights(month: pd.Period) -> np.ndarray:
    """Planned share of the month's contacts on each day: few on weekends, a push at the end."""
    days = pd.date_range(month.start_time, periods=month.days_in_month)
    weight = np.select([days.day_of_week == 6, days.day_of_week == 5], [0.15, 0.5], 1.0)
    weight = weight * np.where(days.day > month.days_in_month - 5, 1.5, 1.0)
    return weight / weight.sum()


def simulate(start: str = "2023-07", months: int = 36, seed: int = 7) -> tuple:
    """Return the monthly plan and one row per contact day and registration day.

    Each month every campaign performs better or worse than usual, performance drifts inside
    the month, the plan is not followed exactly, and conversions take days to be registered.
    """
    rng = np.random.default_rng(seed)
    plan, rows = [], []
    level = {}
    for month in pd.period_range(start, periods=months, freq="M"):
        weights = day_weights(month)
        n_days = month.days_in_month
        season = {11: 1.15, 12: 1.25, 1: 0.85}.get(month.month, 1.0)
        for segment, (size, ease, price) in _SEGMENT.items():
            for goal, (share, rate, worth, delay) in _GOAL.items():
                key = (segment, goal)
                # performance of the campaign: remembers last month and changes
                level[key] = 0.6 * level.get(key, 0) + rng.normal(0, 0.18)
                contacts_plan = size * share * season * rng.uniform(0.85, 1.15)
                plan.append((month, segment, goal, contacts_plan))
                followed = rng.normal(1, 0.06)
                contacts = rng.poisson(
                    contacts_plan * followed * weights * rng.gamma(40, 1 / 40, n_days)
                )
                drift = np.cumsum(rng.normal(0, 0.025, n_days))
                daily_rate = rate * ease * np.exp(level[key] + drift)
                won = rng.binomial(contacts, np.clip(daily_rate, 0, 0.9))
                waits = delay_shares(delay)
                value = price * worth * rng.normal(1, 0.05)
                for day in range(n_days):
                    contact_day = month.start_time + pd.Timedelta(days=day)
                    split = rng.multinomial(won[day], waits)
                    for wait, count in enumerate(split):
                        if count or wait == 0:
                            rows.append(
                                (
                                    segment,
                                    goal,
                                    contact_day,
                                    contact_day + pd.Timedelta(days=wait),
                                    contacts[day] if wait == 0 else 0,
                                    count,
                                    count * value * rng.gamma(400, 1 / 400),
                                )
                            )
    plan = pd.DataFrame(plan, columns=["month", *KEYS, "contacts"])
    columns = [*KEYS, "contact_day", "day", "contacts", "conversions", "gain"]
    return plan, pd.DataFrame(rows, columns=columns)


def delay_shares(mean: float) -> np.ndarray:
    """Share of conversions registered 0, 1, 2... days after the contact."""
    stay = mean / (1 + mean)
    shares = stay ** np.arange(MAX_DELAY + 1)
    return shares / shares.sum()


def run_rate(month_to_date: float, day: int, month: pd.Period) -> float:
    """The usual shortcut: gain so far, divided by the days passed, times the days of the month."""
    return month_to_date / day * month.days_in_month


def project_campaign(
    history: pd.DataFrame,
    current: pd.DataFrame,
    planned: float,
    month: pd.Period,
    day: int,
    trust: float = 300,
) -> dict[str, float]:
    """Project one campaign to the end of the month with what is known at the end of `day`.

    history: rows of the three previous months. current: rows of this month registered so far.
    The conversion rate of this month is averaged with the usual one, which weighs as much as
    `trust` contacts. So a few early days cannot swing the projection.
    """
    today = month.start_time + pd.Timedelta(days=day - 1)
    history = history[history["day"] < month.start_time]
    waits = (history["day"] - history["contact_day"]).dt.days
    # recent contacts are still maturing: measure delays with contacts that had time to finish
    done = history["contact_day"] < month.start_time - pd.Timedelta(days=MAX_DELAY)
    finished = history["conversions"].where(done, 0)
    by_wait = finished.groupby(waits).sum().reindex(range(MAX_DELAY + 1), fill_value=0)
    registered = (by_wait.cumsum() / by_wait.sum()).to_numpy()

    def chance_by(contact_days: pd.Series, limit: pd.Timestamp) -> np.ndarray:
        gap = (limit - contact_days).dt.days.to_numpy()
        return np.where(gap < 0, 0, registered[np.clip(gap, 0, MAX_DELAY)])

    end = month.end_time.normalize()
    usual_rate = finished.sum() / history["contacts"].where(done, 0).sum()
    gain_each = history["gain"].sum() / history["conversions"].sum()

    mine = current[current["contact_day"] >= month.start_time]
    known_part = chance_by(mine["contact_day"], today)
    exposure = (mine["contacts"] * known_part).sum()
    rate = (mine["conversions"].sum() + trust * usual_rate) / (exposure + trust)
    if mine["conversions"].sum():
        seen, usual = mine["conversions"].sum(), 200
        gain_each = (mine["gain"].sum() + usual * gain_each) / (seen + usual)

    weights = day_weights(month)
    pace = mine["contacts"].sum() / (planned * weights[:day].sum())
    follow = (day * pace + 10) / (day + 10)
    days = pd.Series(pd.date_range(month.start_time, end))
    coming = planned * follow * weights * (np.arange(len(days)) >= day)
    still = (mine["contacts"] * (chance_by(mine["contact_day"], end) - known_part)).sum()
    still += (coming * chance_by(days, end)).sum()
    # contacts of the previous month whose conversions arrive during this one
    before = history[history["contact_day"] >= month.start_time - pd.Timedelta(days=MAX_DELAY)]
    late = chance_by(before["contact_day"], end) - chance_by(before["contact_day"], today)
    carry = (before["contacts"] * late).sum() * usual_rate

    so_far = current["gain"].sum()
    return {
        "month_to_date": so_far,
        "projection": so_far + (still * rate + carry) * gain_each,
        "rate": rate,
        "usual_rate": usual_rate,
    }


def replay(
    plan: pd.DataFrame, rows: pd.DataFrame, months, days, trust: float = 300
) -> pd.DataFrame:
    """Relive past months: what was projected with the data of each day, and the truth."""
    planned = plan.set_index(["month", *KEYS])["contacts"]
    out = []
    for key, campaign in rows.groupby(KEYS):
        for month in months:
            start, end = month.start_time, month.end_time
            window = campaign[campaign["contact_day"] >= (month - 3).start_time]
            window = window[window["day"] <= end]
            this_month = window["day"] >= start
            real = window.loc[this_month, "gain"].sum()
            for day in days:
                if day > month.days_in_month:
                    continue
                known = window[window["day"] <= start + pd.Timedelta(days=day - 1)]
                current = known[known["day"] >= start]
                history = known[known["contact_day"] < start]
                p = project_campaign(history, current, planned[(month, *key)], month, day, trust)
                out.append(
                    {
                        "month": month,
                        "day": day,
                        **dict(zip(KEYS, key, strict=True)),
                        "real": real,
                        "conversions": current["conversions"].sum(),
                        "usual_gain": history.loc[history["day"] < start, "gain"].sum() / 3,
                        "run_rate": run_rate(p["month_to_date"], day, month),
                        **p,
                    }
                )
    return pd.DataFrame(out)
