#!/usr/bin/env python3
"""The old name of fetch_issues.py, which this runs: python fetch_titles.py OUT [--root DIR]"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_issues import fetch, issues, main  # noqa: E402, F401

if __name__ == "__main__":
    sys.exit(main())
