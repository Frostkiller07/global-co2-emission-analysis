"""
visualization.py
------------------
Create quick sanity-check visuals using Matplotlib.

These plots can be used as reproducible, code-based visual outputs.
They are also useful to validate that the cleaned dataset is sensible.

Outputs
-------
- visuals/co2_trends.png
- visuals/top_countries.png
- visuals/top_countries_per_capita.png
- visuals/selected_countries_trend.png
- visuals/gdp_vs_co2_per_capita.png
"""

from __future__ import annotations

import os

import matplotlib.pyplot as plt
import pandas as pd


def project_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    base_dir = project_root()
    data_dir = os.path.join(base_dir, "data/processed")
    visuals_dir = os.path.join(base_dir, "visuals")
    os.makedirs(visuals_dir, exist_ok=True)

    cleaned_path = os.path.join(data_dir, "co2_emissions_cleaned.csv")
    if not os.path.exists(cleaned_path):
        raise FileNotFoundError(
            f"Cleaned dataset not found at {cleaned_path}. Run scripts/data_cleaning.py first."
        )

    df = pd.read_csv(cleaned_path)

    # --------------------------
    # 1) Global CO2 emissions trend
    # --------------------------
    trend = df.groupby("year")["co2"].sum().reset_index()

    plt.figure(figsize=(10, 6))
    plt.plot(trend["year"], trend["co2"], marker="o")
    plt.title(
        f"🌍 Global CO₂ Emissions Over Time ({int(trend['year'].min())}–{int(trend['year'].max())})",
        fontsize=14,
    )
    plt.xlabel("Year")
    plt.ylabel("CO₂ Emissions (million tonnes)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(visuals_dir, "co2_trends.png"), dpi=150)
    plt.close()

    # --------------------------
    # 2) Top 10 total emitters (latest year in cleaned dataset)
    # --------------------------
    latest_year_total = int(df["year"].max())

    top_emitters_total = (
        df[df["year"] == latest_year_total]
        .groupby("country")["co2"]
        .sum()
        .nlargest(10)
    )

    plt.figure(figsize=(10, 6))
    top_emitters_total.plot(kind="bar")
    plt.title(f"🔥 Top 10 CO₂ Emitting Countries ({latest_year_total})", fontsize=14)
    plt.ylabel("CO₂ Emissions (million tonnes)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(visuals_dir, "top_countries.png"), dpi=150)
    plt.close()

    # --------------------------
    # 3) Top 10 per-capita emitters (latest year with per-capita data)
    # --------------------------
    per_capita_df = df.dropna(subset=["co2_per_capita"]).copy()
    if not per_capita_df.empty:
        latest_year_pc = int(per_capita_df["year"].max())

        top_emitters_pc = (
            per_capita_df[per_capita_df["year"] == latest_year_pc]
            .groupby("country")["co2_per_capita"]
            .mean()
            .nlargest(10)
        )

        plt.figure(figsize=(10, 6))
        top_emitters_pc.plot(kind="bar")
        plt.title(f"👤 Top 10 CO₂ Emitters per Capita ({latest_year_pc})", fontsize=14)
        plt.ylabel("CO₂ per capita (tonnes/person)")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.savefig(os.path.join(visuals_dir, "top_countries_per_capita.png"), dpi=150)
        plt.close()

    # --------------------------
    # 4) Selected country trends (total CO2)
    # --------------------------
    selected_countries = ["China", "United States", "India", "Germany", "Australia"]

    plt.figure(figsize=(10, 6))
    any_plotted = False
    for c in selected_countries:
        sub = df[df["country"] == c].sort_values("year")
        if not sub.empty:
            plt.plot(sub["year"], sub["co2"], label=c)
            any_plotted = True

    if any_plotted:
        plt.title("📈 CO₂ Emissions Trends (Selected Countries)", fontsize=14)
        plt.xlabel("Year")
        plt.ylabel("CO₂ Emissions (million tonnes)")
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join(visuals_dir, "selected_countries_trend.png"), dpi=150)
    plt.close()

    # --------------------------
    # 5) GDP vs CO2 per capita (scatter, latest year where both exist)
    # --------------------------
    scatter_df = df.dropna(subset=["gdp", "co2_per_capita"]).copy()
    if not scatter_df.empty:
        latest_year_scatter = int(scatter_df["year"].max())
        scatter_df = scatter_df[scatter_df["year"] == latest_year_scatter]

        plt.figure(figsize=(8, 6))
        plt.scatter(scatter_df["gdp"], scatter_df["co2_per_capita"], alpha=0.6)
        plt.xscale("log")
        plt.title(f"💹 GDP vs CO₂ per Capita ({latest_year_scatter})", fontsize=14)
        plt.xlabel("GDP (log scale)")
        plt.ylabel("CO₂ per capita (tonnes/person)")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(os.path.join(visuals_dir, "gdp_vs_co2_per_capita.png"), dpi=150)
        plt.close()

    print(f"✅ Visualizations saved in: {visuals_dir}")


if __name__ == "__main__":
    main()
