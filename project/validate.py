"""Validate: return a list of problems; an empty list means the data can go on."""

import pandas as pd

REQUIRED = [
    "country",
    "year",
    "iso_code",
    "population",
    "gdp",
    "co2",
    "co2_per_capita",
    "energy_per_capita",
    "fossil_share_energy",
    "renewables_share_energy",
]

# column: (lowest allowed, highest allowed)
RANGES = {
    "population": (0, None),
    "gdp": (0, None),
    "co2": (0, None),
    "co2_per_capita": (0, None),
    "energy_per_capita": (0, None),
    "fossil_share_energy": (0, 100),
    "renewables_share_energy": (0, 100),
}


def check(df: pd.DataFrame) -> list[str]:
    """Check required columns, duplicates on your key, value ranges and missing values."""
    missing_columns = [c for c in REQUIRED if c not in df.columns]
    if missing_columns:
        return [f"missing columns: {missing_columns}"]

    problems = []
    if df.empty:
        problems.append("the table has no rows")

    duplicates = int(df.duplicated(subset=["country", "year"]).sum())
    if duplicates:
        problems.append(f"{duplicates} duplicate country-year rows")

    for column in ["country", "year"]:
        missing = int(df[column].isna().sum())
        if missing:
            problems.append(f"{column}: {missing} missing values")

    for column, (low, high) in RANGES.items():
        bad = df[column] < low
        if high is not None:
            bad = bad | (df[column] > high + 0.01)
        if bad.any():
            problems.append(f"{column}: {int(bad.sum())} values out of range")

    for column in REQUIRED:
        if len(df) and df[column].isna().all():
            problems.append(f"{column}: every value is missing")

    return problems