#!/usr/bin/env python3
"""Re-run the entries' scripts on a SymPy tree, normally the current master.

    python rerun.py --sympy PATH [--entries N ...] [--jobs J] [--write] [--root DIR]

First, `import sympy` must work against PATH, run the way the scripts are
run; when it does not, the tool stops with exit status 1 and writes nothing.

For every entry that has a repro.py (or only the issues given), runs it on
the clean tree at PATH, up to J scripts at a time (default 1); a script that
timed out (killed, or a check of kind timeout) runs once more alone, and
that result counts, so that a time-out is never an effect of the load; and prints a
baseline line (job "rerun") for each check on stdout, as JSON lines: on the
commit of PATH (git rev-parse HEAD), dated today (UTC), for the entry's
current run (the run its entries/<issue>/run.json names). A run is measured
only once its own publication lines (job "check") are in measurements.jsonl.
Progress goes to stderr.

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
import tempfile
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


def preflight(sympy, timeout=DEFAULT_TIMEOUT):
    """Raise RuntimeError unless `import sympy` works against the tree, run as the scripts are run."""
    with tempfile.TemporaryDirectory(prefix="preflight-") as tmp:
        script = Path(tmp) / "preflight.py"
        script.write_text("import sympy\nprint('OK [import sympy]')\n")
        result = run_in_tree(script, sympy, timeout)
    if result["status"] != "ran" or result["checks"][0]["result"] != "ok":
        last = result["stderr"].strip().splitlines()[-1:] or result["problems"][:1]
        raise RuntimeError(f"import sympy fails against {sympy} ({result['status']}): {' '.join(last)}; "
                           "nothing was measured")


def timed_out(result):
    """Whether a script was killed at the hard time-out or printed a check of kind timeout."""
    return result["status"] == "hard-timeout" or any(c["kind"] == "timeout" for c in result["checks"])


def run_scripts(scripts, tree, jobs=1, timeout=DEFAULT_TIMEOUT, log=stderr):
    """Run the scripts against `tree`, up to `jobs` at a time. Then each script that timed out runs once
    more alone, with nothing else running, and that result is the one returned: a time-out under load
    is not a result."""
    with ThreadPoolExecutor(max(1, jobs)) as pool:
        results = list(pool.map(lambda script: run_in_tree(script, tree, timeout), scripts))
    for i, script in enumerate(scripts):
        if timed_out(results[i]):
            results[i] = run_in_tree(script, tree, timeout)
            log(f"{Path(script).parent.name}/repro.py timed out with others running; run again alone: "
                f"{'timed out again' if timed_out(results[i]) else 'completed in time'}")
    return results


def published(root, runs, measurements):
    """The current runs these jobs may measure: at once when the entry has no repro.py,
    else once the log has a baseline line of job "check" for the run (its publication lines)."""
    checked = {m["run"] for m in measurements if m["job"] == "check" and "with_fix" not in m}
    return {run for issue, run in current_runs(runs, root).items()
            if run in checked or not (Path(root) / "entries" / str(issue) / "repro.py").is_file()}


def not_completed(result, timeout):
    """The (kind, detail) to record for every known check of a script that did not complete."""
    if result["status"] == "hard-timeout":
        return "timeout", f"script did not complete: killed after {timeout:g} s"
    return "exception", f"script did not complete: {result['problems'][0] if result['problems'] else 'broken'}"


def rerun(root, sympy, commit, date, issues=None, jobs=1, timeout=DEFAULT_TIMEOUT, log=stderr):
    """Run the scripts of the entries (all with a repro.py, or `issues`) on `sympy`. Return the baseline lines.

    Raises RuntimeError, before measuring anything, when SymPy cannot be imported from `sympy`."""
    root = Path(root)
    preflight(sympy, timeout)
    runs = read_jsonl(root / "runs.jsonl")
    measurements = read_jsonl(root / "measurements.jsonl")
    current = current_runs(runs, root)
    ready = published(root, runs, measurements)
    known = {}  # run id -> names of the checks with a baseline line, from the log
    for check, line in baseline_status(measurements, runs, root).items():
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
        elif current[issue] not in ready:
            log(f"{issue}: run {current[issue]} has no publication lines in measurements.jsonl yet; skipped")
        else:
            todo.append((issue, repro))
    results = run_scripts([repro for _, repro in todo], sympy, jobs, timeout, log)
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
    try:
        lines = rerun(root, args.sympy, commit, date, args.entries, args.jobs)
    except RuntimeError as e:
        print(e, file=sys.stderr)
        return 1
    sys.stdout.write("".join(json.dumps(line, ensure_ascii=False) + "\n" for line in lines))
    if args.write:
        added = lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)
        append_jsonl(root / "measurements.jsonl", added)
        stderr(f"appended {len(added)} line(s) to measurements.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
