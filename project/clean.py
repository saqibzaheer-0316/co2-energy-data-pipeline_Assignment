"""Clean: one small function per problem, chained in clean_all. Log each decision in DECISIONS.md."""

import logging

import pandas as pd

from .validate import REQUIRED

FIRST_YEAR = 1990
TARGET = "co2_per_capita"


def keep_countries(df: pd.DataFrame) -> pd.DataFrame:
    """Drop regions and groups (Asia, World ...): they have no iso_code."""
    return df[df["iso_code"].notna()]


def keep_recent_years(df: pd.DataFrame) -> pd.DataFrame:
    """Keep FIRST_YEAR onwards, where the data is more complete."""
    return df[df["year"] >= FIRST_YEAR]


def drop_missing_target(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows without the value we want to explain."""
    return df.dropna(subset=[TARGET])


def select_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only the columns the project uses."""
    return df[REQUIRED]


def clean_all(df: pd.DataFrame) -> pd.DataFrame:
    for step in [keep_countries, keep_recent_years, drop_missing_target, select_columns]:
        before = len(df)
        df = step(df)
        logging.info("%s: %d -> %d rows", step.__name__, before, len(df))
    return df.reset_index(drop=True)