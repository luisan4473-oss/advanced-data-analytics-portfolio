import numpy as np
import pandas as pd
import pytest

from adaport.features import RouteEncoder, matches_tip_button, pickup_time_features


@pytest.fixture
def trips():
    rng = np.random.default_rng(0)
    pu, do = rng.integers(1, 6, 500), rng.integers(1, 6, 500)
    return pd.DataFrame(
        {
            "pu_zone": pu,
            "do_zone": do,
            "od_pair": [f"{a}_{b}" for a, b in zip(pu, do, strict=True)],
            "trip_distance": pu * 2.0 + do,
            "duration_min": pu * 5.0 + do * 3,
        },
        index=np.arange(500) * 3,
    )


def test_a_trip_never_sees_its_own_value(trips):
    """Changing one trip must not change that trip's own training feature."""
    changed = trips.copy()
    changed.iloc[7, changed.columns.get_loc("trip_distance")] = 1e6
    before = RouteEncoder().fit_transform(trips)
    after = RouteEncoder().fit_transform(changed)
    assert before.iloc[7].tolist() == pytest.approx(after.iloc[7].tolist())
    assert not np.allclose(before, after)


def test_plain_fit_then_transform_would_leak(trips):
    """The contrast that makes the out-of-fold encoding necessary."""
    changed = trips.copy()
    changed.iloc[7, changed.columns.get_loc("trip_distance")] = 1e6
    before = RouteEncoder().fit(trips).transform(trips)
    after = RouteEncoder().fit(changed).transform(changed)
    assert after.iloc[7, 0] > before.iloc[7, 0] + 1000


def test_unseen_route_uses_zone_effects(trips):
    known = trips[trips.od_pair != "5_5"]
    unseen = trips[trips.od_pair == "5_5"].head(1)
    estimate = RouteEncoder().fit(known).transform(unseen)["route_trip_distance"].iloc[0]
    assert estimate == pytest.approx(15, abs=0.5)


def test_unknown_zones_fall_back_to_the_mean(trips):
    new = pd.DataFrame({"pu_zone": [99], "do_zone": [98], "od_pair": ["99_98"]})
    out = RouteEncoder().fit(trips).transform(new)
    assert out["route_trip_distance"].iloc[0] == pytest.approx(trips.trip_distance.mean())


def test_output_keeps_the_input_index(trips):
    assert RouteEncoder().fit_transform(trips).index.equals(trips.index)


def test_midnight_and_late_evening_are_close():
    t = pd.Series(pd.to_datetime(["2017-01-07 00:00", "2017-01-07 23:59", "2017-01-09 12:00"]))
    f = pickup_time_features(t)
    assert abs(f.hour_cos[0] - f.hour_cos[1]) < 0.01
    assert f.is_weekend.tolist() == [1, 1, 0]


def test_tip_button_follows_each_vendors_rounding():
    # Bill of $8.80: 20% is $1.76. Vendor 1 charges $1.75, vendor 2 charges $1.76.
    trips = pd.DataFrame(
        {
            "VendorID": [1, 2, 1, 2, 1],
            "fare_amount": 8.0,
            "extra": 0.0,
            "mta_tax": 0.5,
            "improvement_surcharge": 0.3,
            "tolls_amount": 0.0,
            "tip_amount": [1.75, 1.76, 1.76, 1.75, 0.0],
        }
    )
    assert matches_tip_button(trips, 20).tolist() == [True, True, False, False, False]
