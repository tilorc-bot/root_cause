import json
import shutil
import subprocess
import sys

import pytest
from catalogue import (apply_batches, empty_catalogue, fix_mul, load_script, new_sympy, publish, quiet, run_id,
                       run_line)
from conftest import FIXTURES, TOOLS, commit_all

import cross_check as cross_check_module
from commit_log import record
from cross_check import cross_check, pairs, plan
from tables import append_jsonl, measurement_problems, read_jsonl, read_state, validate

C1 = "1" * 40
R101, R102, R103, R120 = (run_id(i) for i in (101, 102, 103, 120))


def setup(tmp_path, issues=(102, 103, 120)):
    sympy = tmp_path / "sympy"
    c1 = new_sympy(sympy)
    root = empty_catalogue(tmp_path / "catalogue")
    for issue in issues:
        publish(root, sympy, issue, c1)
    return root, sympy, c1


def batch(path):
    return [json.loads(x) for x in path.read_text().splitlines()]


def with_fix(lines):
    return [(m["with_fix"], m["check"], m["result"], m.get("kind")) for m in lines if "with_fix" in m]


def test_plan_new_retriaged_and_dropped_runs():
    runs = [run_line(102, C1), run_line(103, C1), run_line(109, C1), run_line(102, C1, n=1)]
    ready = {R103, run_id(109), run_id(102, 1)}
    # 102's first run was cross-checked, but 102 was triaged again: its old id is dropped.
    assert plan(runs, {"cross_checked_runs": [R102, R103]}, ready) == ([R103], [run_id(109), run_id(102, 1)])
    assert plan(runs, {"cross_checked_runs": []}, ready) == ([], [R103, run_id(109), run_id(102, 1)])
    assert plan(runs, {"cross_checked_runs": [R103, run_id(109), run_id(102, 1)]}, ready)[1] == []
    # A run that is not published yet waits.
    assert plan(runs, {"cross_checked_runs": [R103]}, ready - {run_id(109)}) == ([R103], [run_id(102, 1)])


def test_pairs(tmp_path):
    root, _, _ = setup(tmp_path, (101, 102, 103, 120))
    got = [(fix[0], fix[1].name, script[0]) for fix, script in pairs(root, R120, [R101, R102, R103])]
    assert got == [(R120, "add-sign.diff", R102),
                   (R102, "add.diff", R120), (R102, "combined.diff", R120), (R102, "mul.diff", R120),
                   (R120, "add-sign.diff", R103)]
    assert pairs(root, R101, [R102, R103]) == [] and pairs(root, R102, []) == []


def test_fixes_that_change_other_entries_checks(tmp_path):
    root, sympy, _ = setup(tmp_path)
    # 120's fix now also breaks add(0, 0), which passes on master (as published: the entry and its analysis folder).
    for folder in (root / "entries" / "120", root / "analyses" / "120" / R120):
        (folder / "fixes" / "add-sign.diff").write_text((folder / "fixes" / "add-sign.diff").read_text().replace(
            "+    return a + b", "+    return (a + b) or 7"))
    c2 = fix_mul(sympy)  # 102's mul.diff and combined.diff no longer apply
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c2, "2026-12-17", jobs=2, log=messages.append)
    assert [(run, path.name) for run, path in written] == [
        (R102, f"001-{R102}.jsonl"), (R103, f"002-{R103}.jsonl"), (R120, f"003-{R120}.jsonl")]
    first, second, third = (batch(path) for _, path in written)
    assert first == []  # nothing to cross-check against yet
    assert with_fix(second) == [] and [m["check"] for m in second] == ["103/add 0 0"]
    assert with_fix(third) == [
        ("120/add-sign.diff", "102/add 2 3", "ok", None),
        ("120/add-sign.diff", "102/add 0 0", "bug", "wrong-result"),
        ("120/add-sign.diff", "103/add 0 0", "bug", "wrong-result"),
        ("102/add.diff", "120/add 1 1", "ok", None),
    ]
    for m in third:
        assert measurement_problems(m) == [] and m["job"] == "cross-check" and m["commit"] == c2
        if "with_fix" in m:
            fix_issue = int(m["with_fix"].split("/")[0])
            assert m["fix_run"] == run_id(fix_issue) and m["run"] == run_id(int(m["check"].split("/")[0]))
            assert fix_issue != int(m["check"].split("/")[0])
    # A fix that does not apply is skipped once, with one line.
    assert sum("102/mul.diff skipped: fix-does-not-apply" in m for m in messages) == 1
    assert sum("102/combined.diff skipped" in m for m in messages) == 1
    before = len(read_jsonl(root / "measurements.jsonl"))
    apply_batches(root, written)
    added = read_jsonl(root / "measurements.jsonl")[before:]
    # The baselines that changed on c2 (mul is fixed on master), then the with-fix lines.
    assert [(m["check"], m.get("with_fix"), m["result"]) for m in added] == [
        ("102/mul 2 3", None, "ok"), ("102/mul 0 3", None, "ok"),
        ("102/add 2 3", "120/add-sign.diff", "ok"), ("102/add 0 0", "120/add-sign.diff", "bug"),
        ("103/add 0 0", "120/add-sign.diff", "bug"), ("120/add 1 1", "102/add.diff", "ok")]
    assert read_state(root)["cross_checked_runs"] == [R102, R103, R120] and validate(root) == []
    # Nothing left to do.
    assert cross_check(root, sympy, tmp_path / "out2", c2, "2026-12-17", log=quiet) == []


