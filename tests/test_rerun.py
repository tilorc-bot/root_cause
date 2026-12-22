import json
import os
import shutil
import subprocess
import sys

from catalogue import empty_catalogue, fix_mul, load_script, new_sympy, publish, quiet, run_id
import pytest
from conftest import TOOLS, commit_all, git

from commit_log import record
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


def test_lines_are_for_the_current_run_once_it_is_published(tmp_path):
    root, sympy, c1 = setup(tmp_path, (102,))
    # Issue 102 is triaged again; its new entry has one check, and its publication lines are not there yet.
    (root / "entries" / "102" / "repro.py").write_text("print('OK [only]')\n")
    new = dict(json.loads((root / "runs.jsonl").read_text().splitlines()[0]), id=run_id(102, 1))
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(new) + "\n")
    (root / "entries" / "102" / "run.json").write_text(json.dumps(new) + "\n")  # the new default
    messages = []
    assert rerun(root, sympy, c1, "2026-12-16", issues=[102], log=messages.append) == []
    assert messages == [f"102: run {run_id(102, 1)} has no publication lines in measurements.jsonl yet; skipped"]
    # The publisher appends them; now the run is measured, and its lines are for the current run.
    record(root, [{"commit": c1, "date": "2026-12-15", "job": "check", "check": "102/only", "run": run_id(102, 1),
                   "result": "ok"}])
    lines = rerun(root, sympy, c1, "2026-12-16", issues=[102], log=quiet)
    assert [(m["check"], m["run"]) for m in lines] == [("102/only", run_id(102, 1))]


def test_nothing_is_measured_when_sympy_does_not_import(tmp_path):
    root, sympy, c1 = setup(tmp_path)
    (sympy / "sympy" / "__init__.py").write_text("raise ImportError('SymPy could not determine its version')\n")
    commit_all(sympy, "break the import")
    with pytest.raises(RuntimeError, match="import sympy fails against .*could not determine its version"):
        rerun(root, sympy, c1, "2026-12-16", log=quiet)
    before = (root / "measurements.jsonl").read_text()
    run = subprocess.run([sys.executable, str(TOOLS / "rerun.py"), "--root", str(root), "--sympy", str(sympy),
                          "--write"], capture_output=True, text=True)
    assert run.returncode == 1 and run.stdout == "" and "nothing was measured" in run.stderr
    assert (root / "measurements.jsonl").read_text() == before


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


def test_a_time_out_under_load_is_measured_again_alone(tmp_path):
    root, sympy, c1 = setup(tmp_path, (103, 102))
    counter = tmp_path / "runs-103"
    (root / "entries" / "103" / "repro.py").write_text(load_script(counter, 1))
    messages = []
    lines = rerun(root, sympy, c1, "2026-12-16", jobs=2, log=messages.append)
    assert counter.read_text() == "2"  # once with the others, once alone
    assert [m["result"] for m in lines if m["check"] == "103/add 0 0"] == ["ok"]
    assert "103/repro.py timed out with others running; run again alone: completed in time" in messages
    assert lines_to_append(read_jsonl(root / "measurements.jsonl"), lines) == []
    # When it times out alone too, that is the result: OK -> timeout is recorded.
    counter.write_text("0")
    (root / "entries" / "103" / "repro.py").write_text(load_script(counter, 99))
    lines = rerun(root, sympy, c1, "2026-12-16", jobs=2, log=quiet)
    assert counter.read_text() == "2"
    assert outcomes(lines_to_append(read_jsonl(root / "measurements.jsonl"), lines)) == [
        ("103/add 0 0", "bug", "timeout")]
    # A script killed at the hard time-out under load is run alone as well.
    counter.write_text("0")
    (root / "entries" / "103" / "repro.py").write_text(load_script(counter, 1, hard=True))
    lines = rerun(root, sympy, c1, "2026-12-16", issues=[103], timeout=2, log=quiet)
    assert counter.read_text() == "2" and outcomes(lines) == [("103/add 0 0", "ok", None)]


def decide_script():
    """The shell script of the rerun workflow's decide step."""
    lines = (TOOLS.parent / ".github" / "workflows" / "rerun.yml").read_text().split("\n")
    start = next(n for n, x in enumerate(lines) if x.strip() == "- id: decide") + 1
    assert lines[start].strip() == "run: |"
    indent = len(lines[start]) - len(lines[start].lstrip()) + 2
    body = []
    for x in lines[start + 1:]:
        if x.strip() and len(x) - len(x.lstrip()) < indent:
            break
        body.append(x[indent:])
    return "\n".join(body)


def test_the_workflow_reruns_after_a_new_default(tmp_path):
    """The rerun workflow measures again when an issue gets another default (only its run.json changes), not only
    when SymPy master moves or a run is added; a change elsewhere does not start it."""
    head = "a" * 40
    root = tmp_path / "cat"
    (root / "entries" / "1").mkdir(parents=True)
    (root / "runs.jsonl").write_text('{"id": "1-20261215-120000"}\n{"id": "1-20261216-120000"}\n')
    (root / "entries" / "1" / "run.json").write_text('{"id": "1-20261216-120000"}\n')
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [], "rerun_commit": head}) + "\n")
    git(root, "init", "-q")
    commit_all(root, f"Re-run the scripts on SymPy {head}")
    # git, except that ls-remote answers with the SymPy master the last re-run measured.
    shim = tmp_path / "bin"
    shim.mkdir()
    real = shutil.which("git")
    (shim / "git").write_text(f'#!/bin/sh\nif [ "$1" = ls-remote ]; then printf "{head}\\trefs/heads/master\\n"; '
                              f'exit 0; fi\nexec {real} "$@"\n')
    (shim / "git").chmod(0o755)

    def decide():
        out = tmp_path / "output"
        out.write_text("")
        env = dict(os.environ, PATH=f"{shim}{os.pathsep}{os.environ['PATH']}", GITHUB_OUTPUT=str(out))
        subprocess.run(["bash", "-e", "-c", decide_script()], cwd=root, env=env, check=True, capture_output=True)
        return out.read_text()

    assert decide() == "run=false\n"
    (root / "notes.txt").write_text("x")
    commit_all(root, "something else")
    assert decide() == "run=false\n"
    (root / "entries" / "1" / "run.json").write_text('{"id": "1-20261215-120000"}\n')
    commit_all(root, "the first analysis as the default")
    assert decide() == "run=true\n"
