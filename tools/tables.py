#!/usr/bin/env python3
"""Read, validate and append to the two tables, runs.jsonl and measurements.jsonl.

    python tables.py validate [--root DIR]
    python tables.py append runs|measurements FILE [--root DIR]

validate checks every line of both tables, that every run and fix_run id
exists in runs.jsonl, that every base_run is an earlier run of the same issue
without a base_run of its own, that every run's issue has an
entries/<issue>/ folder and that every folder has a run.

append validates the lines in FILE (JSON lines) and appends them to the
table. For measurements only the lines the append rules select are added:

  * a baseline line (no with_fix) when its (result, kind) differs from the
    last baseline line for the same (check, run), or there is none;
  * a with-fix line when its (result, kind) differs from the baseline of the
    same check on the same commit (from FILE, or else recorded on that
    commit; it is an error when there is none), and the same line is not
    already the last one recorded for its (check, run, with_fix, fix_run).

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN_KEYS = ("id", "issue", "format", "steps", "codex", "image", "python",
            "pipeline_commit", "sympy_commit", "cache_commit", "date")
# A run that only adds links.json and links/ to a published entry also has base_run: the run that wrote the rest.
RUN_OPTIONAL = ("base_run",)
FORMATS = (1, 2, 3)  # entry format versions; see tools/lint.py
STEP_NAMES = ("triage", "cause", "fix", "links")
STEP_KEYS = ("model", "effort", "prompt", "seconds", "tokens")
JOBS = ("check", "rerun", "cross-check")
KINDS = ("wrong-result", "exception", "timeout")
RUN_ID = re.compile(r"([1-9][0-9]*)-\d{8}-\d{6}\Z")
# <issue>/<name> for a check of repro.py, <issue>/links/<N>/<name> for a check of links/<N>.py.
CHECK = re.compile(r"([1-9][0-9]*)/(?:links/([1-9][0-9]*)/)?([^\]/\n]{1,60})\Z")
FIX = re.compile(r"([1-9][0-9]*)/[a-z0-9][a-z0-9-]*\.diff\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")


def read_jsonl(path):
    """Return the lines of a JSON-lines file as a list of objects (a missing file is empty)."""
    path = Path(path)
    if not path.exists():
        return []
    rows = []
    # Split on "\n" only: str.splitlines() would also split inside a JSON string at U+2028 and the like.
    lines = path.read_text(encoding="utf-8").split("\n")
    if lines[-1] == "":
        lines.pop()
    for n, line in enumerate(lines, 1):
        try:
            rows.append(json.loads(line))
        except ValueError as e:
            raise ValueError(f"{path.name} line {n}: not valid JSON: {e}") from None
    return rows


def append_jsonl(path, rows):
    path = Path(path)
    missing_newline = path.exists() and path.stat().st_size and not path.read_bytes().endswith(b"\n")
    with open(path, "a", encoding="utf-8") as f:
        if missing_newline:
            f.write("\n")
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def is_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def is_number(value):
    return type(value) in (int, float) and value >= 0


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def parse_check(check):
    """(issue, linked issue or None, name) of a check name: <issue>/<name> or <issue>/links/<N>/<name>."""
    m = CHECK.match(check)
    if not m:
        raise ValueError(f"not a check name: {check!r}")
    return int(m.group(1)), (int(m.group(2)) if m.group(2) else None), m.group(3)


def is_link_check(check):
    """Whether a check name is that of a check in links/<N>.py (<issue>/links/<N>/<name>)."""
    return CHECK.match(check).group(2) is not None


def check_name(issue, name, linked=None):
    return f"{issue}/links/{linked}/{name}" if linked is not None else f"{issue}/{name}"


# A control: a check the author expects to pass, named "control, ..." or "example 4: control, ...". A leading
# marker is tried first, so "control: control, x" is a control of no example.
CONTROL = re.compile(r"control(?=[:,\s])[:,]?\s*", re.I)
EXAMPLE_CONTROL = re.compile(r"(?P<ex>[^:]*):\s*control(?=[:,\s])[:,]?\s*", re.I)


def example_of(name):
    """The example a check belongs to: the part of its name before the first colon ("example 4: pole inside erf"
    and "example 4:pole" belong to "example 4"); None for a name without one, or a control without one."""
    if CONTROL.match(name):
        return None
    return (name.split(":", 1)[0].strip() or None) if ":" in name else None


def control_name(name):
    """For a check named as a control, its name without the word and its separator ("control, x" and
    "control: x" give "x", "example 4: control, x" gives "example 4: x"); None for any other check."""
    m = CONTROL.match(name)
    if m:
        return name[m.end():]
    m = EXAMPLE_CONTROL.match(name)
    return f'{m["ex"].strip()}: {name[m.end():]}' if m else None


def run_problems(run):
    """Problems with one runs.jsonl line, on its own."""
    if not isinstance(run, dict):
        return ["not a JSON object"]
    if not set(RUN_KEYS) <= set(run) <= set(RUN_KEYS + RUN_OPTIONAL):
        return [f"keys must be exactly {', '.join(RUN_KEYS)}, and optionally {', '.join(RUN_OPTIONAL)}"]
    problems = []
    m = RUN_ID.match(run["id"]) if isinstance(run["id"], str) else None
    if not m:
        problems.append("id must look like <issue>-<YYYYMMDD>-<HHMMSS>")
    if type(run["issue"]) is not int or run["issue"] <= 0:
        problems.append("issue must be a positive integer")
    elif m and int(m.group(1)) != run["issue"]:
        problems.append("id does not start with the issue number")
    if run["format"] not in FORMATS or type(run["format"]) is not int:
        problems.append("format must be 1, 2 or 3")
    links_only = "base_run" in run
    if links_only:
        b = RUN_ID.match(run["base_run"]) if isinstance(run["base_run"], str) else None
        if not b:
            problems.append("base_run must be a run id")
        elif m and b.group(1) != m.group(1):
            problems.append("base_run is a run of another issue")
        elif run["base_run"] == run["id"]:
            problems.append("base_run is the run itself")
        if run["format"] != 3:
            problems.append("a run with base_run must have format 3")
    names = ("links",) if links_only else STEP_NAMES if run["format"] == 3 else STEP_NAMES[:3]
    steps = run["steps"]
    if not isinstance(steps, dict) or not steps or not set(steps) <= set(names):
        problems.append(f"steps must be a non-empty object with keys among {', '.join(names)}"
                        + (" (a run with base_run has only the links step)" if links_only else ""))
    else:
        for name, step in steps.items():
            if not isinstance(step, dict) or set(step) != set(STEP_KEYS):
                problems.append(f"steps.{name} must have exactly the keys {', '.join(STEP_KEYS)}")
                continue
            for key in ("model", "effort", "prompt"):
                if not nonempty_str(step[key]):
                    problems.append(f"steps.{name}.{key} must be a non-empty string")
            if step["seconds"] is not None and not is_number(step["seconds"]):
                problems.append(f"steps.{name}.seconds must be a non-negative number or null")
            tokens = step["tokens"]
            if tokens is not None and not (isinstance(tokens, dict) and all(
                    type(v) is int and v >= 0 for v in tokens.values())):
                problems.append(f"steps.{name}.tokens must be an object of non-negative integers, or null")
    if not nonempty_str(run["codex"]):
        problems.append("codex must be a non-empty string")
    for key in ("image", "python"):
        if run[key] is not None and not nonempty_str(run[key]):
            problems.append(f"{key} must be a non-empty string or null")
    for key in ("pipeline_commit", "sympy_commit", "cache_commit"):
        value = run[key]
        if not (value is None and key != "sympy_commit") and not (isinstance(value, str) and COMMIT.match(value)):
            problems.append(f"{key} must be a 40-character commit id" + ("" if key == "sympy_commit" else " or null"))
    if not is_date(run["date"]):
        problems.append("date must be YYYY-MM-DD")
    return problems


def measurement_problems(line):
    """Problems with one measurements.jsonl line, on its own."""
    if not isinstance(line, dict):
        return ["not a JSON object"]
    keys = {"commit", "date", "job", "check", "run", "result"}
    if "with_fix" in line or "fix_run" in line:
        keys |= {"with_fix", "fix_run"}
    if line.get("result") == "bug":
        keys |= {"kind", "detail"}
    if set(line) != keys:
        return [f"keys must be exactly {', '.join(sorted(keys))}"]
    problems = []
    if not (isinstance(line["commit"], str) and COMMIT.match(line["commit"])):
        problems.append("commit must be a 40-character commit id")
    if not is_date(line["date"]):
        problems.append("date must be YYYY-MM-DD")
    if line["job"] not in JOBS:
        problems.append(f"job must be one of {', '.join(JOBS)}")
    if not (isinstance(line["check"], str) and CHECK.match(line["check"])):
        problems.append("check must look like <issue>/<name> or <issue>/links/<N>/<name>")
    elif parse_check(line["check"])[1] == parse_check(line["check"])[0]:
        problems.append("a check of links/<N>.py must name another issue than its own")
    for key in ("run", "fix_run"):
        if key in line and not (isinstance(line[key], str) and RUN_ID.match(line[key])):
            problems.append(f"{key} must be a run id")
    if "with_fix" in line and not (isinstance(line["with_fix"], str) and FIX.match(line["with_fix"])):
        problems.append("with_fix must look like <issue>/<name>.diff")
    if line["result"] not in ("ok", "bug"):
        problems.append("result must be ok or bug")
    elif line["result"] == "bug":
        if line["kind"] not in KINDS:
            problems.append(f"kind must be one of {', '.join(KINDS)}")
        if not nonempty_str(line["detail"]):
            problems.append("detail must be a non-empty string")
    if problems:
        return problems
    if line["check"].split("/")[0] != line["run"].split("-")[0]:
        problems.append("check and run are for different issues")
    if "with_fix" in line and line["with_fix"].split("/")[0] != line["fix_run"].split("-")[0]:
        problems.append("with_fix and fix_run are for different issues")
    if ("with_fix" in line and is_link_check(line["check"])
            and line["with_fix"].split("/")[0] != line["check"].split("/")[0]):
        problems.append("a check of links/<N>.py is measured only with its own entry's fixes")
    return problems


def validate(root=ROOT):
    """Return the problems with runs.jsonl, measurements.jsonl and their links to entries/."""
    root = Path(root)
    problems = []
    tables = {}
    for name in ("runs.jsonl", "measurements.jsonl"):
        try:
            tables[name] = read_jsonl(root / name)
        except ValueError as e:
            problems.append(str(e))
            tables[name] = []
    ids, bases = set(), set()  # bases: the ids of earlier runs without base_run
    for n, run in enumerate(tables["runs.jsonl"], 1):
        found = run_problems(run)
        problems += [f"runs.jsonl line {n}: {p}" for p in found]
        run_id = run.get("id") if isinstance(run, dict) else None
        if not found and "base_run" in run and run["base_run"] not in bases:
            problems.append(f"runs.jsonl line {n}: base_run {run['base_run']} is not an earlier run without "
                            "base_run")
        if isinstance(run_id, str):
            if run_id in ids:
                problems.append(f"runs.jsonl line {n}: duplicate id {run_id}")
            ids.add(run_id)
            if not found and "base_run" not in run:
                bases.add(run_id)
    for n, line in enumerate(tables["measurements.jsonl"], 1):
        found = measurement_problems(line)
        problems += [f"measurements.jsonl line {n}: {p}" for p in found]
        if not found:
            for key in ("run", "fix_run"):
                if key in line and line[key] not in ids:
                    problems.append(f"measurements.jsonl line {n}: {key} {line[key]} is not in runs.jsonl")
    run_issues = {r["issue"] for r in tables["runs.jsonl"] if isinstance(r, dict) and type(r.get("issue")) is int}
    entries = root / "entries"
    folders = {p.name for p in entries.iterdir() if p.is_dir()} if entries.is_dir() else set()
    for issue in sorted(run_issues):
        if str(issue) not in folders:
            problems.append(f"runs.jsonl: issue {issue} has a run but no entries/{issue}/ folder")
    for name in sorted(folders):
        if not name.isdigit() or int(name) not in run_issues:
            problems.append(f"entries/{name}/: no run for this folder in runs.jsonl")
    return problems


def read_state(root=ROOT):
    """Return state.json: the runs fully cross-checked against each other, and the SymPy commit last re-run."""
    path = Path(root) / "state.json"
    state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {"cross_checked_runs": list(state.get("cross_checked_runs", [])),
            "rerun_commit": state.get("rerun_commit")}


def write_state(root, state):
    (Path(root) / "state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def current_runs(runs):
    """Map each issue to the id of its current run: the last line for the issue without base_run (the run that
    wrote the entry; a line with base_run only added links to it)."""
    return {run["issue"]: run["id"] for run in runs if "base_run" not in run}


def current_links_runs(runs):
    """Map each issue whose entry has links to the id of the run that wrote them: the last line with base_run
    equal to the issue's current run, else the current run itself when it is format 3. A run whose base_run is
    no longer current is stale and ignored."""
    current = current_runs(runs)
    out = {run["issue"]: run["id"] for run in runs if run["id"] == current.get(run["issue"]) and run["format"] >= 3}
    for run in runs:
        if "base_run" in run and current.get(run["issue"]) == run["base_run"]:
            out[run["issue"]] = run["id"]
    return out


def is_current(line, current, links):
    """Whether a measurement line is of the current version of its check: a check of repro.py measured for
    its issue's current run, or a check of links/<N>.py measured for the run that wrote the current links."""
    issue, linked, _ = parse_check(line["check"])
    return line["run"] == (current if linked is None else links).get(issue)


