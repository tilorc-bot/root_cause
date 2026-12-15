#!/usr/bin/env python3
"""Cross-check: does a fix written for one issue make another issue's checks pass?

    python cross_check.py --sympy PATH --out DIR [--jobs J] [--budget-minutes M] [--root DIR]

For a pair (fix F of entry A, script of entry B, A != B) on the SymPy tree at
PATH (normally the current master), B's script runs on the clean tree (once
per script in this job: the baseline) and with F applied. A with-fix line
(job "cross-check", with_fix A/<file>, fix_run A's current run, run B's
current run) is kept for each check whose (result, kind) with F differs
from its baseline, whichever way it changes. When F does not apply, or B's
script does not complete, nothing is recorded for that pair and one line
says so on stderr.

Which pairs: state.json lists the runs that are fully cross-checked against
each other ("cross_checked_runs"); ids that are no longer any issue's current
run are dropped. Each current run R not yet listed is taken in turn, in the
order of runs.jsonl: all pairs (R's fixes x the listed runs' scripts) and
(the listed runs' fixes x R's script) are measured, the lines are written to
DIR/<NNN>-<R>.jsonl (the baseline lines of the scripts measured, then the
with-fix lines), and R counts as listed for the next run. Before each run
the time used is compared with the budget (default 300 minutes); when it is
used up the job stops, and the next job continues from state.json.

Recording is separate (it needs a token, and the scripts are untrusted): for
each file in order, commit_log.py FILE --cross-checked R appends the lines
the rules select to measurements.jsonl, adds R to state.json, commits and
pushes.

Each patched tree is prepared once per run R and all scripts that need it
run against it, up to J at a time (default 1). combined.diff is a fix like
any other. --root is the catalogue repository (default: the folder above
tools/).
"""

import argparse
import datetime
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerun import stderr, sympy_commit  # noqa: E402
from run_checks import DEFAULT_TIMEOUT, prepare_tree, run_in_tree  # noqa: E402
from tables import ROOT, append_jsonl, current_runs, lines_to_append, read_jsonl, read_state  # noqa: E402
from verify import all_lines  # noqa: E402


def issue_of(run):
    return int(run.split("-")[0])


def plan(runs, state):
    """Return (listed, todo): the cross-checked runs that are still current, and the
    current runs not cross-checked yet, in the order of runs.jsonl."""
    current = set(current_runs(runs).values())
    listed = [r for r in state["cross_checked_runs"] if r in current]
    todo = [r["id"] for r in runs if r["id"] in current and r["id"] not in listed]
    return listed, todo


def fixes_of(root, run):
    folder = Path(root) / "entries" / str(issue_of(run)) / "fixes"
    return [(run, path) for path in sorted(folder.glob("*.diff"))] if folder.is_dir() else []


def script_of(root, run):
    repro = Path(root) / "entries" / str(issue_of(run)) / "repro.py"
    return [(run, repro)] if repro.is_file() else []


def pairs(root, run, listed):
    """The (fix, script) pairs that adding `run` to `listed` needs; a fix and a script are each (run, path)."""
    out = []
    for other in listed:
        out += [(fix, script) for fix in fixes_of(root, run) for script in script_of(root, other)]
        out += [(fix, script) for fix in fixes_of(root, other) for script in script_of(root, run)]
    return out


