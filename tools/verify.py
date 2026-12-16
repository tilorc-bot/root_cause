#!/usr/bin/env python3
"""The full check of one entry, with no model involved.

    python verify.py ENTRY_DIR --sympy PATH --run RUN_ID [--commit SHA] [--date YYYY-MM-DD]
                     [--job check|rerun|cross-check] [--format 1|2|3] [--base-run RUN_ID --base-format 1|2|3]
                     [--timeout SECONDS] [--out FILE]

1. lint.py at the final stage, in entry format --format (default 3; give
   the format of the entry's run line), with --sympy when PATH is a git
   checkout;
2. when there is a repro.py, run it on the clean tree: it must run within
   the contract (status "ran");
3. verdict consistency: confirmed needs at least one BUG on the clean tree,
   already-fixed needs every check OK;
4. run the script with each fix in fixes/ applied alone (combined.diff is
   one of them): each must apply and run, with the same check names. What a
   fix does to the checks is recorded, not judged;
5. format 3: run every links/<N>.py the same way (clean tree, then each
   fix), and check each item of links.json against the results: duplicate
   and same-cause need a check of the item that fails on the clean tree;
   same-fix-only one that fails there and passes with a fix; already-fixed
   every check passing on the clean tree. Controls do not count.

Links added by a later run: --run is that run, --format 3, --base-run the run
that wrote the rest of the entry and --base-format its format. Only the
link scripts are run then (steps 1 and 5), and their with-fix lines name
the base run as fix_run.

Prints the problems (exit status 1), or when there are none, the
measurement lines for this entry as JSON lines on stdout or into --out: a
baseline line for every check, and a with-fix line where a fix changes a
check's (result, kind). A check of repro.py is named <issue>/<name>, a
check of links/<N>.py <issue>/links/<N>/<name>. It does not write
measurements.jsonl.

--commit defaults to `git rev-parse HEAD` in PATH (it is required when PATH
is not a git checkout); --date defaults to today (UTC); --job to check.
"""

import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import FORMATS, TESTED, lint  # noqa: E402
from run_checks import DEFAULT_TIMEOUT, run_checks  # noqa: E402
from tables import JOBS, check_name, control_name, lines_to_append  # noqa: E402

PARTS = ("own", "links")


def run_script(script, label, fixes, sympy, timeout, log):
    """Run one script on the clean tree and with each fix alone. Return (problems, results) where results maps
    None (the clean tree) and each fix file name to the run_checks result."""
    base = run_checks(script, sympy, timeout=timeout)
    log(f"{'' if label == 'repro.py' else label + ' on the '}clean tree: {summary(base)}")
    if base["status"] != "ran":
        return [f"{label} on the clean tree: {base['status']}: {p}" for p in base["problems"]], {}
    results, problems = {None: base}, []
    names = sorted(c["name"] for c in base["checks"])
    with_ = "with" if label == "repro.py" else f"{label} with"  # the messages for repro.py are as they were
    for fix in fixes:
        result = run_checks(script, sympy, [fix], timeout=timeout)
        log(f"{with_} {fix.name}: {summary(result)}")
        if result["status"] != "ran":
            problems += [f"{with_} {fix.name}: {result['status']}: {p}" for p in result["problems"]]
        elif sorted(c["name"] for c in result["checks"]) != names:
            problems.append(f"{with_} {fix.name}: the script printed different check names than on the clean tree")
        else:
            results[fix.name] = result
    return problems, results


