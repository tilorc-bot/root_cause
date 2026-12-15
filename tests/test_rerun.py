import json
import subprocess
import sys

from catalogue import empty_catalogue, fix_mul, new_sympy, publish, quiet, run_id
from conftest import TOOLS

from rerun import rerun
from tables import lines_to_append, measurement_problems, read_jsonl, validate


def outcomes(lines):
    return [(m["check"], m["result"], m.get("kind")) for m in lines]


def setup(tmp_path, issues=(102, 103, 109)):
    sympy = tmp_path / "sympy"
    c1 = new_sympy(sympy)
    root = empty_catalogue(tmp_path / "catalogue")
    for issue in issues:
        publish(root, sympy, issue, c1)
    return root, sympy, c1


def test_rerun_on_a_new_master_appends_only_changes(tmp_path):
    root, sympy, c1 = setup(tmp_path)
    same = rerun(root, sympy, c1, "2026-12-16", log=quiet)
    assert len(same) == 6 and lines_to_append(read_jsonl(root / "measurements.jsonl"), same) == []
    c2 = fix_mul(sympy)
    lines = rerun(root, sympy, c2, "2026-12-16", jobs=2, log=quiet)
    for m in lines:
        assert measurement_problems(m) == [] and m["job"] == "rerun" and m["commit"] == c2
        assert m["run"] == run_id(int(m["check"].split("/")[0]))
    assert outcomes(lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)) == [
        ("102/mul 2 3", "ok", None), ("102/mul 0 3", "ok", None), ("109/mul 0 3", "ok", None)]
    assert [m["check"] for m in rerun(root, sympy, c2, "2026-12-16", issues=[109, 101], log=quiet)] == ["109/mul 0 3"]


def test_script_that_no_longer_completes(tmp_path):
    root, sympy, c1 = setup(tmp_path)
    messages = []
    (root / "entries" / "102" / "repro.py").write_text("import time\nprint('OK [add 2 3]', flush=True)\n"
                                                       "time.sleep(30)\n")
    (root / "entries" / "109" / "repro.py").write_text("print('hello')\n")
    lines = rerun(root, sympy, c1, "2026-12-16", timeout=1, log=messages.append)
    by_check = {m["check"]: m for m in lines}
    # Every check known from the entry's last baseline, not those the script printed before it stopped.
    assert [c for c in by_check if c.startswith("102/")] == [
        "102/add 2 3", "102/add 0 0", "102/mul 2 3", "102/mul 0 3"]
    assert {(m["result"], m["kind"], m["detail"]) for c, m in by_check.items() if c.startswith("102/")} == {
        ("bug", "timeout", "script did not complete: killed after 1 s")}
    assert by_check["109/mul 0 3"]["kind"] == "exception"
    assert by_check["109/mul 0 3"]["detail"].startswith("script did not complete: stdout line 1 does not follow")
    assert by_check["103/add 0 0"]["result"] == "ok"
    assert all(measurement_problems(m) == [] for m in lines)
    assert any(m.startswith("102: hard-timeout") for m in messages)
    # 102/mul 0 3 was exception and is now timeout: a change; add 0 0 was ok: a change.
    added = lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)
    assert outcomes(added) == [("102/add 2 3", "bug", "timeout"), ("102/add 0 0", "bug", "timeout"),
                               ("102/mul 2 3", "bug", "timeout"), ("102/mul 0 3", "bug", "timeout")]


def test_lines_are_for_the_current_run(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102,))
    # Issue 102 is triaged again; its new entry has one check, and no measurement yet.
    (root / "entries" / "102" / "repro.py").write_text("print('OK [only]')\n")
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(dict(json.loads((root / "runs.jsonl").read_text().splitlines()[0]),
                                id=run_id(102, 1))) + "\n")
    lines = rerun(root, sympy, c1, "2026-12-16", issues=[102], log=quiet)
    assert [(m["check"], m["run"]) for m in lines] == [("102/only", run_id(102, 1))]
    # A script that does not complete, with no known checks for the current run, records nothing.
    (root / "entries" / "102" / "repro.py").write_text("raise SystemExit(5)\n")
    messages = []
    assert rerun(root, sympy, c1, "2026-12-16", issues=[102], log=messages.append) == []
    assert "0 known check(s)" in messages[0]


def test_command_line(tmp_path):
    root, sympy, _ = setup(tmp_path)
    c2 = fix_mul(sympy)
    tool = [sys.executable, str(TOOLS / "rerun.py"), "--root", str(root), "--sympy", str(sympy)]
    run = subprocess.run([*tool, "--entries", "109", "102"], capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    lines = [json.loads(x) for x in run.stdout.splitlines()]
    assert len(lines) == 5 and {m["commit"] for m in lines} == {c2}
    assert "109: ran, 1 checks, 0 BUG" in run.stderr
    before = read_jsonl(root / "measurements.jsonl")
    run = subprocess.run([*tool, "--write", "--jobs", "2"], capture_output=True, text=True)
    assert run.returncode == 0 and "appended 3 line(s) to measurements.jsonl" in run.stderr
    assert outcomes(read_jsonl(root / "measurements.jsonl")[len(before):]) == [
        ("102/mul 2 3", "ok", None), ("102/mul 0 3", "ok", None), ("109/mul 0 3", "ok", None)]
    assert validate(root) == []
    run = subprocess.run([*tool[:4], "--sympy", str(tmp_path)], capture_output=True, text=True)
    assert run.returncode == 1 and "not a git checkout" in run.stderr
    assert subprocess.run([*tool[:2], "--help"], capture_output=True).returncode == 0
