#!/usr/bin/env python3
"""Make one of an issue's analyses its default entry.

    python set_default.py ISSUE RUN_ID [--root DIR]

Replaces entries/<ISSUE>/ with a copy of analyses/<ISSUE>/<RUN_ID>/, byte
for byte, run.json included, so that RUN_ID becomes the issue's current run
(the run that entries/<issue>/run.json names). The run must be a line of
runs.jsonl for that issue, and its analysis folder must exist. Nothing else
changes: no table gets a line and no analysis folder is touched. A pull
request with this change alone is accepted by check_pr.py without measuring
anything again (the analysis was measured when it was added).

Exit status 0 on success (also when RUN_ID already is the default), 1 with
a message otherwise. --root is the catalogue repository (default: the
folder above tools/).
"""

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import ANALYSES, ROOT, folder_files, read_jsonl  # noqa: E402


def set_default(root, issue, run_id):
    """Copy analyses/<issue>/<run_id>/ to entries/<issue>/. Returns a message; ValueError when it cannot."""
    root = Path(root)
    if not any(r.get("id") == run_id and r.get("issue") == issue for r in read_jsonl(root / "runs.jsonl")):
        raise ValueError(f"{run_id} is not a run of issue {issue} in runs.jsonl")
    source = root / ANALYSES / str(issue) / run_id
    if not source.is_dir():
        raise ValueError(f"{ANALYSES}/{issue}/{run_id}/ does not exist")
    dest = root / "entries" / str(issue)
    if folder_files(dest) == folder_files(source):
        return f"entries/{issue}/ already is the analysis of run {run_id}"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest)
    return f"entries/{issue}/ is now the analysis of run {run_id}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("issue", type=int, metavar="ISSUE")
    parser.add_argument("run_id", metavar="RUN_ID")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        print(set_default(args.root, args.issue, args.run_id))
    except ValueError as e:
        print(e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
