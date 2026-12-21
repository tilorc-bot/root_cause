#!/usr/bin/env python3
"""The full check of one entry, with no model involved.

    python verify.py ENTRY_DIR --sympy PATH --run RUN_ID [--commit SHA] [--date YYYY-MM-DD]
                     [--job check|rerun|cross-check] [--format 1|2|3] [--timeout SECONDS] [--out FILE]

1. lint.py at the final stage, in entry format --format (give the format of
   the entry's run line; default: the environment variable ENTRY_FORMAT when
   it is set, otherwise the newest, 3), with --sympy when PATH is a git
   checkout;
2. when there is a repro.py, run it on the clean tree: it must run within
   the contract (status "ran");
3. verdict consistency: confirmed needs at least one BUG on the clean tree,
   already-fixed needs every check OK;
4. run the script with each fix in fixes/ applied alone (combined.diff is
   one of them): each must apply and run, with the same check names. What a
   fix does to the checks is recorded, not judged.

RUN_ID must be the run that wrote the folder: the folder's run.json, when
it has one, must name it, and an analysis folder is named by it.

Prints the problems (exit status 1), or when there are none, the
measurement lines for this entry as JSON lines on stdout or into --out: a
baseline line for every check, and a with-fix line where a fix changes a
check's (result, kind). It does not write measurements.jsonl.

--commit defaults to `git rev-parse HEAD` in PATH (it is required when PATH
is not a git checkout); --date defaults to today (UTC); --job to check.
"""

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import format_option, lint  # noqa: E402
from run_checks import DEFAULT_TIMEOUT, run_checks  # noqa: E402
from tables import JOBS, RUN_FILE, lines_to_append, read_run_file  # noqa: E402


def measure(entry, sympy, timeout=DEFAULT_TIMEOUT, log=print, entry_format=2):
    """Lint and run one entry. Return (problems, results) where results maps
    None (the clean tree) and each fix file name to the run_checks result."""
    entry, sympy = Path(entry), Path(sympy)
    problems = lint(entry, "final", sympy if (sympy / ".git").exists() else None, entry_format)
    if problems:
        return [f"lint: {p}" for p in problems], {}
    verdict = json.loads((entry / "triage.json").read_text(encoding="utf-8"))["verdict"]
    if not (entry / "repro.py").exists():
        return [], {}
    repro = entry / "repro.py"
    base = run_checks(repro, sympy, timeout=timeout)
    log(f"clean tree: {summary(base)}")
    if base["status"] != "ran":
        return [f"repro.py on the clean tree: {base['status']}: {p}" for p in base["problems"]], {}
    results = {None: base}
    problems = []
    bugs = [c for c in base["checks"] if c["result"] == "bug"]
    if verdict == "confirmed" and not bugs:
        problems.append("verdict is confirmed but every check is OK on the clean tree")
    if verdict == "already-fixed" and bugs:
        problems.append(f"verdict is already-fixed but {len(bugs)} check(s) print BUG on the clean tree")
    names = [c["name"] for c in base["checks"]]
    fixes = sorted((entry / "fixes").glob("*.diff")) if (entry / "fixes").is_dir() else []
    for fix in fixes:
        result = run_checks(repro, sympy, [fix], timeout=timeout)
        log(f"with {fix.name}: {summary(result)}")
        if result["status"] != "ran":
            problems += [f"with {fix.name}: {result['status']}: {p}" for p in result["problems"]]
        elif sorted(c["name"] for c in result["checks"]) != sorted(names):
            problems.append(f"with {fix.name}: the script printed different check names than on the clean tree")
        else:
            results[fix.name] = result
    return problems, results


def summary(result):
    bugs = sum(c["result"] == "bug" for c in result["checks"])
    return (f"{result['status']}, {len(result['checks'])} checks, {bugs} BUG, "
            f"{len(result['checks']) - bugs} OK, {result['seconds']} s")


def all_lines(issue, results, run, commit, date, job):
    """Every measured result as a measurement line, baseline first (not filtered)."""
    lines = []
    for fix, result in results.items():
        for c in result["checks"]:
            line = {"commit": commit, "date": date, "job": job, "check": f"{issue}/{c['name']}", "run": run}
            if fix is not None:
                line.update(with_fix=f"{issue}/{fix}", fix_run=run)
            line["result"] = c["result"]
            if c["result"] == "bug":
                line.update(kind=c["kind"], detail=c["detail"])
            lines.append(line)
    return lines


def verify(entry, sympy, run, commit=None, date=None, job="check", timeout=DEFAULT_TIMEOUT, log=print,
           entry_format=2):
    """Return (problems, measured, lines): `measured` is every result as a
    line, `lines` those to publish (all baseline lines, and with-fix lines
    whose (result, kind) differs from the baseline)."""
    entry = Path(entry)
    # The folder is entries/<issue>/ or an analysis folder, analyses/<issue>/<run id>/.
    issue = entry.name.split("-")[0] if re.fullmatch(r"[0-9]+-[0-9]{8}-[0-9]{6}", entry.name) else entry.name
    if not run.startswith(f"{issue}-"):
        return [f"run {run} is not a run of issue {issue}"], [], []
    if issue != entry.name and entry.name != run:
        return [f"{entry.name} is the analysis folder of another run than {run}"], [], []
    # A published folder names its run in run.json (a folder of a session that is still running has none yet).
    if (entry / RUN_FILE).exists():
        named = read_run_file(entry)
        named = named.get("id") if isinstance(named, dict) else None
        if named != run:
            return [f"{RUN_FILE} names run {named!r}, not {run}"], [], []
    if commit is None:
        r = subprocess.run(["git", "-C", str(sympy), "rev-parse", "HEAD"], capture_output=True, text=True)
        if r.returncode:
            return [f"{sympy} is not a git checkout: give --commit"], [], []
        commit = r.stdout.strip()
    date = date or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    problems, results = measure(entry, sympy, timeout, log, entry_format)
    if problems:
        return problems, [], []
    measured = all_lines(int(issue), results, run, commit, date, job)
    return [], measured, lines_to_append([], measured)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("entry", metavar="ENTRY_DIR",
                        help="the entry folder, named by issue number (or by run id, in analyses/)")
    parser.add_argument("--sympy", metavar="PATH", required=True, help="a SymPy source tree (git checkout or not)")
    parser.add_argument("--run", metavar="RUN_ID", required=True, help="id of the run that wrote the entry")
    parser.add_argument("--commit", metavar="SHA", help="the SymPy commit of PATH (default: git rev-parse HEAD)")
    parser.add_argument("--date", metavar="YYYY-MM-DD", help="date for the lines (default: today, UTC)")
    parser.add_argument("--job", choices=JOBS, default="check", help="job for the lines (default: check)")
    format_option(parser)
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, metavar="SECONDS",
                        help=f"hard timeout for each run of the script (default {DEFAULT_TIMEOUT})")
    parser.add_argument("--out", metavar="FILE", help="write the lines here instead of stdout")
    args = parser.parse_args(argv)
    problems, _, lines = verify(args.entry, args.sympy, args.run, args.commit, args.date, args.job,
                                args.timeout, log=lambda s: print(s, file=sys.stderr), entry_format=args.entry_format)
    for p in problems:
        print(p)
    if problems:
        return 1
    text = "".join(json.dumps(line, ensure_ascii=False) + "\n" for line in lines)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
