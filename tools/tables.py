#!/usr/bin/env python3
"""Read, validate and append to the two tables, runs.jsonl and measurements.jsonl.

    python tables.py validate [--root DIR]
    python tables.py append runs|measurements FILE [--root DIR]

validate checks every line of both tables, that every run and fix_run id
exists in runs.jsonl, that every run's issue has an entries/<issue>/ folder
and that every folder has a run. It also checks the analyses: every run has
its folder analyses/<issue>/<run id>/, every folder there belongs to a run,
each such folder's run.json equals its run's line and the folder passes
lint.py in its run's entry format; and each entries/<issue>/ (the default
entry) has a run.json naming a run of the issue and is the same, byte for
byte, as that run's analysis folder, run.json included. Neither kind of
folder is, or holds, a symbolic link. A run.json must itself be a valid run
line before it is compared with the log's. The issue's current
run is the one its entries/<issue>/run.json names, not necessarily its last
line in runs.jsonl.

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
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN_KEYS = ("id", "issue", "format", "steps", "codex", "image", "python",
            "pipeline_commit", "sympy_commit", "cache_commit", "date")
OPTIONAL_RUN_KEYS = ("engine",)  # absent means "codex"
ENGINES = ("codex", "claude")  # the tool that ran the session; "codex" holds that tool's version
RUN_FILE = "run.json"  # in every entry folder: that folder's run line, written by the publisher
ANALYSES = "analyses"  # analyses/<issue>/<run id>/: every run's entry, as it wrote it
FORMATS = (1, 2, 3)  # entry format versions; see tools/lint.py
STEP_NAMES = ("triage", "cause", "fix")
STEP_KEYS = ("model", "effort", "prompt", "seconds", "tokens")
JOBS = ("check", "rerun", "cross-check")
KINDS = ("wrong-result", "exception", "timeout")
RUN_ID = re.compile(r"([1-9][0-9]*)-\d{8}-\d{6}\Z")
CHECK = re.compile(r"([1-9][0-9]*)/[^\]/\n]{1,60}\Z")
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


def run_problems(run):
    """Problems with one runs.jsonl line, on its own."""
    if not isinstance(run, dict):
        return ["not a JSON object"]
    if not set(RUN_KEYS) <= set(run) <= set(RUN_KEYS + OPTIONAL_RUN_KEYS):
        return [f"keys must be exactly {', '.join(RUN_KEYS)}, and optionally {', '.join(OPTIONAL_RUN_KEYS)}"]
    problems = []
    if "engine" in run and run["engine"] not in ENGINES:
        problems.append(f"engine must be one of {', '.join(ENGINES)}")
    m = RUN_ID.match(run["id"]) if isinstance(run["id"], str) else None
    if not m:
        problems.append("id must look like <issue>-<YYYYMMDD>-<HHMMSS>")
    if type(run["issue"]) is not int or run["issue"] <= 0:
        problems.append("issue must be a positive integer")
    elif m and int(m.group(1)) != run["issue"]:
        problems.append("id does not start with the issue number")
    if run["format"] not in FORMATS or type(run["format"]) is not int:
        problems.append("format must be 1, 2 or 3")
    steps = run["steps"]
    if not isinstance(steps, dict) or not steps or not set(steps) <= set(STEP_NAMES):
        problems.append(f"steps must be a non-empty object with keys among {', '.join(STEP_NAMES)}")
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
        problems.append("check must look like <issue>/<name>")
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
    # A check line measures an entry with its own fixes; a cross-check, an entry with another issue's fixes.
    if "with_fix" in line and line["job"] == "check" and line["fix_run"] != line["run"]:
        problems.append("a check line with a fix must have fix_run equal to run")
    if "with_fix" in line and line["job"] == "cross-check" and line["fix_run"] == line["run"]:
        problems.append("a cross-check line must have a fix_run other than run")
    return problems


def validate(root=ROOT):
    """Return the problems with runs.jsonl, measurements.jsonl and their links to entries/ and analyses/."""
    root = Path(root)
    problems = []
    tables = {}
    for name in ("runs.jsonl", "measurements.jsonl"):
        try:
            tables[name] = read_jsonl(root / name)
        except ValueError as e:
            problems.append(str(e))
            tables[name] = []
    ids = set()
    for n, run in enumerate(tables["runs.jsonl"], 1):
        problems += [f"runs.jsonl line {n}: {p}" for p in run_problems(run)]
        run_id = run.get("id") if isinstance(run, dict) else None
        if isinstance(run_id, str):
            if run_id in ids:
                problems.append(f"runs.jsonl line {n}: duplicate id {run_id}")
            ids.add(run_id)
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
    good = [r for r in tables["runs.jsonl"] if not run_problems(r)]
    problems += analysis_problems(root, good)
    return problems


def engine(run):
    """The engine that ran the session of a run line: "codex" or "claude"."""
    return run.get("engine", "codex")


def folder_files(path):
    """{path relative to `path`: (bytes, executable)} for every file below the folder ({} when it is none)."""
    path = Path(path)
    if not path.is_dir():
        return {}
    return {p.relative_to(path).as_posix(): (p.read_bytes(), os.access(p, os.X_OK))
            for p in sorted(path.rglob("*")) if p.is_file()}


def links(path):
    """The symbolic links among `path` and everything below it, relative to `path` ("." for `path` itself), without
    following any: links to folders and dangling links included."""
    path = Path(path)
    if path.is_symlink():
        return ["."]
    found = []
    for top, dirs, files in os.walk(path):  # os.walk does not descend into a link to a folder
        for name in sorted(dirs + files):
            p = Path(top) / name
            if p.is_symlink():
                found.append(p.relative_to(path).as_posix())
    return sorted(found)


def link_problems(path):
    """Problems for the symbolic links of an entry or analysis folder, which holds regular files only."""
    return [f"{'the folder itself' if p == '.' else p}: a symbolic link (an entry holds regular files only)"
            for p in links(path)]


def analysis_folder(root, run):
    """analyses/<issue>/<run id>/: the entry as `run` wrote it."""
    return Path(root) / ANALYSES / str(run["issue"]) / run["id"]


def read_run_file(folder):
    """The JSON value of folder/run.json; None when it is missing or not JSON."""
    try:
        return json.loads((Path(folder) / RUN_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def run_file_problems(folder, run):
    """Problems with folder/run.json, which must hold the line of `run`."""
    if not (Path(folder) / RUN_FILE).is_file():
        return [f"{RUN_FILE}: missing"]
    data = read_run_file(folder)
    if not isinstance(data, dict) or data.get("id") != run["id"]:
        return [f"{RUN_FILE}: must be the line of run {run['id']}, but its id is "
                f"{data.get('id') if isinstance(data, dict) else None!r}"]
    # A valid run line first: Python's == takes true for 1 and 1.0 for 1, which a run line may not hold.
    found = run_problems(data)
    if found:
        return [f"{RUN_FILE}: {p}" for p in found]
    if data != run:
        return [f"{RUN_FILE}: differs from the line of run {run['id']} in runs.jsonl"]
    return []


def analysis_problems(root, runs, linted=()):
    """Problems with analyses/ and the run.json files, for the valid run lines `runs` (see validate). The analysis
    folders of the runs in `linted` are not linted here (the caller checks them otherwise)."""
    from lint import lint  # lint.py is in this folder; imported here, as only these checks need it

    root = Path(root)
    problems = []
    by_id = {r["id"]: r for r in runs}
    present = {}
    top = root / ANALYSES
    for issue_dir in sorted(top.iterdir()) if top.is_dir() else []:
        if issue_dir.is_symlink() or not issue_dir.is_dir() or not issue_dir.name.isdigit():
            problems.append(f"{ANALYSES}/{issue_dir.name}: not a folder named by an issue number")
            continue
        for folder in sorted(issue_dir.iterdir()):
            run = by_id.get(folder.name)
            if not folder.is_dir() or run is None or str(run["issue"]) != issue_dir.name:
                problems.append(f"{ANALYSES}/{issue_dir.name}/{folder.name}: no run of issue {issue_dir.name} "
                                "with this id in runs.jsonl")
            else:
                present[folder.name] = folder
    for run in runs:
        where = f"{ANALYSES}/{run['issue']}/{run['id']}/"
        if run["id"] not in present:
            problems.append(f"runs.jsonl: run {run['id']} has no {where} folder")
            continue
        found = link_problems(present[run["id"]]) or run_file_problems(present[run["id"]], run)
        if not found and run["id"] not in linted:
            found = lint(present[run["id"]], entry_format=run["format"])
        problems += [f"{where}: {p}" for p in found]
    entries = root / "entries"
    for entry in sorted(entries.iterdir(), key=lambda p: p.name) if entries.is_dir() else []:
        if not entry.is_dir() or not entry.name.isdigit() or int(entry.name) not in {r["issue"] for r in runs}:
            continue  # reported by validate
        found = link_problems(entry)  # folder_files below would read through a link
        if found:
            problems += [f"entries/{entry.name}/: {p}" for p in found]
            continue
        if not (entry / RUN_FILE).is_file():
            problems.append(f"entries/{entry.name}/: {RUN_FILE}: missing")
            continue
        data = read_run_file(entry)
        run = by_id.get(data.get("id")) if isinstance(data, dict) and isinstance(data.get("id"), str) else None
        if run is None or str(run["issue"]) != entry.name:
            problems.append(f"entries/{entry.name}/: {RUN_FILE}: does not name a run of issue {entry.name} in "
                            "runs.jsonl")
            continue
        found = run_file_problems(entry, run)
        problems += [f"entries/{entry.name}/: {p}" for p in found]
        if not found and run["id"] in present and folder_files(entry) != folder_files(present[run["id"]]):
            problems.append(f"entries/{entry.name}/: differs from {ANALYSES}/{entry.name}/{run['id']}/, the "
                            "analysis its run.json names")
    return problems


def read_state(root=ROOT):
    """Return state.json: the runs fully cross-checked against each other, and the SymPy commit last re-run."""
    path = Path(root) / "state.json"
    state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {"cross_checked_runs": list(state.get("cross_checked_runs", [])),
            "rerun_commit": state.get("rerun_commit")}


def write_state(root, state):
    (Path(root) / "state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def current_runs(runs, root=None):
    """Map each issue to the id of its current run: the run that wrote its default entry, which
    entries/<issue>/run.json names (in the catalogue at `root`). For an issue whose entry has no such run.json
    naming one of its runs (a catalogue from before run.json), and without `root`, the last line for the issue."""
    current = {run["issue"]: run["id"] for run in runs}
    if root is not None:
        ids = {(run["issue"], run["id"]) for run in runs}
        for issue in current:
            data = read_run_file(Path(root) / "entries" / str(issue))
            if isinstance(data, dict) and (issue, data.get("id")) in ids:
                current[issue] = data["id"]
    return current


def outcome(line):
    return line["result"], line.get("kind")


def baseline_status(measurements, runs=None, root=None):
    """Map each check to its last baseline line. With `runs`, only checks of each issue's current run (in the
    catalogue at `root`, see current_runs)."""
    current = set(current_runs(runs, root).values()) if runs is not None else None
    status = {}
    for line in measurements:
        if "with_fix" not in line and (current is None or line["run"] in current):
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
