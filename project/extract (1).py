"""Extract: read the raw files listed in the config."""

from pathlib import Path

import pandas as pd


def read_all(config: dict) -> pd.DataFrame:
    """Read the CO2 and energy files and join them on country and year."""
    raw_dir = Path(config["raw_dir"])
    co2 = pd.read_csv(raw_dir / "co2.csv")
    energy = pd.read_csv(raw_dir / "energy.csv")

    # iso_code is already in the CO2 table
    energy = energy.drop(columns="iso_code")

    return co2.merge(
        energy,
        on=["country", "year"],
        how="inner",
        suffixes=("", "_energy"),
        validate="one_to_one",
    )