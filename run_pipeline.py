"""run_pipeline.py

One-command pipeline runner for the Global CO2 Emission Analysis project.

It executes these steps in order:
  1) scripts/data_cleaning.py
  2) scripts/analysis_mysql.py
  3) scripts/visualization.py

Examples:
  python run_pipeline.py
  python run_pipeline.py --skip-viz

Prerequisites:
- MySQL server installed & running
- A MySQL database created (default: co2_analysis)
- A .env file in the project root (see .env.example)
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def run_step(label: str, cmd: list[str], cwd: Path) -> None:
    print(f"\n▶ {label}")
    print("  ", " ".join(cmd))
    try:
        subprocess.run(cmd, cwd=str(cwd), check=True)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Step failed: {label}")
        print(f"Exit code: {e.returncode}")
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the full CO2 analysis pipeline")
    parser.add_argument("--skip-viz", action="store_true", help="Skip matplotlib visualizations")
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent

    # Helpful pre-checks (non-blocking):
    env_path = project_root / ".env"
    if not env_path.exists():
        print("⚠️  .env not found in project root.")
        print("    Create it from .env.example before running analysis_mysql.py")

    # Ensure expected folders exist
    (project_root / "data").mkdir(exist_ok=True)
    (project_root / "visuals").mkdir(exist_ok=True)

    python_exe = sys.executable

    run_step("Data cleaning", [python_exe, "scripts/data_cleaning.py"], project_root)
    run_step("MySQL analysis", [python_exe, "scripts/analysis_mysql.py"], project_root)

    if not args.skip_viz:
        run_step("Visualization", [python_exe, "scripts/visualization.py"], project_root)
    else:
        print("\n⏭️  Skipping visualization (--skip-viz)")

    print("\n✅ Pipeline complete.")
    print("   Outputs:")
    print("   - Cleaned data and analysis CSVs: data/processed/")
    print("   - Charts: visuals/")


if __name__ == "__main__":
    # Make running from anywhere more predictable
    os.chdir(Path(__file__).resolve().parent)
    main()
