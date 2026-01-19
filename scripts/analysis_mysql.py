"""analysis_mysql.py
-----------------
Loads the cleaned dataset into a **MySQL** database and runs a few SQL analyses.

Notes
-----
- The database must already exist (default: `co2_analysis`). Create it once in MySQL.
- This script overwrites the `emissions` table on each run for reproducibility.

Environment (.env)
------------------
DB_HOST=localhost
DB_PORT=3306
DB_NAME=co2_analysis
DB_USER=root
DB_PASSWORD=your_password

Run
---
python scripts/analysis_mysql.py
"""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_env() -> None:
    """Load .env from project root if present."""
    env_path = project_root() / ".env"
    if env_path.exists():
        load_dotenv(env_path)
    else:
        load_dotenv()


def get_engine():
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    db = os.getenv("DB_NAME", "co2_analysis")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")

    if not user or not password:
        raise RuntimeError(
            "Missing DB_USER/DB_PASSWORD. Create a .env in the project root (see .env.example)."
        )

    url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}?charset=utf8mb4"
    return create_engine(url, future=True)


def main() -> None:
    load_env()
    root = project_root()

    cleaned_csv = root / "data" / "processed" / "co2_emissions_cleaned.csv"
    if not cleaned_csv.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found at {cleaned_csv}. Run scripts/data_cleaning.py first."
        )

    df = pd.read_csv(cleaned_csv)

    engine = get_engine()

    # Load into MySQL (replace each run for reproducibility)
    df.to_sql(
        "emissions",
        engine,
        if_exists="replace",
        index=False,
        chunksize=5000,
        method="multi",
    )

    # --- Queries ---
    q_latest_year = text("SELECT MAX(year) AS latest_year FROM emissions")

    with engine.connect() as conn:
        latest_year = conn.execute(q_latest_year).scalar()

        # Top emitters in the latest year (this is usually what people mean by "top emitters")
        q_top_emitters_latest = text(
            """
            SELECT country, co2
            FROM emissions
            WHERE year = :latest_year
            ORDER BY co2 DESC
            LIMIT 10;
            """
        )

        # Top countries by CO2 per capita in the latest year
        q_top_per_capita_latest = text(
            """
            SELECT country, co2_per_capita
            FROM emissions
            WHERE year = :latest_year
              AND co2_per_capita IS NOT NULL
            ORDER BY co2_per_capita DESC
            LIMIT 10;
            """
        )

        # Average CO2 per capita across the cleaned time window 
        q_avg_per_capita = text(
            """
            SELECT country, AVG(co2_per_capita) AS avg_co2_per_capita
            FROM emissions
            WHERE co2_per_capita IS NOT NULL
            GROUP BY country
            ORDER BY avg_co2_per_capita DESC
            LIMIT 10;
            """
        )

        top_emitters = pd.read_sql(q_top_emitters_latest, conn, params={"latest_year": latest_year})
        top_per_capita = pd.read_sql(q_top_per_capita_latest, conn, params={"latest_year": latest_year})
        avg_per_capita = pd.read_sql(q_avg_per_capita, conn)

    # Save outputs (keep original filenames for compatibility)
    out_dir = root / "data" / "processed"
    out_dir.mkdir(parents=True, exist_ok=True)

    top_emitters.to_csv(out_dir / "top_countries.csv", index=False)
    top_emitters.to_csv(out_dir / f"top_countries_{latest_year}.csv", index=False)
    top_per_capita.to_csv(out_dir / "top_per_capita_latest.csv", index=False)
    avg_per_capita.to_csv(out_dir / "top_avg_per_capita.csv", index=False)

    print(f"✅ Latest year in dataset: {latest_year}")
    print("\n✅ Top 10 CO₂ emitters (latest year):")
    print(top_emitters)
    print("\n✅ Top 10 CO₂ per capita (latest year):")
    print(top_per_capita)
    print("\n✅ Top 10 countries by average CO₂ per capita (cleaned time window):")
    print(avg_per_capita)


if __name__ == "__main__":
    main()
