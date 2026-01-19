""" 
analysis_sqlite.py (deprecated)
-------------------------------
The original version of this project used SQLite.

This repository has been updated to use **MySQL** instead.

Use:
    python scripts/analysis_mysql.py
"""

from pathlib import Path
import sys


def _bootstrap_import():
    # Allow running this file directly from anywhere
    root = Path(__file__).resolve().parents[1]
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from scripts.analysis_mysql import main  # type: ignore
    return main


if __name__ == "__main__":
    main = _bootstrap_import()
    main()
