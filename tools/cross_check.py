#!/usr/bin/env python3
"""Cross-check: does a fix written for one issue make another issue's checks pass?

    python cross_check.py --sympy PATH --out DIR [--jobs J] [--budget-minutes M] [--root DIR]

For a pair (fix F of entry A, script of entry B, A != B) on the SymPy tree at
PATH (normally the current master), B's script runs on the clean tree (once
per script in this job: the baseline) and with F applied. A with-fix line
(job "cross-check", with_fix A/<file>, fix_run A's current run, run B's
current run) is kept for each check whose (result, kind) with F differs
from its baseline, whichever way it changes, except that a check that
times out with F but not without it records nothing (the time-out may be
the load, not the fix). A script that timed out in the baseline pass runs
once more alone, and that result is its baseline. When F does not apply, or B's
script does not complete, nothing is recorded for that pair and one line
says so on stderr.

First, `import sympy` must work against PATH, run the way the scripts are
run; when it does not, the tool stops with exit status 1 and writes nothing.

Which pairs: state.json lists the runs that are fully cross-checked against
each other ("cross_checked_runs"); ids that are no longer any issue's current
run are dropped. A run whose entry has a repro.py waits until its own
publication lines (job "check") are in measurements.jsonl: until then it is
neither used nor listed. Each other current run R not yet listed is taken
in turn, in the order of runs.jsonl: all pairs (R's fixes x the listed runs' scripts) and
(the listed runs' fixes x R's script) are measured, the lines are written to
DIR/<NNN>-<R>.jsonl (the baseline lines of the scripts measured, then the
with-fix lines), and R counts as listed for the next run. The time used is
compared with the budget (default 240 minutes) before each run and before
each fix is started; when it is used up, the run being measured is
discarded, the files of the finished runs are kept, and the next job
continues from state.json. A file gets its name only once it is complete.

Recording is separate (it needs a token, and the scripts are untrusted): for
each file in order, commit_log.py FILE --cross-checked R appends the lines
the rules select to measurements.jsonl, adds R to state.json, commits and
pushes.

Up to J fixes (default 1) are measured at a time: for each, one patched
tree is prepared and every script that needs it runs in it. The baselines
run up to J at a time too. combined.diff is a fix like any other.

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import datetime
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerun import preflight, published, run_scripts, stderr, sympy_commit  # noqa: E402
from run_checks import DEFAULT_TIMEOUT, prepare_tree, run_in_tree  # noqa: E402
from tables import ROOT, append_jsonl, current_runs, lines_to_append, read_jsonl, read_state  # noqa: E402
from verify import all_lines  # noqa: E402


def issue_of(run):
    return int(run.split("-")[0])


def plan(runs, state, ready):
    """Return (listed, todo): the cross-checked runs that are still current, and the current
    runs not cross-checked yet that are `ready` (published), in the order of runs.jsonl."""
    current = set(current_runs(runs).values())
    listed = [r for r in state["cross_checked_runs"] if r in current]
    todo = [r["id"] for r in runs if r["id"] in current and r["id"] in ready and r["id"] not in listed]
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


class OutOfTime(Exception):
    """The deadline passed while a run was being measured."""


class CrossCheck:
    """Measures pairs on one SymPy tree, keeping each script's baseline for the whole job."""

    def __init__(self, sympy, commit, date, jobs=1, timeout=DEFAULT_TIMEOUT, log=stderr, clock=time.monotonic,
                 deadline=float("inf")):
        self.sympy, self.commit, self.date = sympy, commit, date
        self.jobs, self.timeout, self.log = max(1, jobs), timeout, log
        self.clock, self.deadline = clock, deadline
        self.baselines = {}  # script path -> run_checks result on the clean tree
        self.unusable = {}  # fix path -> why it cannot be used on this tree

    def baseline_lines(self, scripts):
        """Measure the scripts not measured yet in this job; return the baseline lines of those that completed."""
        new = [s for s in scripts if s[1] not in self.baselines]
        results = run_scripts([path for _, path in new], self.sympy, self.jobs, self.timeout, self.log)
        for script, result in zip(new, results):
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

    def with_fix(self, fix, targets):
        """Prepare the tree with one fix and run its targets in it. Return (problem or None, results);
        results is None when the deadline had passed before the fix was started."""
        if self.clock() >= self.deadline:
            return None, None
        if fix in self.unusable:
            return self.unusable[fix], []
        with tempfile.TemporaryDirectory(prefix="cross_check-") as tmp:
            tree = Path(tmp) / "sympy"
            status, problems = prepare_tree(self.sympy, [fix], tree)
            if status:
                return f"{status}: {problems[0]}", []
            return None, [run_in_tree(script, tree, self.timeout) for _, script in targets]

    def measure(self, pairs):
        """Measure the pairs: up to `jobs` fixes at a time, each in its own patched tree. Return the
        baseline lines of the scripts, then the with-fix lines that differ. Raise OutOfTime when the
        deadline passes before every fix was started."""
        if self.clock() >= self.deadline:
            raise OutOfTime
        scripts = list(dict.fromkeys(script for _, script in pairs))
        lines = self.baseline_lines(scripts)
        by_fix = {}
        for fix, script in pairs:
            if self.baselines[script[1]]["status"] == "ran":
                by_fix.setdefault(fix, []).append(script)
        with ThreadPoolExecutor(self.jobs) as pool:
            done = list(pool.map(lambda item: self.with_fix(item[0][1], item[1]), by_fix.items()))
        if any(results is None for _, results in done):
            raise OutOfTime
        for ((fix_run, fix), targets), (problem, results) in zip(by_fix.items(), done):
            name = f"{issue_of(fix_run)}/{fix.name}"
            if problem:
                if fix not in self.unusable:
                    self.unusable[fix] = problem
                    self.log(f"{name} skipped: {problem}")
                continue
            for (run, script), result in zip(targets, results):
                issue = issue_of(run)
                if result["status"] != "ran":
                    self.log(f"{issue}/repro.py with {name}: {result['status']}; nothing recorded for this pair")
                    continue
                base = {c["name"]: c for c in self.baselines[script]["checks"]}
                slow = [c["name"] for c in result["checks"] if c["name"] in base and c["kind"] == "timeout"
                        and base[c["name"]]["kind"] != "timeout"]
                if slow:
                    self.log(f"{issue}/repro.py with {name}: {len(slow)} check(s) timed out with the fix but not "
                             "without it; not recorded (a time-out is not taken as an effect of the fix)")
                for c in result["checks"]:
                    if c["name"] not in base or c["name"] in slow:
                        continue
                    line = {"commit": self.commit, "date": self.date, "job": "cross-check",
                            "check": f"{issue}/{c['name']}", "run": run, "with_fix": name, "fix_run": fix_run,
                            "result": c["result"]}
                    if c["result"] == "bug":
                        line.update(kind=c["kind"], detail=c["detail"])
                    lines.append(line)
        # Keep the baselines and only the with-fix lines that differ from them.
        return lines_to_append([], lines)


