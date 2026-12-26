"""Load and clean the four datasets.

Every loader checks the columns it needs, so a wrong or outdated file fails here
with a clear message instead of producing silently wrong results later.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"


def _read(path: Path, required: set[str]) -> pd.DataFrame:
    if not Path(path).exists():
        raise FileNotFoundError(f"{path} not found. See data/README.md for how to get the files.")
    df = pd.read_csv(path)
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"{Path(path).name} is missing columns: {sorted(missing)}")
    return df


def load_hr(path: Path = RAW_DIR / "HR_capstone_dataset.csv") -> pd.DataFrame:
    """HR survey with consistent snake_case names. Duplicates are kept on purpose."""
    df = _read(path, {"satisfaction_level", "average_montly_hours", "time_spend_company", "left"})
    return df.rename(
        columns={
            "satisfaction_level": "satisfaction",
            "last_evaluation": "evaluation",
            "number_project": "projects",
            "average_montly_hours": "monthly_hours",
            "time_spend_company": "tenure_years",
            "Work_accident": "work_accident",
            "promotion_last_5years": "promoted_last_5y",
            "Department": "department",
        }
    )


def load_waze(path: Path = RAW_DIR / "waze_dataset.csv") -> pd.DataFrame:
    """Waze users with a nullable `churned` flag (missing when the label is missing)."""
    df = _read(path, {"label", "activity_days", "driving_days", "device"})
    df["churned"] = df["label"].map({"churned": 1.0, "retained": 0.0})
    df["is_iphone"] = (df["device"] == "iPhone").astype(int)
    return df.drop(columns=["ID", "label", "device"])


def load_tiktok(path: Path = RAW_DIR / "tiktok_dataset.csv") -> pd.DataFrame:
    """Labelled TikTok videos. The 298 rows with no label also have no text or metrics."""
    df = _read(path, {"claim_status", "video_transcription_text", "video_view_count"})
    df = df.dropna().reset_index(drop=True)
    df["is_claim"] = (df["claim_status"] == "claim").astype(int)
    return df.rename(columns={"video_transcription_text": "text"}).drop(columns="#")


def load_taxi(path: Path = RAW_DIR / "2017_Yellow_Taxi_Trip_Data.csv") -> pd.DataFrame:
    """Raw 2017 trips with parsed timestamps, duration and an origin-destination key."""
    df = _read(path, {"tpep_pickup_datetime", "PULocationID", "DOLocationID", "fare_amount"})
    df = df.rename(
        columns={
            "tpep_pickup_datetime": "pickup_at",
            "tpep_dropoff_datetime": "dropoff_at",
            "PULocationID": "pu_zone",
            "DOLocationID": "do_zone",
        }
    ).drop(columns="Unnamed: 0", errors="ignore")
    for col in ("pickup_at", "dropoff_at"):
        df[col] = pd.to_datetime(df[col], format="%m/%d/%Y %I:%M:%S %p")
    df["duration_min"] = (df["dropoff_at"] - df["pickup_at"]).dt.total_seconds() / 60
    df["od_pair"] = df["pu_zone"].astype(str) + "_" + df["do_zone"].astype(str)
    return df


def clean_taxi(df: pd.DataFrame) -> pd.DataFrame:
    """Drop records that cannot be a completed, metered trip.

    Rules: positive fare below $200, positive distance, and 1 to 180 minutes long.
    """
    ok = (
        df["fare_amount"].between(0, 200, inclusive="neither")
        & (df["trip_distance"] > 0)
        & df["duration_min"].between(1, 180)
    )
    return df[ok].reset_index(drop=True)


def split_framing(text: pd.Series) -> pd.DataFrame:
    """Split "someone read online that X" into framing ("someone read online") and content (X).

    Rows without the word "that" get missing values in both columns.
    """
    parts = text.str.lower().str.split(r"\bthat\b", n=1, regex=True)
    has_both = parts.str.len() == 2
    out = pd.DataFrame(
        {
            "framing": parts.str[0].str.replace(r"\s+", " ", regex=True).str.strip(),
            "content": parts.str[1].str.replace(r"\s+", " ", regex=True).str.strip(),
        }
    )
    return out.where(has_both, np.nan)
