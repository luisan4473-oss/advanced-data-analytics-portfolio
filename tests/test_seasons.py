import io

import numpy as np
import pandas as pd
import pytest

from adaport.seasons import mean_interval, parse_dates, private_cars, read_sri, season_lifts


def test_dates_in_every_format_sri_has_used():
    text = pd.Series(["28/12/2018 21:50", "27-Nov-20", "29-Ago-20", "2-dic-21", "9/12/2024"])
    expected = ["2018-12-28", "2020-11-27", "2020-08-29", "2021-12-02", "2024-12-09"]
    assert parse_dates(text).dt.strftime("%Y-%m-%d").tolist() == expected


def test_reader_and_filters():
    row = (
        "1;{id};COMPRA LOCAL;KIA;RIO;COREA;2022;{cls};SEDAN;LIVIANO;{value};3-ene-22;{use};"
        "1400;GASOLINA;2-ene-22;{canton};NEG;;NATURAL;"
    )
    rows = [
        row.format(id=1, cls="AUTOMOVIL", value="15990,5", use="PAR", canton="10901"),
        row.format(id=1, cls="AUTOMOVIL", value="15990,5", use="PAR", canton="10901"),
        row.format(id=2, cls="MOTOCICLETA", value="15000", use="PAR", canton="21701"),
        row.format(id=3, cls="AUTOMOVIL", value="9000", use="PAR", canton="21701"),
        row.format(id=4, cls="AUTOMOVIL", value="20000", use="ALQ", canton="21701"),
    ]
    raw = io.BytesIO("\n".join(["header", *rows]).encode("latin-1"))
    cars = private_cars(read_sri(raw, 2022, "latin-1"))
    assert len(cars) == 1
    assert cars.iloc[0].value == 15990.5
    assert cars.iloc[0].region == "Coast"
    assert not cars.iloc[0].company


@pytest.fixture
def rate():
    months = pd.period_range("2018-01", "2023-12", freq="M")
    return pd.Series(np.where(months.month == 5, 120.0, 100.0), index=months)


def test_season_lift_is_measured_against_neighbors(rate):
    assert season_lifts(rate, [5]).to_numpy() == pytest.approx(0.2)
    assert season_lifts(rate, [9]).to_numpy() == pytest.approx(0)


def test_skipped_months_are_never_used(rate):
    rate["2020-04"] = 1000
    lifts = season_lifts(rate, [5], skip=["2020-04"])
    assert lifts.to_numpy() == pytest.approx(0.2)
    assert 2020 not in season_lifts(rate, [4], skip=["2020-04"]).index


def test_interval_contains_the_mean():
    out = mean_interval(pd.Series([0.1, 0.2, 0.3]))
    assert out["lift"] == pytest.approx(0.2)
    assert out["low"] == pytest.approx(0.2 - 4.302653 * 0.1 / np.sqrt(3))