def measure(entry, sympy, timeout=DEFAULT_TIMEOUT, log=print, entry_format=3, base_format=None, parts=PARTS):
    """Lint and run one entry. Return (problems, results, link_results): results maps None (the clean tree)
    and each fix file name to the run_checks result of repro.py; link_results maps each linked issue N to
    the same for links/N.py. `parts` says which to run: "own" (repro.py) and/or "links" (links/)."""
    entry, sympy = Path(entry), Path(sympy)
    problems = lint(entry, "final", sympy if (sympy / ".git").exists() else None, entry_format, base_format)
    if problems:
        return [f"lint: {p}" for p in problems], {}, {}
    verdict = json.loads((entry / "triage.json").read_text(encoding="utf-8"))["verdict"]
    fixes = sorted((entry / "fixes").glob("*.diff")) if (entry / "fixes").is_dir() else []
    results, link_results = {}, {}
    if "own" in parts and (entry / "repro.py").exists():
        problems, results = run_script(entry / "repro.py", "repro.py", fixes, sympy, timeout, log)
        if None in results:
            bugs = [c for c in results[None]["checks"] if c["result"] == "bug"]
            if verdict == "confirmed" and not bugs:
                problems.insert(0, "verdict is confirmed but every check is OK on the clean tree")
            if verdict == "already-fixed" and bugs:
                problems.insert(0, f"verdict is already-fixed but {len(bugs)} check(s) print BUG on the clean tree")
        elif problems:
            return problems, {}, {}
    if "links" in parts and entry_format == 3 and (entry / "links.json").is_file():
        items = json.loads((entry / "links.json").read_text(encoding="utf-8"))["links"]
        scripts = sorted((entry / "links").glob("*.py"), key=lambda p: int(p.stem)) if (entry / "links").is_dir() \
            else []
        found = []
        for script in scripts:
            p, r = run_script(script, f"links/{script.name}", fixes, sympy, timeout, log)
            found += p
            if None in r:
                link_results[int(script.stem)] = r
        if not found:
            found = relation_problems(items, link_results)
        problems += found
    return problems, results, link_results


def is_control(name):
    return control_name(name) is not None


def item_checks(items, names):
    """Which checks of one linked issue's script belong to which item. `items` are (index, item) for that
    issue, `names` the names of the checks its script printed. Return (owner, problems): owner maps the
    index of each item to the names of its non-control checks. With one item that needs a script, every
    check is that item's (with none, nothing is measured); otherwise each item takes the checks whose name begins with one of its `checks`
    and a colon, and every non-control check must be taken."""
    tested = [(i, item) for i, item in items if item["relation"] in TESTED]
    own = [n for n in names if not is_control(n)]
    if len(tested) <= 1 and not any("checks" in item for _, item in items):
        return ({tested[0][0]: own} if tested else {}), []
    owner, problems = {}, []
    for i, item in items:
        prefixes = item.get("checks", [])
        owner[i] = [n for n in own if ":" in n and n.split(":", 1)[0].strip() in prefixes]
        for prefix in prefixes:
            if not any(":" in n and n.split(":", 1)[0].strip() == prefix for n in names):
                problems.append(f"links.json: links[{i}] (issue {item['issue']}, {item['relation']}): no check of "
                                f"links/{item['issue']}.py is named {prefix!r} and a colon")
    taken = {n for checks in owner.values() for n in checks}
    for n in own:
        if n not in taken:
            problems.append(f"links/{items[0][1]['issue']}.py: check {n!r} belongs to no item of links.json (its "
                            "name must begin with one of an item's checks and a colon)")
    return owner, problems


def relation_problems(items, link_results):
    """The items of links.json whose relation the measurements contradict. link_results maps each linked issue
    to {None: clean-tree result, fix name: result}."""
    by_issue = {}
    for i, item in enumerate(items):
        by_issue.setdefault(item["issue"], []).append((i, item))
    problems = []
    for other, found in sorted(by_issue.items()):
        if other not in link_results:
            continue
        results = link_results[other]
        owner, p = item_checks(found, [c["name"] for c in results[None]["checks"]])
        problems += p
        clean = {c["name"]: c["result"] for c in results[None]["checks"]}
        with_fix = {fix: {c["name"]: c["result"] for c in r["checks"]} for fix, r in results.items() if fix}
        for i, item in found:
            relation, names = item["relation"], owner.get(i, [])
            if relation not in TESTED:
                continue
            where = f"links.json: links[{i}] (issue {other}, {relation})"
            listed = ", ".join(names)
            # A BUG of any kind on the clean tree, time-outs included, is a failure; with a fix, only OK passes.
            failing = [n for n in names if clean[n] == "bug"]
            if not names:
                problems.append(f"{where}: has no check in links/{other}.py other than controls")
            elif relation in ("duplicate", "same-cause") and not failing:
                problems.append(f"{where}: none of its checks fails on the clean tree (checks: {listed})")
            elif relation == "same-fix-only" and not any(r[n] == "ok" for n in failing for r in with_fix.values()):
                problems.append(f"{where}: none of its checks fails on the clean tree and passes with a fix "
                                f"(checks: {listed})")
            elif relation == "already-fixed" and failing:
                problems.append(f"{where}: check(s) fail on the clean tree: {', '.join(failing)}")
    return problems


