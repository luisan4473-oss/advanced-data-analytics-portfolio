import numpy as np
import pandas as pd
import pytest

from adaport.data import clean_taxi, load_hr, load_tiktok, load_waze, split_framing


def test_missing_file_points_to_the_data_guide(tmp_path):
    with pytest.raises(FileNotFoundError, match="data/README.md"):
        load_hr(tmp_path / "nope.csv")


def test_wrong_columns_are_rejected(tmp_path):
    path = tmp_path / "wrong.csv"
    pd.DataFrame({"a": [1]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="missing columns"):
        load_hr(path)


def test_waze_keeps_unlabelled_users_as_missing(tmp_path):
    path = tmp_path / "waze.csv"
    pd.DataFrame(
        {
            "ID": [0, 1, 2],
            "label": ["churned", "retained", None],
            "activity_days": [1, 20, 5],
            "driving_days": [0, 15, 4],
            "device": ["iPhone", "Android", "iPhone"],
        }
    ).to_csv(path, index=False)
    df = load_waze(path)
    assert df["churned"].tolist()[:2] == [1.0, 0.0]
    assert np.isnan(df["churned"].iloc[2])
    assert df["is_iphone"].tolist() == [1, 0, 1]


def test_tiktok_drops_unlabelled_rows(tmp_path):
    path = tmp_path / "tiktok.csv"
    pd.DataFrame(
        {
            "#": [1, 2, 3],
            "claim_status": ["claim", "opinion", None],
            "video_transcription_text": ["a", "b", None],
            "video_view_count": [10.0, 20.0, None],
        }
    ).to_csv(path, index=False)
    assert load_tiktok(path)["is_claim"].tolist() == [1, 0]


def test_clean_taxi_removes_impossible_trips():
    df = pd.DataFrame(
        {
            "fare_amount": [10, -5, 0, 999, 10, 10, 10],
            "trip_distance": [2, 2, 2, 2, 0, 2, 2],
            "duration_min": [12, 12, 12, 12, 12, 0.5, 1400],
        }
    )
    assert len(clean_taxi(df)) == 1


def test_split_framing_uses_only_the_first_that():
    out = split_framing(pd.Series(["Someone  read that cats know that dogs bark", "no split here"]))
    assert out.loc[0].tolist() == ["someone read", "cats know that dogs bark"]
    assert out.loc[1].isna().all()
