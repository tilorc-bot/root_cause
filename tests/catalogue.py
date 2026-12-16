"""A small catalogue built with the real tools on the fake SymPy, for the tests of the jobs and the site.

Entries: 101 not-a-bug-report, 102 confirmed with two fixes and combined.diff,
103 already-fixed, 105 user-error, 108 unclear, 109 confirmed with the cause
outside SymPy (no fixes), 120 confirmed with a fix that also fixes a check of
102 (and 102's add.diff fixes 120's check). Claims (same_cause_as): 102 and
120 name each other, 102 names 109, and 109 and 120 both name 99999, which
has no entry. Measured: the check job on commit C1 of the fake SymPy, a
cross-check on C1, and a re-run on C2, where mul is fixed on master.
"""

import json
import shutil
import time
from pathlib import Path

from conftest import FIXTURES, commit_all, git

from commit_log import record
from cross_check import cross_check
from rerun import rerun
from tables import append_jsonl
from verify import verify

ISSUES = (101, 102, 103, 105, 108, 109, 120)


def run_id(issue, n=0):
    return f"{issue}-20261215-12{n:02d}00"


def run_line(issue, sympy_commit, n=0, date="2026-12-15"):
    return {"id": run_id(issue, n), "issue": issue, "format": 1,
            "steps": {"triage": {"model": "gpt-test", "effort": "high", "prompt": "triage-v1", "seconds": 279.1,
                                 "tokens": {"input_tokens": 10000, "cached_input_tokens": 8000,
                                            "output_tokens": 2345, "reasoning_output_tokens": 1000}},
                      "cause": {"model": "gpt-test", "effort": "high", "prompt": "cause-v1", "seconds": None,
                                "tokens": None}},
            "codex": "codex-cli 1.0", "image": None, "python": None, "pipeline_commit": None,
            "sympy_commit": sympy_commit, "cache_commit": None, "date": date}


def quiet(_):
    pass


def new_sympy(path):
    shutil.copytree(FIXTURES / "fake_sympy", path)
    git(path, "init", "-q")
    return commit_all(path, "fake sympy")


def fix_mul(sympy):
    """A new commit on the fake SymPy's master that fixes mul (so 102's mul.diff no longer applies)."""
    (sympy / "sympy" / "multiplying.py").write_text('def mul(a, b):\n    """Return a * b."""\n    return a * b\n')
    return commit_all(sympy, "fix mul")


def publish(root, sympy, issue, commit, n=0, date="2026-12-15"):
    """What the publisher does: add the entry and its run line, then its check lines."""
    dest = root / "entries" / str(issue)
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(FIXTURES / str(issue), dest)
    append_jsonl(root / "runs.jsonl", [run_line(issue, commit, n, date)])
    problems, _, lines = verify(dest, sympy, run_id(issue, n), commit=commit, date=date, log=quiet, entry_format=1)
    assert problems == [], problems
    record(root, lines)


def empty_catalogue(root):
    (root / "entries").mkdir(parents=True)
    (root / "runs.jsonl").write_text("")
    (root / "measurements.jsonl").write_text("")
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [], "rerun_commit": None}) + "\n")
    return root


def apply_batches(root, written):
    for run, path in written:
        lines = [json.loads(x) for x in Path(path).read_text().splitlines()]
        record(root, lines, cross_checked=run)


def build(tmp_path):
    """Return (root, sympy, c1, c2): the catalogue, measured as described above."""
    sympy = tmp_path / "sympy"
    c1 = new_sympy(sympy)
    root = empty_catalogue(tmp_path / "catalogue")
    for issue in ISSUES:
        publish(root, sympy, issue, c1)
    apply_batches(root, cross_check(root, sympy, tmp_path / "batches", c1, "2026-12-15", log=quiet,
                                    clock=time.monotonic))
    c2 = fix_mul(sympy)
    record(root, rerun(root, sympy, c2, "2026-12-16", log=quiet), rerun_commit=c2)
    return root, sympy, c1, c2


def load_script(counter, slow_runs, name="add 0 0", hard=False):
    """A script whose first `slow_runs` runs are "under load": it times out, then completes."""
    slow = ("    import time\n    time.sleep(30)\n" if hard else
            f"    print('BUG [{name}] timeout: exceeded check or script time limit')\n    sys.exit(1)\n")
    return (f"import sys\nfrom pathlib import Path\ncounter = Path({str(counter)!r})\n"
            "n = int(counter.read_text()) if counter.exists() else 0\ncounter.write_text(str(n + 1))\n"
            f"if n < {slow_runs}:\n{slow}print('OK [{name}]')\n")


# Format 3: entry 140 writes its own links (links.json and links/); links are added to entry 102 by a later run.

def run_line_3(issue, sympy_commit, n=0, date="2026-12-15", base=None):
    """The run line of a full format 3 run, or with `base` (a run id), of a run that only adds links to it."""
    line = run_line(issue, sympy_commit, n, date)
    step = line["steps"]["triage"]
    line.update(format=3, steps={"triage": step, "cause": step, "fix": step, "links": step})
    if base:
        line.update(base_run=base, steps={"links": step})
    return line


def publish_3(root, sympy, issue, commit, n=0, date="2026-12-15", source="140"):
    """Publish the format 3 fixture `source` as entry `issue`."""
    dest = root / "entries" / str(issue)
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(FIXTURES / source, dest)
    append_jsonl(root / "runs.jsonl", [run_line_3(issue, commit, n, date)])
    problems, _, lines = verify(dest, sympy, run_id(issue, n), commit=commit, date=date, log=quiet)
    assert problems == [], problems
    record(root, lines)


def add_links(root, sympy, commit, base_n=0, n=1, date="2026-12-16", issue=102, base_format=1):
    """What the publisher does for a run that only adds links: links.json and links/, the run line, its lines."""
    dest = root / "entries" / str(issue)
    for old in (dest / "links.json", dest / "links"):
        shutil.rmtree(old) if old.is_dir() else old.unlink(missing_ok=True)
    shutil.copytree(FIXTURES / f"links-{issue}", dest, dirs_exist_ok=True)
    append_jsonl(root / "runs.jsonl", [run_line_3(issue, commit, n, date, base=run_id(issue, base_n))])
    problems, _, lines = verify(dest, sympy, run_id(issue, n), commit=commit, date=date, log=quiet,
                                base_run=run_id(issue, base_n), base_format=base_format)
    assert problems == [], problems
    record(root, lines)


def build_3(tmp_path):
    """Return (root, sympy, c1, c2): 102 (format 1, with links added by run 102-...-120100), 109, 120 and 140
    (format 3), published, cross-checked on C1 and re-run on C2 (mul fixed on master)."""
    sympy = tmp_path / "sympy"
    c1 = new_sympy(sympy)
    root = empty_catalogue(tmp_path / "catalogue")
    for issue in (102, 109, 120):
        publish(root, sympy, issue, c1)
    publish_3(root, sympy, 140, c1)
    add_links(root, sympy, c1)
    apply_batches(root, cross_check(root, sympy, tmp_path / "batches", c1, "2026-12-15", log=quiet,
                                    clock=time.monotonic))
    c2 = fix_mul(sympy)
    record(root, rerun(root, sympy, c2, "2026-12-16", log=quiet), rerun_commit=c2)
    return root, sympy, c1, c2
