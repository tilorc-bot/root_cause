import itertools
import json
import subprocess
import sys

from catalogue import apply_batches, empty_catalogue, fix_mul, new_sympy, publish, quiet, run_id, run_line
from conftest import TOOLS

from cross_check import cross_check, pairs, plan
from tables import measurement_problems, read_jsonl, read_state, validate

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
    # 102's first run was cross-checked, but 102 was triaged again: its old id is dropped.
    assert plan(runs, {"cross_checked_runs": [R102, R103]}) == ([R103], [run_id(109), run_id(102, 1)])
    assert plan(runs, {"cross_checked_runs": []}) == ([], [R103, run_id(109), run_id(102, 1)])
    assert plan(runs, {"cross_checked_runs": [R103, run_id(109), run_id(102, 1)]})[1] == []


def test_pairs(tmp_path):
    root, _, _ = setup(tmp_path, (101, 102, 103, 120))
    got = [(fix[0], fix[1].name, script[0]) for fix, script in pairs(root, R120, [R101, R102, R103])]
    assert got == [(R120, "add-sign.diff", R102),
                   (R102, "add.diff", R120), (R102, "combined.diff", R120), (R102, "mul.diff", R120),
                   (R120, "add-sign.diff", R103)]
    assert pairs(root, R101, [R102, R103]) == [] and pairs(root, R102, []) == []


def test_fixes_that_change_other_entries_checks(tmp_path):
    root, sympy, _ = setup(tmp_path)
    # 120's fix now also breaks add(0, 0), which passes on master.
    (root / "entries" / "120" / "fixes" / "add-sign.diff").write_text(
        (root / "entries" / "120" / "fixes" / "add-sign.diff").read_text().replace(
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


def test_budget_stop_resume_and_retriage(tmp_path):
    root, sympy, c1 = setup(tmp_path / "a", (101, 102, 103, 120))
    clock = itertools.count(0, 100).__next__  # every look at the clock is 100 s later
    written = cross_check(root, sympy, tmp_path / "a" / "out1", c1, "2026-12-17", budget_seconds=250,
                          log=quiet, clock=clock)
    assert [run for run, _ in written] == [R101, R102]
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