def cross_check(root, sympy, out, commit, date, jobs=1, budget_seconds=240 * 60, timeout=DEFAULT_TIMEOUT,
                log=stderr, clock=time.monotonic):
    """Cross-check the runs not yet listed in state.json, writing one file per run to `out`.

    Return the list of (run, file) written, in order. Raises RuntimeError,
    before measuring or writing anything, when SymPy cannot be imported."""
    root, out = Path(root), Path(out)
    start = clock()
    preflight(sympy, timeout)
    runs = read_jsonl(root / "runs.jsonl")
    ready = published(root, runs, read_jsonl(root / "measurements.jsonl"))
    listed, todo = plan(runs, read_state(root), ready)
    waiting = [r for r in current_runs(runs).values() if r not in ready]
    if waiting:
        log(f"waiting for their publication lines: {', '.join(waiting)}")
    out.mkdir(parents=True, exist_ok=True)
    checker = CrossCheck(sympy, commit, date, jobs, timeout, log, clock, start + budget_seconds)
    written = []
    for n, run in enumerate(todo, 1):
        needed = pairs(root, run, listed)
        log(f"{run}: {len(needed)} pair(s) with {len(listed)} cross-checked run(s)")
        try:
            lines = checker.measure(needed)
        except OutOfTime:
            log(f"time budget used; {len(todo) - n + 1} run(s) left for the next job (the unfinished one discarded)")
            break
        path = out / f"{n:03d}-{run}.jsonl"
        partial = path.with_suffix(".part")
        partial.write_text("")
        append_jsonl(partial, lines)
        partial.rename(path)  # only a complete file ever has the name the record job reads
        written.append((run, path))
        listed.append(run)
    return written


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sympy", metavar="PATH", required=True, help="a SymPy git checkout (the clean tree)")
    parser.add_argument("--out", metavar="DIR", required=True, help="where to write one file of lines per run")
    parser.add_argument("--jobs", metavar="J", type=int, default=1, help="scripts run at a time (default 1)")
    parser.add_argument("--budget-minutes", metavar="M", type=float, default=240,
                        help="stop after this long, keeping only the runs finished (default 240)")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        commit = sympy_commit(args.sympy)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    try:
        written = cross_check(args.root, args.sympy, args.out, commit, date, args.jobs, args.budget_minutes * 60)
    except RuntimeError as e:
        print(e, file=sys.stderr)
        return 1
    for run, path in written:
        print(f"{run} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
