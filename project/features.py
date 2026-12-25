"""Features: build the model-ready table. Split before fitting anything (see Topic 6)."""

import numpy as np
import pandas as pd

TARGET = "co2_per_capita"
FEATURES = [
    "log_gdp_per_capita",
    "log_energy_per_capita",
    "log_population",
    "fossil_share_energy",
    "renewables_share_energy",
    "years_since_1990",
]


def build_feature_table(df: pd.DataFrame) -> pd.DataFrame:
    """One row per country and year: ids, features and target. Nothing is fitted here."""
    table = df[["country", "year", "fossil_share_energy", "renewables_share_energy", TARGET]].copy()
    table["log_gdp_per_capita"] = np.log(df["gdp"] / df["population"])
    table["log_energy_per_capita"] = np.log1p(df["energy_per_capita"])
    table["log_population"] = np.log(df["population"])
    table["years_since_1990"] = df["year"] - 1990
    return table[["country", "year", *FEATURES, TARGET]]


def split(table: pd.DataFrame, test_size: float = 0.2, seed: int = 42):
    """Train and test tables. Each country is in only one of them."""
    from sklearn.model_selection import GroupShuffleSplit

    splitter = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=seed)
    train_index, test_index = next(splitter.split(table, groups=table["country"]))
    return table.iloc[train_index], table.iloc[test_index]


def build_preprocessor():
    """Median imputer and scaler. Fit it on the training table only."""
    from sklearn.compose import ColumnTransformer
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler

    numeric = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
    return ColumnTransformer([("num", numeric, FEATURES)])