def outcome(line):
    return line["result"], line.get("kind")


def baseline_status(measurements, runs=None):
    """Map each check to its last baseline line. With `runs`, only the current checks (see is_current)."""
    current = current_runs(runs) if runs is not None else None
    links = current_links_runs(runs) if runs is not None else None
    status = {}
    for line in measurements:
        if "with_fix" not in line and (current is None or is_current(line, current, links)):
            status[line["check"]] = line
    return status


def lines_to_append(existing, candidates):
    """Return the candidate measurement lines to append to `existing`, in order, under the append rules.

    Raises ValueError for a with-fix candidate with no baseline on its commit,
    neither among the candidates nor in `existing`."""
    last_baseline = {}  # (check, run) -> last baseline line
    last_with_fix = {}  # (check, run, with_fix, fix_run) -> last with-fix line
    for line in existing:
        if "with_fix" in line:
            last_with_fix[line["check"], line["run"], line["with_fix"], line["fix_run"]] = line
        else:
            last_baseline[line["check"], line["run"]] = line
    # A with-fix line is compared with the baseline on the same commit: the one in
    # the batch, or else the last one recorded on that commit. There is no guessing.
    same_commit = {(m["check"], m["run"], m["commit"]): m for m in existing if "with_fix" not in m}
    same_commit.update({(c["check"], c["run"], c["commit"]): c for c in candidates if "with_fix" not in c})
    added = []
    for line in candidates:
        if "with_fix" not in line:
            key = line["check"], line["run"]
            if key not in last_baseline or outcome(last_baseline[key]) != outcome(line):
                added.append(line)
                last_baseline[key] = line
            continue
        base = same_commit.get((line["check"], line["run"], line["commit"]))
        if base is None:
            raise ValueError(f"no baseline for {line['check']} (run {line['run']}) on commit {line['commit']}: "
                             "give the baseline measured with the with-fix line")
        if outcome(base) == outcome(line):
            continue
        key = line["check"], line["run"], line["with_fix"], line["fix_run"]
        if key in last_with_fix and outcome(last_with_fix[key]) == outcome(line):
            continue
        added.append(line)
        last_with_fix[key] = line
    return added


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="check both tables and their links to entries/")
    append = sub.add_parser("append", help="validate lines from FILE and append them to a table")
    append.add_argument("table", choices=("runs", "measurements"))
    append.add_argument("file", metavar="FILE", help="JSON lines to append")
    args = parser.parse_args(argv)
    root = Path(args.root)

    if args.command == "validate":
        problems = validate(root)
        for p in problems:
            print(p)
        return 1 if problems else 0

    path = root / f"{args.table}.jsonl"
    if not Path(args.file).is_file():
        print(f"{args.file}: no such file")
        return 1
    rows = read_jsonl(args.file)
    check = run_problems if args.table == "runs" else measurement_problems
    problems = [f"{args.file} line {n}: {p}" for n, row in enumerate(rows, 1) for p in check(row)]
    if not problems:
        # Run ids must be new in runs.jsonl, and must already be there for measurements.
        ids = {r["id"] for r in read_jsonl(root / "runs.jsonl")}
        for n, row in enumerate(rows, 1):
            if args.table == "runs":
                if row["id"] in ids:
                    problems.append(f"{args.file} line {n}: run {row['id']} is already in runs.jsonl")
                ids.add(row["id"])
                continue
            for key in ("run", "fix_run"):
                if key in row and row[key] not in ids:
                    problems.append(f"{args.file} line {n}: {key} {row[key]} is not in runs.jsonl")
    if problems:
        for p in problems:
            print(p)
        return 1
    if args.table == "measurements":
        try:
            rows = lines_to_append(read_jsonl(path), rows)
        except ValueError as e:
            print(e)
            return 1
    append_jsonl(path, rows)
    print(f"appended {len(rows)} line(s) to {path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
