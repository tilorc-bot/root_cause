#!/usr/bin/env python3
"""Re-run the entries' scripts on a SymPy tree, normally the current master.

    python rerun.py --sympy PATH [--entries N ...] [--jobs J] [--write] [--root DIR]

For every entry that has a repro.py (or only the issues given), runs it on
the clean tree at PATH, up to J scripts at a time (default 1), and prints a
baseline line (job "rerun") for each check on stdout, as JSON lines: on the
commit of PATH (git rev-parse HEAD), dated today (UTC), for the entry's
current run (the last line for its issue in runs.jsonl). Progress goes to
stderr.

When a script no longer completes, the checks known from the entry's last
baseline lines are recorded as failing:

  hard-timeout   every known check as bug / timeout;
  broken         every known check as bug / exception, with a detail that
                 begins "script did not complete:".

With --write, the lines the append rule selects (a baseline line only when
its (result, kind) differs from the last baseline line for the same check
and run) are appended to measurements.jsonl. Without it nothing is changed.

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import datetime
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_checks import DEFAULT_TIMEOUT, run_in_tree  # noqa: E402
from tables import ROOT, append_jsonl, baseline_status, current_runs, lines_to_append, read_jsonl  # noqa: E402
from verify import all_lines  # noqa: E402


def stderr(text):
    print(text, file=sys.stderr)


def sympy_commit(sympy):
    r = subprocess.run(["git", "-C", str(sympy), "rev-parse", "HEAD"], capture_output=True, text=True)
    if r.returncode:
        raise ValueError(f"{sympy} is not a git checkout")
    return r.stdout.strip()


def not_completed(result, timeout):
    """The (kind, detail) to record for every known check of a script that did not complete."""
    if result["status"] == "hard-timeout":
        return "timeout", f"script did not complete: killed after {timeout:g} s"
    return "exception", f"script did not complete: {result['problems'][0] if result['problems'] else 'broken'}"


def rerun(root, sympy, commit, date, issues=None, jobs=1, timeout=DEFAULT_TIMEOUT, log=stderr):
    """Run the scripts of the entries (all with a repro.py, or `issues`) on `sympy`. Return the baseline lines."""
    root = Path(root)
    runs = read_jsonl(root / "runs.jsonl")
    current = current_runs(runs)
    known = {}  # run id -> names of the checks with a baseline line, from the log
    for check, line in baseline_status(read_jsonl(root / "measurements.jsonl"), runs).items():
        known.setdefault(line["run"], []).append(check)
    if issues is None:
        issues = sorted(int(p.parent.name) for p in (root / "entries").glob("*/repro.py") if p.parent.name.isdigit())
    todo = []
    for issue in issues:
        repro = root / "entries" / str(issue) / "repro.py"
        if not repro.is_file():
            log(f"{issue}: no repro.py; skipped")
        elif issue not in current:
            log(f"{issue}: no run in runs.jsonl; skipped")
        else:
            todo.append((issue, repro))
    with ThreadPoolExecutor(max(1, jobs)) as pool:
        results = list(pool.map(lambda item: run_in_tree(item[1], sympy, timeout), todo))
    lines = []
    for (issue, _), result in zip(todo, results):
        run = current[issue]
        bugs = sum(c["result"] == "bug" for c in result["checks"])
        if result["status"] == "ran":
            log(f"{issue}: ran, {len(result['checks'])} checks, {bugs} BUG, {result['seconds']} s")
            lines += all_lines(issue, {None: result}, run, commit, date, "rerun")
            continue
        kind, detail = not_completed(result, timeout)
        names = known.get(run, [])
        log(f"{issue}: {result['status']}: {detail}; {len(names)} known check(s) recorded as {kind}")
        for check in names:
            lines.append({"commit": commit, "date": date, "job": "rerun", "check": check, "run": run,
                          "result": "bug", "kind": kind, "detail": detail})
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sympy", metavar="PATH", required=True, help="a SymPy git checkout (the clean tree)")
    parser.add_argument("--entries", metavar="N", type=int, nargs="+", help="only these issues")
    parser.add_argument("--jobs", metavar="J", type=int, default=1, help="scripts run at a time (default 1)")
    parser.add_argument("--write", action="store_true", help="append the selected lines to measurements.jsonl")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    root = Path(args.root)
    try:
        commit = sympy_commit(args.sympy)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    lines = rerun(root, args.sympy, commit, date, args.entries, args.jobs)
    sys.stdout.write("".join(json.dumps(line, ensure_ascii=False) + "\n" for line in lines))
    if args.write:
        added = lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)
        append_jsonl(root / "measurements.jsonl", added)
        stderr(f"appended {len(added)} line(s) to measurements.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