def summary(result):
    bugs = sum(c["result"] == "bug" for c in result["checks"])
    return (f"{result['status']}, {len(result['checks'])} checks, {bugs} BUG, "
            f"{len(result['checks']) - bugs} OK, {result['seconds']} s")


def all_lines(issue, results, run, commit, date, job, linked=None, fix_run=None):
    """Every measured result as a measurement line, baseline first (not filtered). With `linked`, the results
    are those of links/<linked>.py; `fix_run` is the run that wrote the fixes (default: `run`)."""
    lines = []
    for fix, result in results.items():
        for c in result["checks"]:
            line = {"commit": commit, "date": date, "job": job, "check": check_name(issue, c["name"], linked),
                    "run": run}
            if fix is not None:
                line.update(with_fix=f"{issue}/{fix}", fix_run=fix_run or run)
            line["result"] = c["result"]
            if c["result"] == "bug":
                line.update(kind=c["kind"], detail=c["detail"])
            lines.append(line)
    return lines


def verify(entry, sympy, run, commit=None, date=None, job="check", timeout=DEFAULT_TIMEOUT, log=print,
           entry_format=3, base_run=None, base_format=None, parts=None):
    """Return (problems, measured, lines): `measured` is every result as a
    line, `lines` those to publish (all baseline lines, and with-fix lines
    whose (result, kind) differs from the baseline).

    `run` wrote the entry; or, with `base_run`, `run` wrote links.json and
    links/ and `base_run` (in `base_format`) the rest. `parts` is what to run,
    among "own" (repro.py, measured for the run that wrote it) and "links"
    (links/, measured for the run that wrote them); the default is both, or
    only "links" with `base_run`."""
    entry = Path(entry)
    for r in (run, base_run):
        if r is not None and not r.startswith(f"{entry.name}-"):
            return [f"run {r} is not a run of issue {entry.name}"], [], []
    if base_run is not None and entry_format != 3:
        return [f"a run with a base run writes links, so its format is 3, not {entry_format}"], [], []
    parts = parts or (("links",) if base_run else PARTS)
    if commit is None:
        r = subprocess.run(["git", "-C", str(sympy), "rev-parse", "HEAD"], capture_output=True, text=True)
        if r.returncode:
            return [f"{sympy} is not a git checkout: give --commit"], [], []
        commit = r.stdout.strip()
    date = date or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    problems, results, link_results = measure(entry, sympy, timeout, log, entry_format, base_format, parts)
    if problems:
        return problems, [], []
    issue, own_run = int(entry.name), base_run or run
    measured = all_lines(issue, results, own_run, commit, date, job)
    for other, r in link_results.items():
        measured += all_lines(issue, r, run, commit, date, job, linked=other, fix_run=own_run)
    return [], measured, lines_to_append([], measured)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("entry", metavar="ENTRY_DIR", help="the entry folder, named by issue number")
    parser.add_argument("--sympy", metavar="PATH", required=True, help="a SymPy source tree (git checkout or not)")
    parser.add_argument("--run", metavar="RUN_ID", required=True, help="id of the run that wrote the entry")
    parser.add_argument("--commit", metavar="SHA", help="the SymPy commit of PATH (default: git rev-parse HEAD)")
    parser.add_argument("--date", metavar="YYYY-MM-DD", help="date for the lines (default: today, UTC)")
    parser.add_argument("--job", choices=JOBS, default="check", help="job for the lines (default: check)")
    parser.add_argument("--format", type=int, choices=FORMATS, default=3, dest="entry_format",
                        help="entry format version, from the run line of the entry (default: 3)")
    parser.add_argument("--base-run", metavar="RUN_ID",
                        help="for links added by a later run (--run): the run that wrote the rest of the entry")
    parser.add_argument("--base-format", type=int, choices=FORMATS,
                        help="the format of --base-run (default: --format)")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, metavar="SECONDS",
                        help=f"hard timeout for each run of the script (default {DEFAULT_TIMEOUT})")
    parser.add_argument("--out", metavar="FILE", help="write the lines here instead of stdout")
    args = parser.parse_args(argv)
    problems, _, lines = verify(args.entry, args.sympy, args.run, args.commit, args.date, args.job,
                                args.timeout, log=lambda s: print(s, file=sys.stderr), entry_format=args.entry_format,
                                base_run=args.base_run, base_format=args.base_format)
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
