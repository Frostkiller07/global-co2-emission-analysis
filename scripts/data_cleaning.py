"""data_cleaning.py
----------------
Clean and preprocess the OWID CO2 emissions dataset.

Why this script exists
----------------------
The OWID dataset contains both:
- Countries (with ISO-3 codes like USA, IND, DEU)
- Aggregates (continents, income groups, "World", etc.)

All of them appear in the same `country` column.
To avoid mixing entity types, we keep only rows where `iso_code` is ISO-3
(i.e., exactly 3 characters).

What this script does
---------------------
1) Loads: data/co2_emissions.csv
2) Keeps only ISO-3 countries
3) Filters years >= 2000 (configurable)
4) Keeps only the columns used by downstream scripts
5) Ensures `co2_per_capita` is correct:
   - Prefer OWID's provided `co2_per_capita` column
   - If missing, compute from `co2` (million tonnes) and `population` (people)

Outputs
-------
- data/co2_emissions_cleaned.csv
"""

from __future__ import annotations

import os

import pandas as pd


MIN_YEAR = 2000


def project_root() -> str:
    # scripts/ -> project root
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    base_dir = project_root()
    data_dir = os.path.join(base_dir, "data")
    in_data_dir = os.path.join(data_dir, "raw")
    out_data_dir = os.path.join(data_dir, "processed")
    os.makedirs(in_data_dir, exist_ok=True)
    os.makedirs(out_data_dir, exist_ok=True)
    in_path = os.path.join(in_data_dir, "co2_emissions.csv")
    out_path = os.path.join(out_data_dir, "co2_emissions_cleaned.csv")

    if not os.path.exists(in_path):
        raise FileNotFoundError(f"Input file not found: {in_path}")

    df = pd.read_csv(in_path)

    AGGREGATE_ENTITIES = [
    "World",
    "Africa",
    "Asia",
    "Europe",
    "North America",
    "South America",
    "Oceania",
    "European Union",
    "European Union (27)",
    "European Union (28)",
    "OECD",
    "High-income countries",
    "Upper-middle-income countries",
    "Lower-middle-income countries",
    "Low-income countries",
    ]

    # Remove obvious aggregate / regional entities
    df = df[~df["country"].isin(AGGREGATE_ENTITIES)]

    # Remove other known aggregate patterns
    df = df[~df["country"].str.contains(r"\(GCP\)|OECD|income", case=False, na=False)]

    required_cols = {"country", "year", "iso_code", "co2", "population", "gdp"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing expected columns in input CSV: {sorted(missing)}. "
            "Ensure you are using the OWID-based co2_emissions.csv."
        )

    # Keep only real countries (ISO-3)
    df = df[df["iso_code"].astype(str).str.len() == 3].copy()

    # Filter by year
    df = df[df["year"].notna()].copy()
    df["year"] = df["year"].astype(int)
    df = df[df["year"] >= MIN_YEAR].copy()

    # Drop rows with missing essentials
    df = df.dropna(subset=["co2", "population", "gdp"]).copy()

    # Ensure co2_per_capita exists and is correctly scaled
    # OWID's `co2` is in million tonnes; `co2_per_capita` is tonnes per person.
    if "co2_per_capita" in df.columns and df["co2_per_capita"].notna().any():
        df["co2_per_capita"] = df["co2_per_capita"].astype(float)
    else:
        # Compute: (co2 million tonnes * 1e6 tonnes) / population
        df["co2_per_capita"] = (df["co2"].astype(float) * 1_000_000.0) / df["population"].astype(float)

    # Optional: keep OWID's co2_per_gdp if available; else compute a simple version
    if "co2_per_gdp" in df.columns and df["co2_per_gdp"].notna().any():
        df["co2_per_gdp"] = df["co2_per_gdp"].astype(float)
    else:
        df["co2_per_gdp"] = df["co2"].astype(float) / df["gdp"].astype(float)

    # Keep only columns needed downstream
    keep_cols = [
        "country",
        "iso_code",
        "year",
        "co2",
        "co2_per_capita",
        "co2_per_gdp",
        "population",
        "gdp",
    ]
    df = df[keep_cols].copy()

    # Sort for readability
    df = df.sort_values(["country", "year"]).reset_index(drop=True)

    df.to_csv(out_path, index=False)
    print(f"✅ Data cleaned and saved successfully at: {out_path}")
    print(f"   Rows: {len(df):,} | Countries: {df['country'].nunique():,} | Years: {df['year'].min()}–{df['year'].max()}")


if __name__ == "__main__":
    main()