class CrossCheck:
    """Measures pairs on one SymPy tree, keeping each script's baseline for the whole job."""

    def __init__(self, sympy, commit, date, jobs=1, timeout=DEFAULT_TIMEOUT, log=stderr):
        self.sympy, self.commit, self.date = sympy, commit, date
        self.jobs, self.timeout, self.log = max(1, jobs), timeout, log
        self.baselines = {}  # script path -> run_checks result on the clean tree
        self.unusable = {}  # fix path -> why it cannot be used on this tree

    def run_all(self, scripts, tree):
        with ThreadPoolExecutor(self.jobs) as pool:
            return list(pool.map(lambda script: run_in_tree(script[1], tree, self.timeout), scripts))

    def baseline_lines(self, scripts):
        """Measure the scripts not measured yet in this job; return the baseline lines of those that completed."""
        new = [s for s in scripts if s[1] not in self.baselines]
        for script, result in zip(new, self.run_all(new, self.sympy)):
            self.baselines[script[1]] = result
            if result["status"] != "ran":
                self.log(f"{issue_of(script[0])}/repro.py does not complete on the clean tree "
                         f"({result['status']}); its pairs are skipped")
        lines = []
        for run, path in scripts:
            if self.baselines[path]["status"] == "ran":
                lines += all_lines(issue_of(run), {None: self.baselines[path]}, run, self.commit, self.date,
                                   "cross-check")
        return lines

    def measure(self, pairs):
        """Measure the pairs. Return the baseline lines of the scripts, then the with-fix lines that differ."""
        scripts = list(dict.fromkeys(script for _, script in pairs))
        lines = self.baseline_lines(scripts)
        by_fix = {}
        for fix, script in pairs:
            if self.baselines[script[1]]["status"] == "ran":
                by_fix.setdefault(fix, []).append(script)
        for (fix_run, fix), targets in by_fix.items():
            name = f"{issue_of(fix_run)}/{fix.name}"
            if fix in self.unusable:
                continue
            with tempfile.TemporaryDirectory(prefix="cross_check-") as tmp:
                tree = Path(tmp) / "sympy"
                status, problems = prepare_tree(self.sympy, [fix], tree)
                if status:
                    self.unusable[fix] = problems[0]
                    self.log(f"{name} skipped: {status}: {problems[0]}")
                    continue
                results = self.run_all(targets, tree)
            for (run, script), result in zip(targets, results):
                issue = issue_of(run)
                if result["status"] != "ran":
                    self.log(f"{issue}/repro.py with {name}: {result['status']}; nothing recorded for this pair")
                    continue
                known = {c["name"] for c in self.baselines[script]["checks"]}
                for c in result["checks"]:
                    if c["name"] not in known:
                        continue
                    line = {"commit": self.commit, "date": self.date, "job": "cross-check",
                            "check": f"{issue}/{c['name']}", "run": run, "with_fix": name, "fix_run": fix_run,
                            "result": c["result"]}
                    if c["result"] == "bug":
                        line.update(kind=c["kind"], detail=c["detail"])
                    lines.append(line)
        # Keep the baselines and only the with-fix lines that differ from them.
        return lines_to_append([], lines)


def cross_check(root, sympy, out, commit, date, jobs=1, budget_seconds=300 * 60, timeout=DEFAULT_TIMEOUT,
                log=stderr, clock=time.monotonic):
    """Cross-check the runs not yet listed in state.json, writing one file per run to `out`.

    Return the list of (run, file) written, in order."""
    root, out = Path(root), Path(out)
    start = clock()
    runs = read_jsonl(root / "runs.jsonl")
    listed, todo = plan(runs, read_state(root))
    out.mkdir(parents=True, exist_ok=True)
    checker = CrossCheck(sympy, commit, date, jobs, timeout, log)
    written = []
    for n, run in enumerate(todo, 1):
        if clock() - start >= budget_seconds:
            log(f"time budget used; {len(todo) - n + 1} run(s) left for the next job")
            break
        needed = pairs(root, run, listed)
        log(f"{run}: {len(needed)} pair(s) with {len(listed)} cross-checked run(s)")
        lines = checker.measure(needed)
        path = out / f"{n:03d}-{run}.jsonl"
        path.write_text("")
        append_jsonl(path, lines)
        written.append((run, path))
        listed.append(run)
    return written


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sympy", metavar="PATH", required=True, help="a SymPy git checkout (the clean tree)")
    parser.add_argument("--out", metavar="DIR", required=True, help="where to write one file of lines per run")
    parser.add_argument("--jobs", metavar="J", type=int, default=1, help="scripts run at a time (default 1)")
    parser.add_argument("--budget-minutes", metavar="M", type=float, default=300,
                        help="start no new run after this long (default 300)")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        commit = sympy_commit(args.sympy)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    written = cross_check(args.root, args.sympy, args.out, commit, date, args.jobs, args.budget_minutes * 60)
    for run, path in written:
        print(f"{run} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
