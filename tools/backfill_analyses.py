#!/usr/bin/env python3
"""Recover every run's entry folder from git history into analyses/<issue>/<run id>/.

    python backfill_analyses.py [--root DIR] [--rev REV] [--check]

Each publication was one commit on the first-parent history of main that
appended its run's line to runs.jsonl and added or replaced
entries/<issue>/. For every line of runs.jsonl this finds the commit that
appended it, and takes entries/<issue>/ as that commit left it, provided
the run is the last line for its issue there (so the folder is that run's);
for a run published with its analysis folder, that folder.
To a folder without run.json it adds one, the run's line from runs.jsonl
as it is written there; a run.json published with the folder is kept as
published, byte for byte, when it holds the run's line. It also writes run.json into each entries/<issue>/ that has none
(the line of the issue's last run, whose entry it is, since before run.json
a publication always replaced the default entry).

Without --check it writes the folders that are missing and leaves existing
ones alone. With --check it writes nothing and compares instead: every
analysis folder must hold exactly the recovered files, byte for byte, and
each entries/<issue>/ must equal the analysis folder of its current run.
A run that cannot be recovered is reported, never invented.

Exit status 0 when every run was recovered (and, with --check, everything
matches), 1 otherwise. --root is the catalogue repository, a git checkout
(default: the folder above tools/); --rev the commit whose history is read
(default HEAD).
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import ANALYSES, ROOT, RUN_FILE, current_runs, folder_files, read_jsonl, run_problems  # noqa: E402


def git(root, *args, binary=False):
    out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout
    return out if binary else out.decode("utf-8")


def raw_lines(data):
    """The lines of a JSON-lines file's text, verbatim, split on "\\n" only."""
    lines = data.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def publications(root, rev="HEAD"):
    """Map each run id to the commit on the first-parent history of `rev` that appended its line, and
    return (that map, problems). A commit that changes existing lines of runs.jsonl is a problem."""
    commits = git(root, "log", "--first-parent", "--reverse", "--format=%H", rev, "--", "runs.jsonl").split()
    found, problems, prev = {}, [], []
    for commit in commits:
        r = subprocess.run(["git", "-C", str(root), "show", f"{commit}:runs.jsonl"], capture_output=True)
        rows = [json.loads(x) for x in raw_lines(r.stdout.decode("utf-8"))] if r.returncode == 0 else []
        if rows[:len(prev)] != prev:
            problems.append(f"commit {commit[:10]} changes existing lines of runs.jsonl")
        for row in rows[len(prev):]:
            found.setdefault(row["id"], (commit, rows))
        prev = rows
    return found, problems


def entry_at(root, commit, prefix):
    """{relative path: (bytes, executable)} of the folder `prefix` (ending in "/") at `commit`; ValueError for a
    link or a submodule."""
    files = {}
    for item in git(root, "ls-tree", "-r", "-z", commit, "--", prefix).split("\0"):
        if not item:
            continue
        meta, path = item.split("\t", 1)
        mode, kind, sha = meta.split()
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError(f"{path} at {commit[:10]} is not a regular file (mode {mode})")
        files[path[len(prefix):]] = (git(root, "cat-file", "blob", sha, binary=True), mode == "100755")
    return files


def recover(root, rev="HEAD"):
    """Return ({run id: (issue, {path: (bytes, executable)})}, problems), one item per recoverable run of
    runs.jsonl, with run.json: as published with the folder, or else the run's line as written in runs.jsonl."""
    root = Path(root)
    lines = raw_lines((root / "runs.jsonl").read_text(encoding="utf-8"))
    found, problems = publications(root, rev)
    out = {}
    for text in lines:
        run = json.loads(text)
        run_id, issue = run["id"], run["issue"]
        if run_id not in found:
            problems.append(f"{run_id}: no commit in the history of {rev} appends its line to runs.jsonl")
            continue
        commit, rows = found[run_id]
        try:
            # Published with its analysis folder (since analyses/ exists): that folder. Before: entries/<issue>/,
            # which each publication replaced, provided no later run of the issue came in the same commit.
            files = entry_at(root, commit, f"{ANALYSES}/{issue}/{run_id}/")
            if not files and [r["id"] for r in rows if r["issue"] == issue][-1] != run_id:
                problems.append(f"{run_id}: commit {commit[:10]} also has a later run of issue {issue}")
                continue
            files = files or entry_at(root, commit, f"entries/{issue}/")
        except ValueError as e:
            problems.append(f"{run_id}: {e}")
            continue
        if "triage.json" not in files:
            problems.append(f"{run_id}: commit {commit[:10]} has no entries/{issue}/triage.json")
            continue
        if RUN_FILE in files:
            # Published with its run.json: kept as published (its bytes and mode), when it holds the run's line.
            try:
                published = json.loads(files[RUN_FILE][0])
            except ValueError:
                published = None
            if run_problems(published) or published != run:
                problems.append(f"{run_id}: the {RUN_FILE} published with it differs from its line")
                continue
        else:  # published before run.json: the line as runs.jsonl has it
            files[RUN_FILE] = ((text + "\n").encode("utf-8"), False)
        out[run_id] = (issue, files)
    return out, problems


def write_folder(path, files):
    for rel, (data, executable) in files.items():
        dest = path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        if executable:
            os.chmod(dest, 0o755)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    parser.add_argument("--rev", default="HEAD", help="the commit whose history is read (default: HEAD)")
    parser.add_argument("--check", action="store_true", help="compare instead of writing")
    args = parser.parse_args(argv)
    root = Path(args.root)
    recovered, problems = recover(root, args.rev)
    for run_id, (issue, files) in recovered.items():
        folder = root / ANALYSES / str(issue) / run_id
        if args.check:
            if folder_files(folder) != files:
                problems.append(f"{ANALYSES}/{issue}/{run_id}/ differs from the entry its run published")
        elif not folder.exists():
            write_folder(folder, files)
    for issue, run_id in sorted(current_runs(read_jsonl(root / "runs.jsonl"), root).items()):
        entry = root / "entries" / str(issue)
        if run_id not in recovered:
            continue  # reported above
        line = recovered[run_id][1][RUN_FILE]
        if args.check:
            if folder_files(entry) != recovered[run_id][1]:
                problems.append(f"entries/{issue}/ differs from {ANALYSES}/{issue}/{run_id}/")
        elif entry.is_dir() and not (entry / RUN_FILE).exists():
            write_folder(entry, {RUN_FILE: line})
    for p in problems:
        print(p)
    print(f"{len(recovered)} run(s) recovered, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
