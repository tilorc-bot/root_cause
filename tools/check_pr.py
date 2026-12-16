#!/usr/bin/env python3
"""CI for a pull request that adds or replaces entries: re-measure and compare.

    python check_pr.py [--base REF] [--root DIR] [--work DIR] [--sympy-url URL] [--timeout SECONDS]

With --base (the target branch, e.g. origin/main):
  * runs.jsonl and measurements.jsonl may only gain lines at the end;
  * the changed entries are the entries/<issue>/ folders that differ from the
    merge base, and the entries of the issues whose run lines this pull
    request adds (a new run replaces the entry's run even when its files are
    unchanged);
  * a pull request that adds a run with base_run (links added to a published
    entry) adds no other run for that issue; base_run must be the issue's
    current run, and only links.json and links/ may change in the entry;
  * otherwise each changed entry's run (the last line for its issue without
    base_run) must be one this pull request adds.
Without --base every entry is checked against every line.

For each changed entry, SymPy is checked out at the sympy_commit of the run
being checked (one blobless clone in --work, shared by all entries) and
tools/verify.py checks the entry, in the entry format of its run line; its
problems fail. For links added by a run with base_run, only links/ is run,
at that run's sympy_commit; without --base, such an entry is checked in two
parts, its own checks at its base run's commit and its links at theirs.
When the pull request also adds "check" job lines for the run checked (it
need not: they may be appended later), their (check, with_fix, result) are
compared with what was measured. A different result fails; a different kind
or detail is only reported, since timings vary. A missing line fails too:
every check needs a baseline line, and every fix that changes a check's
result needs a with-fix line.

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
from tables import ROOT, current_links_runs, current_runs, is_link_check, read_jsonl  # noqa: E402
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


def changed_files(root, base):
    """Map the issue number of each entries/<issue>/ folder that differs between `base` and HEAD to the paths
    that differ in it, relative to the folder."""
    names = git("diff", "--name-only", "--no-renames", base, "HEAD", "--", "entries/", cwd=root).split("\n")
    out = {}
    for p in names:
        if p.count("/") >= 2 and p.split("/")[1].isdigit():
            out.setdefault(int(p.split("/")[1]), []).append(p.split("/", 2)[2])
    return out


def changed_issues(root, base):
    """Issue numbers of the entries/<issue>/ folders that differ between `base` and HEAD."""
    return sorted(changed_files(root, base))


def is_links_file(path):
    """Whether a path inside an entry folder is links.json or in links/: what a run with base_run writes."""
    return path == "links.json" or path.startswith("links/")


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
    changed = {}
    if base is None:
        issues = sorted(int(p.name) for p in (root / "entries").iterdir() if p.is_dir() and p.name.isdigit())
        added_runs, added = runs, measurements
    else:
        base = git("merge-base", base, "HEAD", cwd=root).strip()
        changed = changed_files(root, base)
        issues = sorted(changed)
        old_runs, old_measurements = lines_at(root, base, "runs.jsonl"), lines_at(root, base, "measurements.jsonl")
        for name, old, new in (("runs.jsonl", old_runs, runs), ("measurements.jsonl", old_measurements, measurements)):
            if new[:len(old)] != old:
                failures.append(f"{name}: existing lines were changed or removed (lines may only be appended)")
        added_runs, added = runs[len(old_runs):], measurements[len(old_measurements):]
        # A new run replaces an entry's run even when the entry's files did not change.
        issues = sorted(set(issues) | {r["issue"] for r in added_runs})
    current, links = current_runs(runs), current_links_runs(runs)
    by_id = {r["id"]: r for r in runs}
    added_ids = {r["id"] for r in added_runs}
    todo = []  # (commit, issue, run checked, verify's keyword arguments)
    for issue in issues:
        own, link = current.get(issue), links.get(issue)
        added_links = [r["id"] for r in added_runs if r["issue"] == issue and "base_run" in r]
        others = [r["id"] for r in added_runs if r["issue"] == issue and "base_run" not in r]
        if not (root / "entries" / str(issue)).is_dir():
            notes.append(f"entries/{issue}/ was removed")
        elif own is None:
            failures.append(f"entries/{issue}/: no run for this issue in runs.jsonl")
        elif base is not None and added_links:
            # Links added to a published entry: nothing else in the entry may change.
            run = added_links[-1]
            if others:
                failures.append(f"entries/{issue}/: run {run} adds links, so this pull request may add no other run "
                                f"for issue {issue} ({', '.join(others)})")
            elif link != run:
                failures.append(f"entries/{issue}/: run {run} adds links to run {by_id[run]['base_run']}, which is not "
                                f"the current run of issue {issue} ({own})")
            else:
                bad = [p for p in changed.get(issue, []) if not is_links_file(p)]
                failures += [f"entries/{issue}/{p}: changed, but run {run} only adds links (links.json and links/)"
                             for p in bad]
                if not bad:
                    todo.append((by_id[run]["sympy_commit"], issue, run,
                                 dict(base_run=own, base_format=by_id[own]["format"])))
        elif base is not None and own not in added_ids:
            failures.append(f"entries/{issue}/ changed, but its run {own} is not added by this pull request")
        elif link is None or link == own:
            todo.append((by_id[own]["sympy_commit"], issue, own, dict(entry_format=by_id[own]["format"])))
        else:
            # Without --base: an entry whose links a later run added, in two parts.
            fmt = by_id[own]["format"]
            todo.append((by_id[own]["sympy_commit"], issue, own,
                         dict(run=link, base_run=own, base_format=fmt, parts=("own",))))
            todo.append((by_id[link]["sympy_commit"], issue, link, dict(base_run=own, base_format=fmt)))
    if todo:
        work = work or tempfile.mkdtemp(prefix="check_pr-")
    for commit, issue, run, kwargs in sorted(todo, key=lambda t: t[:3]):
        log(f"entries/{issue}/ (run {run}) on SymPy {commit}")
        sympy = checkout_sympy(work, url, commit)
        kwargs = dict(dict(run=run, entry_format=3), **kwargs)
        problems, measured, _ = verify(root / "entries" / str(issue), sympy, commit=commit, timeout=timeout,
                                       log=log, **kwargs)
        failures += [f"entries/{issue}/: {p}" for p in problems]
        # The lines of this check: those of the run checked, of the kinds of check it ran.
        parts = kwargs.get("parts") or (("links",) if "base_run" in kwargs else ("own", "links"))
        published = [m for m in added if m["job"] == "check" and m["run"] == run
                     and ("links" if is_link_check(m["check"]) else "own") in parts]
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
