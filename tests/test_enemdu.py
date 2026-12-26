import numpy as np
import pandas as pd
import pytest

from adaport.enemdu import (
    STEPS,
    account_totals,
    bootstrap_weights,
    compare_sexes,
    income_account,
    load_enemdu,
    weighted_quantile,
)


@pytest.fixture
def people():
    rng = np.random.default_rng(0)
    n = 4000
    upm = rng.integers(0, 80, n)
    employed = rng.binomial(1, 0.7, n)
    earning = employed * rng.binomial(1, 0.9, n)
    return pd.DataFrame(
        {
            "woman": rng.binomial(1, 0.5, n),
            "upm": [f"u{u:02d}" for u in upm],
            "stratum": [f"s{u % 4}" for u in upm],
            "weight": rng.uniform(1, 9, n),
            "employed": employed,
            "earning": earning,
            "hours": rng.integers(10, 60, n) * employed,
            "income": earning * rng.uniform(50, 900, n),
        }
    )


def test_the_four_factors_multiply_to_income_per_adult(people):
    a = income_account(account_totals(people).sum())
    product = a["employed"] * a["earning"] * a["hours"] * a["hourly"] * 52 / 12
    assert product == pytest.approx(a["per_adult"])
    direct = (people.income * people.weight).sum() / people.weight.sum()
    assert a["per_adult"] == pytest.approx(direct)


def test_contributions_add_up_and_interval_contains_the_ratio(people):
    people.loc[people.woman == 1, "income"] *= 0.7
    t = compare_sexes(people, bootstrap_weights(people, 200))
    assert t.loc[STEPS, "contribution"].sum() == pytest.approx(1)
    assert t.loc["per_adult", "low"] < t.loc["per_adult", "ratio"] < t.loc["per_adult", "high"]


def test_bootstrap_weights_average_one_in_every_stratum(people):
    w = bootstrap_weights(people, 2000)
    assert w.shape == (people.upm.nunique(), 2000)
    assert w.to_numpy().mean() == pytest.approx(1)
    strata = people.drop_duplicates("upm").set_index("upm").stratum
    sizes = strata.value_counts()
    totals = w.groupby(strata.reindex(w.index)).sum()
    assert np.allclose(totals.sub(sizes, axis=0), 0)


def test_weighted_quantile_uses_the_weights():
    assert weighted_quantile([1, 2, 3], [1, 1, 8], [0.05, 0.5]).tolist() == [1, 3]


def test_loader_reads_decimal_commas_and_special_codes(tmp_path):
    header = "area;prov;p02;p03;p04;p06;p10a;p15;p42;p51a;p51b;p51c;condact;empleo;secemp;grupo1"
    header += ";rama1;ingrl;fexp;upm;estrato;id_hogar"
    rows = [
        "1;1;1;40;1;1;6;6;2;40; ; ;1;1;1;5;7;500;1,5;01;a;h1",
        "1;1;2;38;2;1;9;6;6;20;5; ;4;1;2;5;7;-1;1,5;01;a;h1",
        "1;1;2;4;3; ; ; ; ; ; ; ;0; ; ; ; ; ;1,5;01;a;h1",
        "1;1;1;50;1;6;6;6;2;40; ; ;6;1;1;5;7;999999;2;02;a;h2",
    ]
    path = tmp_path / "enemdu.csv"
    path.write_text("\n".join([header, *rows]), encoding="utf-8-sig")
    d = load_enemdu(path)
    assert d.weight.tolist() == [1.5, 1.5, 1.5, 2]
    assert d.income.tolist()[:3] == [500, 0, 0]
    assert np.isnan(d.income[3])
    assert d.earning.tolist() == [1, 0, 0, 0]
    assert d.hours[1] == 25
    assert d.youngest_child[0] == 4
