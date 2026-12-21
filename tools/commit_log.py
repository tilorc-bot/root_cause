#!/usr/bin/env python3
"""Append measurement lines to the log and push them to main, safely.

    python commit_log.py FILE --message TEXT [--rerun-commit SHA] [--cross-checked RUN_ID] [--root DIR]

FILE holds candidate measurement lines (JSON lines; it may be empty). Every
writer of measurements.jsonl uses this same sequence, so that writers on
different machines never lose each other's lines:

  1. git pull --ff-only origin main (there are no local commits yet);
  2. select the lines of FILE to append, against measurements.jsonl as it
     now is (the append rules in tables.py), and update state.json;
  3. when anything changed, commit and push to origin main;
  4. when the push is rejected, git reset --hard origin/main and start again
     from 1 (at most 10 times).

It never rebases or merges: two appends at the end of a file always
conflict, so the lines are derived again instead.

--rerun-commit sets state.json's rerun_commit, the SymPy commit a re-run
measured. --cross-checked adds a run to state.json's cross_checked_runs and
drops the ids there that are no longer any issue's current run.

The git identity and the credentials for the push come from the caller.
Exit status 0 when recorded (or when there was nothing to change), 1 when
FILE or an option is not valid, 2 when the push kept failing.

--root is the catalogue repository, a clone of main (default: the folder
above tools/).
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import (COMMIT, ROOT, RUN_ID, append_jsonl, current_runs, lines_to_append,  # noqa: E402
                    measurement_problems, read_jsonl, read_state, write_state)

ATTEMPTS = 10


def git(root, *args):
    """Run git in `root`; return the completed process (never raises)."""
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def record(root, lines, rerun_commit=None, cross_checked=None):
    """Append the lines the rules select to measurements.jsonl and update state.json, in the files under `root`.

    Return the number of lines appended. Raise ValueError when a line or
    option is not valid (nothing is changed then)."""
    root = Path(root)
    runs = read_jsonl(root / "runs.jsonl")
    ids = {r["id"] for r in runs}
    problems = []
    for n, line in enumerate(lines, 1):
        found = measurement_problems(line)
        if not found:
            found = [f"{key} {line[key]} is not in runs.jsonl" for key in ("run", "fix_run")
                     if key in line and line[key] not in ids]
        problems += [f"line {n}: {p}" for p in found]
    if rerun_commit is not None and not COMMIT.match(rerun_commit):
        problems.append(f"--rerun-commit {rerun_commit!r} is not a 40-character commit id")
    if cross_checked is not None and not RUN_ID.match(cross_checked):
        problems.append(f"--cross-checked {cross_checked!r} is not a run id")
    if problems:
        raise ValueError("\n".join(problems))
    added = lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)
    if added:
        append_jsonl(root / "measurements.jsonl", added)
    if rerun_commit is not None or cross_checked is not None:
        state = read_state(root)
        new = dict(state)
        if rerun_commit is not None:
            new["rerun_commit"] = rerun_commit
        if cross_checked is not None:
            current = set(current_runs(runs, root).values())
            listed = state["cross_checked_runs"] + [cross_checked]
            new["cross_checked_runs"] = [r for i, r in enumerate(listed) if r in current and r not in listed[:i]]
        if new != state or not (root / "state.json").exists():
            write_state(root, new)
    return len(added)


def append_and_push(root, lines, message, rerun_commit=None, cross_checked=None, log=print):
    """The safe sequence (see the module docstring). Return 0, or 2 when the push kept failing.

    Raises ValueError for lines that are not valid, and RuntimeError when
    pulling or committing fails."""
    root = Path(root)
    for attempt in range(1, ATTEMPTS + 1):
        pull = git(root, "pull", "--quiet", "--ff-only", "origin", "main")
        if pull.returncode:
            raise RuntimeError(f"git pull --ff-only failed: {pull.stderr.strip()}")
        added = record(root, lines, rerun_commit, cross_checked)
        git(root, "add", "measurements.jsonl", "state.json")
        if git(root, "diff", "--cached", "--quiet").returncode == 0:
            log("nothing to record")
            return 0
        commit = git(root, "commit", "--quiet", "-m", message)
        if commit.returncode:
            raise RuntimeError(f"git commit failed: {commit.stderr.strip()}")
        push = git(root, "push", "--quiet", "origin", "HEAD:main")
        if push.returncode == 0:
            log(f"recorded {added} line(s) and pushed")
            return 0
        log(f"push rejected (attempt {attempt}): {push.stderr.strip()}")
        git(root, "fetch", "--quiet", "origin", "main")
        git(root, "reset", "--quiet", "--hard", "origin/main")
    return 2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", metavar="FILE", help="candidate measurement lines (JSON lines)")
    parser.add_argument("--message", required=True, help="the commit message")
    parser.add_argument("--rerun-commit", metavar="SHA", help="set state.json's rerun_commit")
    parser.add_argument("--cross-checked", metavar="RUN_ID", help="add this run to state.json's cross_checked_runs")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        lines = read_jsonl(args.file)
        return append_and_push(args.root, lines, args.message, args.rerun_commit, args.cross_checked)
    except (OSError, ValueError, RuntimeError) as e:
        print(e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