def test_script_that_does_not_complete_with_the_fix(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    (root / "entries" / "120" / "fixes" / "add-sign.diff").write_text(
        (root / "entries" / "120" / "fixes" / "add-sign.diff").read_text().replace("+    return a + b",
                                                                                   "+    return a +"))
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", log=messages.append)
    assert "102/repro.py with 120/add-sign.diff: broken; nothing recorded for this pair" in messages
    assert with_fix(batch(written[1][1])) == [("102/add.diff", "120/add 1 1", "ok", None),
                                              ("102/combined.diff", "120/add 1 1", "ok", None)]


def test_budget_stop_resume_and_retriage(tmp_path, monkeypatch):
    root, sympy, c1 = setup(tmp_path / "a", (101, 102, 103, 120))
    now = [0]
    prepare = cross_check_module.prepare_tree

    def slow_prepare(*args):  # each patched tree takes 100 s
        now[0] += 100
        return prepare(*args)

    with monkeypatch.context() as m:
        m.setattr(cross_check_module, "prepare_tree", slow_prepare)
        messages = []
        written = cross_check(root, sympy, tmp_path / "a" / "out1", c1, "2026-12-17", budget_seconds=150,
                              log=messages.append, clock=lambda: now[0])
    # 103 needs 102's three fixes: the deadline passes before the third, so 103 is discarded.
    assert [run for run, _ in written] == [R101, R102] and now[0] == 200
    assert sorted(p.name for p in (tmp_path / "a" / "out1").iterdir()) == [f"001-{R101}.jsonl", f"002-{R102}.jsonl"]
    assert messages[-1] == "time budget used; 2 run(s) left for the next job (the unfinished one discarded)"
    apply_batches(root, written)
    assert read_state(root)["cross_checked_runs"] == [R101, R102]
    # A cancelled job records nothing; the next job starts again from state.json.
    cross_check(root, sympy, tmp_path / "a" / "cancelled", c1, "2026-12-17", log=quiet)
    written = cross_check(root, sympy, tmp_path / "a" / "out2", c1, "2026-12-17", log=quiet)
    assert [run for run, _ in written] == [R103, R120]
    apply_batches(root, written)
    # The result is the same as one uninterrupted job.
    other = empty_catalogue(tmp_path / "b")
    for issue in (101, 102, 103, 120):
        publish(other, sympy, issue, c1)
    apply_batches(other, cross_check(other, sympy, tmp_path / "b" / "out", c1, "2026-12-17", log=quiet))
    for name in ("measurements.jsonl", "state.json"):
        assert (root / name).read_text() == (other / name).read_text()
    # 102 is triaged again: its new run is cross-checked against the others, and its old id dropped.
    publish(root, sympy, 102, c1, n=1)
    written = cross_check(root, sympy, tmp_path / "a" / "out3", c1, "2026-12-17", log=quiet)
    assert [run for run, _ in written] == [run_id(102, 1)]
    assert {m["fix_run"] for m in batch(written[0][1]) if "with_fix" in m} == {R120, run_id(102, 1)}
    apply_batches(root, written)
    assert read_state(root)["cross_checked_runs"] == [R101, R103, R120, run_id(102, 1)]


def test_command_line(tmp_path):
    root, sympy, _ = setup(tmp_path, (102, 120))
    tool = [sys.executable, str(TOOLS / "cross_check.py"), "--root", str(root), "--sympy", str(sympy)]
    run = subprocess.run([*tool, "--out", str(tmp_path / "out"), "--jobs", "2"], capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    assert run.stdout.splitlines() == [f"{R102} {tmp_path / 'out' / f'001-{R102}.jsonl'}",
                                       f"{R120} {tmp_path / 'out' / f'002-{R120}.jsonl'}"]
    run = subprocess.run([*tool, "--out", str(tmp_path / "out"), "--budget-minutes", "0"], capture_output=True,
                         text=True)
    assert run.returncode == 0 and run.stdout == "" and "2 run(s) left for the next job" in run.stderr
    assert subprocess.run([*tool[:2], "--help"], capture_output=True).returncode == 0


def test_unpublished_run_is_not_used_and_not_listed(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102,))
    # 120 is merged, but its publication lines are not in the log yet.
    shutil.copytree(FIXTURES / "120", root / "entries" / "120")
    append_jsonl(root / "runs.jsonl", [run_line(120, c1)])
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", log=messages.append)
    assert [run for run, _ in written] == [R102] and batch(written[0][1]) == []
    assert f"waiting for their publication lines: {R120}" in messages
    apply_batches(root, written)
    assert read_state(root)["cross_checked_runs"] == [R102]


def test_nothing_is_written_when_sympy_does_not_import(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    (sympy / "sympy" / "__init__.py").write_text("raise ImportError('shallow clone')\n")
    commit_all(sympy, "break the import")
    out = tmp_path / "out"
    with pytest.raises(RuntimeError, match="import sympy fails"):
        cross_check(root, sympy, out, c1, "2026-12-17", log=quiet)
    run = subprocess.run([sys.executable, str(TOOLS / "cross_check.py"), "--root", str(root), "--sympy", str(sympy),
                          "--out", str(out)], capture_output=True, text=True)
    assert run.returncode == 1 and "shallow clone" in run.stderr and not out.exists()


def test_a_time_out_with_the_fix_is_not_recorded(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 103, 120))
    # 120's script times out whenever add is fixed (as a slow script would under load).
    (root / "entries" / "120" / "repro.py").write_text(
        "import sys\nimport sympy.adding\n"
        "if 'return a + b' in open(sympy.adding.__file__).read():\n"
        "    print('BUG [add 1 1] timeout: exceeded check or script time limit')\n    sys.exit(1)\n"
        "print('BUG [add 1 1] wrong-result: gave 0, expected 2')\nsys.exit(1)\n")
    # 103's baseline times out once with others running, then completes alone.
    counter = tmp_path / "runs-103"
    (root / "entries" / "103" / "repro.py").write_text(load_script(counter, 1))
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", jobs=2, log=messages.append)
    lines = [m for _, path in written for m in batch(path)]
    assert not [m for m in lines if m.get("kind") == "timeout"]
    assert not [m for m in lines if m["check"] == "120/add 1 1" and "with_fix" in m]
    # Each such pair ran again alone, timed out again, and records nothing.
    assert ("120/repro.py with 102/add.diff: 1 check(s) timed out with the fix but not without it; run again "
            "alone: 1 timed out again (not recorded)") in messages
    assert sum("120/repro.py with 102/combined.diff: 1 check(s) timed out" in m for m in messages) == 1
    assert "103/repro.py timed out with others running; run again alone: completed in time" in messages
    assert {m["result"] for m in lines if m["check"] == "103/add 0 0" and "with_fix" not in m} == {"ok"}
    # 120's own fix still fixes 102's check: only time-outs are left out.
    assert ("120/add-sign.diff", "102/add 2 3", "ok", None) in with_fix(lines)


FIXED_ADD = "import sys\nimport sympy.adding\nfixed = 'return a + b' in open(sympy.adding.__file__).read()\n"


def test_a_pair_that_timed_out_with_the_fix_runs_again_alone(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    counter = tmp_path / "fixed-runs"
    # With add fixed, 120's script times out the first time only (a busy moment), then passes.
    (root / "entries" / "120" / "repro.py").write_text(
        FIXED_ADD + f"from pathlib import Path\ncounter = Path({str(counter)!r})\n"
        "if fixed:\n    n = int(counter.read_text()) if counter.exists() else 0\n"
        "    counter.write_text(str(n + 1))\n"
        "    if n == 0:\n        print('BUG [add 1 1] timeout: exceeded check or script time limit')\n"
        "        sys.exit(1)\n    print('OK [add 1 1]')\n    sys.exit(0)\n"
        "print('BUG [add 1 1] wrong-result: gave 0, expected 2')\nsys.exit(1)\n")
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", log=messages.append)
    lines = batch(written[1][1])
    assert ("102/add.diff", "120/add 1 1", "ok", None) in with_fix(lines)  # from the run alone
    assert ("102/combined.diff", "120/add 1 1", "ok", None) in with_fix(lines)
    assert ("120/repro.py with 102/add.diff: 1 check(s) timed out with the fix but not without it; run again "
            "alone: 0 timed out again (not recorded)") in messages


def test_the_budget_counts_the_runs_alone(tmp_path, monkeypatch):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    (root / "entries" / "120" / "repro.py").write_text(
        FIXED_ADD + "if fixed:\n    print('BUG [add 1 1] timeout: time limit')\n    sys.exit(1)\n"
        "print('BUG [add 1 1] wrong-result: gave 0, expected 2')\nsys.exit(1)\n")
    now = [0]
    prepare = cross_check_module.prepare_tree

    def slow_prepare(*args):  # each patched tree takes 100 s
        now[0] += 100
        return prepare(*args)

    monkeypatch.setattr(cross_check_module, "prepare_tree", slow_prepare)
    # Run 120 needs four patched trees (400 s); the budget is used before its repeats alone can start.
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", budget_seconds=350, log=quiet,
                          clock=lambda: now[0])
    assert [run for run, _ in written] == [R102] and now[0] == 400


def test_a_baseline_time_out_that_the_log_contradicts_is_inconclusive(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    # 102's script now times out on two checks even alone (a busy machine); the log says they do not.
    (root / "entries" / "102" / "repro.py").write_text(
        "import sys\nprint('BUG [add 2 3] timeout: time limit')\nprint('OK [add 0 0]')\n"
        "print('BUG [mul 2 3] timeout: time limit')\nprint('BUG [mul 0 3] exception: ValueError: zero')\n"
        "sys.exit(1)\n")
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", log=messages.append)
    lines = [m for _, path in written for m in batch(path)]
    assert not [m for m in lines if m["check"] in ("102/add 2 3", "102/mul 2 3")]
    assert {m["check"] for m in lines if m["check"].startswith("102/")} == {"102/add 0 0", "102/mul 0 3"}
    assert sum("102/repro.py: 2 check(s) timed out on the clean tree, which the log does not show" in m
               for m in messages) == 1


def test_a_fix_that_cures_a_hang_is_measured(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102, 120))
    # 120's bug is a hang: the log says its check times out, and it does, unless add is fixed.
    record(root, [{"commit": c1, "date": "2026-12-16", "job": "rerun", "check": "120/add 1 1", "run": R120,
                   "result": "bug", "kind": "timeout", "detail": "time limit"}])
    (root / "entries" / "120" / "repro.py").write_text(
        FIXED_ADD + "if fixed:\n    print('OK [add 1 1]')\n    sys.exit(0)\n"
        "print('BUG [add 1 1] timeout: time limit')\nsys.exit(1)\n")
    messages = []
    written = cross_check(root, sympy, tmp_path / "out", c1, "2026-12-17", log=messages.append)
    lines = batch(written[1][1])
    assert ("102/add.diff", "120/add 1 1", "ok", None) in with_fix(lines)
    assert [(m["result"], m["kind"]) for m in lines if m["check"] == "120/add 1 1" and "with_fix" not in m] == [
        ("bug", "timeout")]
    assert not [m for m in messages if "left out" in m]


def test_format_3_entries_are_cross_checked_and_rerun(tmp_path):
    """An entry in format 3 (fixture 140) takes part in the jobs like any other."""
    from rerun import rerun
    root, sympy, c1 = setup(tmp_path, (102, 140))
    assert read_jsonl(root / "runs.jsonl")[1]["format"] == 3
    apply_batches(root, cross_check(root, sympy, tmp_path / "out", c1, "2026-12-15", log=quiet))
    assert read_state(root)["cross_checked_runs"] == [R102, run_id(140)]
    log = read_jsonl(root / "measurements.jsonl")
    crossed = {(m["with_fix"], m["check"]) for m in log if m["job"] == "cross-check"}
    assert ("140/add.diff", "102/add 2 3") in crossed and ("102/mul.diff", "140/mul 0 3") in crossed
    c2 = fix_mul(sympy)
    lines = rerun(root, sympy, c2, "2026-12-16", log=quiet)
    assert {m["check"] for m in lines if m["result"] == "ok" and m["check"].startswith("140/")} == {
        "140/add 0 0", "140/mul 2 3", "140/mul 0 3"}
    assert validate(root) == []
