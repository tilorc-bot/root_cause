#!/usr/bin/env python3
"""CI for a pull request that adds or replaces entries: re-measure and compare.

    python check_pr.py [--base REF] [--root DIR] [--work DIR] [--sympy-url URL] [--timeout SECONDS]

With --base (the target branch, e.g. origin/main):
  * runs.jsonl and measurements.jsonl may only gain lines at the end;
  * the changed entries are the entries/<issue>/ folders that differ from the
    merge base, and the entries of the issues whose run lines this pull
    request adds (a new run replaces the entry's run even when its files are
    unchanged); each one's run (the last line for its issue in runs.jsonl)
    must be one this pull request adds;
  * history/ only gains folders, each one the folder of a run that this
    pull request adds: no file of an existing history folder is changed or
    deleted, and none is added to it.
Without --base every entry is checked against every line.

Always: every run has its history/<issue>/<run id>/ folder, whose run.json
is that run's line and which passes lint.py in that run's entry format, and
each entries/<issue>/ (run.json included) is identical to the history folder
of its current run (tables.history_problems; also part of tables.py
validate).

For each changed entry, SymPy is checked out at its run's sympy_commit (one
blobless clone in --work, shared by all entries) and tools/verify.py checks
the entry, in the entry format of its run line; its problems fail. When the pull request also adds "check" job
lines for that run (it need not: they may be appended later), their (check,
with_fix, result) are compared with what was measured. A different result
fails; a different kind or detail is only reported, since timings vary. A
missing line fails too: every check needs a baseline line, and every fix
that changes a check's result needs a with-fix line.

Exit status 0 when everything matches, 1 otherwise.
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_checks import DEFAULT_TIMEOUT  # noqa: E402
from tables import ROOT, current_runs, history_problems, read_jsonl, run_problems  # noqa: E402
from verify import verify  # noqa: E402

SYMPY_URL = "https://github.com/sympy/sympy.git"


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def lines_at(root, rev, name):
    """The JSON lines of `name` at revision `rev` (empty if the file is not there)."""
    r = subprocess.run(["git", "show", f"{rev}:{name}"], cwd=root, capture_output=True, encoding="utf-8")
    if r.returncode:
        return []
    return [json.loads(line) for line in r.stdout.split("\n") if line]


def changed_issues(root, base):
    """Issue numbers of the entries/<issue>/ folders that differ between `base` and HEAD."""
    names = git("diff", "--name-only", base, "HEAD", "--", "entries/", cwd=root).split("\n")
    return sorted({int(p.split("/")[1]) for p in names if p.count("/") >= 2 and p.split("/")[1].isdigit()})


def history_changes(root, base, added_ids):
    """Failures for history/ between `base` and HEAD: only new folders, each of a run in `added_ids`."""
    failures = []
    lines = git("diff", "--name-status", "--no-renames", base, "HEAD", "--", "history/", cwd=root).split("\n")
    folders = set()
    for line in filter(None, lines):
        status, path = line.split("\t", 1)
        parts = path.split("/")
        if status != "A":
            failures.append(f"{path}: a file of history/ was changed or deleted (history folders are never changed)")
        elif len(parts) < 4:
            failures.append(f"{path}: not inside a folder history/<issue>/<run id>/")
        else:
            folders.add("/".join(parts[:3]))
    for folder in sorted(folders):
        if git("ls-tree", "--name-only", base, "--", folder + "/", cwd=root).strip():
            failures.append(f"{folder}/: files were added to an existing history folder (history folders are "
                            "never changed)")
        elif folder.split("/")[2] not in added_ids:
            failures.append(f"{folder}/: added, but its run is not one this pull request adds")
    return failures


def compare(published, measured):
    """Compare published lines with measured ones for one run. Return (failures, notes)."""
    got = {(m["check"], m.get("with_fix")): m for m in measured}
    baseline = {m["check"]: m for m in measured if "with_fix" not in m}
    failures, notes, seen = [], [], set()

    def name(key):
        return key[0] + (f" with {key[1]}" if key[1] else "")

    for line in published:
        key = line["check"], line.get("with_fix")
        seen.add(key)
        m = got.get(key)
        if m is None:
            failures.append(f"{name(key)}: published, but verify measured no such check or fix")
        elif m["result"] != line["result"]:
            failures.append(f"{name(key)}: published {line['result']}, measured {m['result']}")
        elif (m.get("kind"), m.get("detail")) != (line.get("kind"), line.get("detail")):
            notes.append(f"{name(key)}: published {line.get('kind')}: {line.get('detail')}; "
                         f"measured {m.get('kind')}: {m.get('detail')}")
    for key, m in got.items():
        if key in seen:
            continue
        if key[1] is None:
            failures.append(f"{name(key)}: measured {m['result']}, but no line was published")
        elif m["result"] != baseline[key[0]]["result"]:
            failures.append(f"{name(key)}: measured {m['result']} (baseline {baseline[key[0]]['result']}), "
                            "but no line was published")
    return failures, notes


def checkout_sympy(work, url, commit):
    """Check out `commit` in a blobless clone of SymPy under `work`; return its path."""
    clone = Path(work) / "sympy"
    if not clone.exists():
        git("clone", "--quiet", "--filter=blob:none", "--no-checkout", url, str(clone))
    if subprocess.run(["git", "-C", str(clone), "cat-file", "-e", f"{commit}^{{commit}}"],
                      capture_output=True).returncode:
        git("-C", str(clone), "fetch", "--quiet", "origin", commit)
    git("-C", str(clone), "checkout", "--quiet", "--detach", commit)
    return clone


def check(root, base=None, work=None, url=SYMPY_URL, timeout=DEFAULT_TIMEOUT, log=print):
    """Return (failures, notes) for the pull request at `root` against `base`."""
    root = Path(root)
    runs = read_jsonl(root / "runs.jsonl")
    measurements = read_jsonl(root / "measurements.jsonl")
    failures, notes = [], []
    if base is None:
        issues = sorted(int(p.name) for p in (root / "entries").iterdir() if p.is_dir() and p.name.isdigit())
        added_runs, added = runs, measurements
    else:
        base = git("merge-base", base, "HEAD", cwd=root).strip()
        issues = changed_issues(root, base)
        old_runs, old_measurements = lines_at(root, base, "runs.jsonl"), lines_at(root, base, "measurements.jsonl")
        for name, old, new in (("runs.jsonl", old_runs, runs), ("measurements.jsonl", old_measurements, measurements)):
            if new[:len(old)] != old:
                failures.append(f"{name}: existing lines were changed or removed (lines may only be appended)")
        added_runs, added = runs[len(old_runs):], measurements[len(old_measurements):]
        # A new run replaces an entry's run even when the entry's files did not change.
        issues = sorted(set(issues) | {r["issue"] for r in added_runs})
    current = current_runs(runs)
    by_id = {r["id"]: r for r in runs}
    added_ids = {r["id"] for r in added_runs}
    if base is not None:
        failures += history_changes(root, base, added_ids)
    # The history folder of a run whose entry is verified below is not linted again: it must equal the entry.
    verified = {current[i] for i in issues if i in current and (root / "entries" / str(i)).is_dir()}
    failures += history_problems(root, [r for r in runs if not run_problems(r)], linted=verified)
    todo = []
    for issue in issues:
        if not (root / "entries" / str(issue)).is_dir():
            notes.append(f"entries/{issue}/ was removed")
        elif issue not in current:
            failures.append(f"entries/{issue}/: no run for this issue in runs.jsonl")
        elif base is not None and current[issue] not in added_ids:
            failures.append(f"entries/{issue}/ changed, but its run {current[issue]} is not added by this pull request")
        else:
            todo.append((by_id[current[issue]]["sympy_commit"], issue, current[issue]))
    if todo:
        work = work or tempfile.mkdtemp(prefix="check_pr-")
    for commit, issue, run in sorted(todo):
        log(f"entries/{issue}/ (run {run}) on SymPy {commit}")
        sympy = checkout_sympy(work, url, commit)
        problems, measured, _ = verify(root / "entries" / str(issue), sympy, run, commit=commit, timeout=timeout,
                                       log=log, entry_format=by_id[run]["format"])
        failures += [f"entries/{issue}/: {p}" for p in problems]
        published = [m for m in added if m["job"] == "check" and m["run"] == run]
        if not problems and not published:
            notes.append(f"entries/{issue}/: no measurement lines added for run {run}; verified only")
        elif not problems:
            f, n = compare(published, measured)
            failures += [f"entries/{issue}/: {x}" for x in f]
            notes += [f"entries/{issue}/: {x}" for x in n]
    if not issues:
        log("no entries changed")
    return failures, notes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", metavar="REF", help="the branch the pull request targets, e.g. origin/main")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    parser.add_argument("--work", metavar="DIR", help="where to clone SymPy (default: a new temporary folder)")
    parser.add_argument("--sympy-url", default=SYMPY_URL, help="where to clone SymPy from (default: %(default)s)")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, metavar="SECONDS",
                        help=f"hard timeout for each run of a script (default {DEFAULT_TIMEOUT})")
    args = parser.parse_args(argv)
    failures, notes = check(args.root, args.base, args.work, args.sympy_url, args.timeout)
    for n in notes:
        print(f"note: {n}")
    for f in failures:
        print(f"FAIL: {f}")
    print(f"{len(failures)} failure(s), {len(notes)} note(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
