
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from project import load
from project.clean import (
    keep_countries,
    keep_recent_years,
    drop_missing_target,
    select_columns,
    clean_all,
)
from project.validate import REQUIRED, check
from project.features import build_feature_table, split


def sample_data():
    return pd.DataFrame({
        "country": ["Pakistan", "India", "World"],
        "year": [2020, 1980, 2020],
        "iso_code": ["PAK", "IND", None],
        "population": [220, 100, 1000],
        "gdp": [1000, 500, 5000],
        "co2": [1.5, 2.0, 3.0],
        "co2_per_capita": [2.5, 1.5, 3.0],
        "energy_per_capita": [10, 20, 30],
        "fossil_share_energy": [70, 60, 80],
        "renewables_share_energy": [30, 40, 20],
        "extra_column": [1, 2, 3],
    })


def test_keep_countries():
    result = keep_countries(sample_data())
    assert len(result) == 2
    assert result["iso_code"].notna().all()


def test_keep_recent_years():
    result = keep_recent_years(sample_data())
    assert (result["year"] >= 1990).all()
    assert len(result) == 2


def test_drop_missing_target():
    df = sample_data()
    df.loc[0, "co2_per_capita"] = np.nan
    result = drop_missing_target(df)
    assert result["co2_per_capita"].notna().all()


def test_select_columns():
    result = select_columns(sample_data())
    assert list(result.columns) == REQUIRED


def test_clean_all():
    result = clean_all(sample_data())
    assert len(result) == 1
    assert list(result.columns) == REQUIRED
    assert result.index.tolist() == [0]


def test_validation_valid_data():
    df = sample_data().drop(columns=["extra_column"])
    assert check(df) == []


def test_validation_missing_column():
    df = sample_data().drop(columns=["gdp", "extra_column"])
    problems = check(df)
    assert any("missing columns" in p for p in problems)


def test_validation_negative_value():
    df = sample_data().drop(columns=["extra_column"])
    df.loc[0, "co2"] = -10
    problems = check(df)
    assert any("co2" in p and "out of range" in p for p in problems)


def test_build_feature_table():
    df = sample_data().drop(columns=["extra_column"])
    result = build_feature_table(df)

    assert len(result) == len(df)
    assert "log_gdp_per_capita" in result.columns
    assert "co2_per_capita" in result.columns
    assert np.isclose(result.loc[0, "log_population"], np.log(220))


def test_split_no_country_overlap():
    df = sample_data().drop(columns=["extra_column"])
    table = build_feature_table(df)

    train, test = split(table, test_size=0.5, seed=42)

    assert set(train["country"]).isdisjoint(set(test["country"]))


def test_save_round_trip(tmp_path):
    path = load.save(pd.DataFrame({"a": [1, 2]}), tmp_path / "x.parquet")
    assert pd.read_parquet(path)["a"].tolist() == [1, 2]
