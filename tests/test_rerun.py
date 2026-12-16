import json
import subprocess
import sys

from catalogue import empty_catalogue, fix_mul, load_script, new_sympy, publish, quiet, run_id
import pytest
from conftest import TOOLS, commit_all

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
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(dict(json.loads((root / "runs.jsonl").read_text().splitlines()[0]),
                                id=run_id(102, 1))) + "\n")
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


def test_link_scripts_are_rerun_for_the_run_that_wrote_them(tmp_path):
    from catalogue import build_3, run_id as rid
    root, sympy, c1, c2 = build_3(tmp_path)
    log = read_jsonl(root / "measurements.jsonl")
    assert [(m["check"], m["run"]) for m in log if m["job"] == "rerun" and "/links/" in m["check"]] == [
        ("102/links/109/mul 0 3", rid(102, 1)), ("140/links/109/example 1: mul 0 3", rid(140))]
    lines = rerun(root, sympy, c2, "2026-12-17", log=quiet)
    assert {m["run"] for m in lines if m["check"].startswith("102/links/")} == {rid(102, 1)}
    assert {m["run"] for m in lines if m["check"].startswith("102/") and "/links/" not in m["check"]} == {rid(102)}
    assert lines_to_append(log, lines) == [] and validate(root) == []
    # A link script that no longer completes: its own known checks are recorded as failing, nothing else.
    (root / "entries" / "140" / "links" / "109.py").write_text("import time\ntime.sleep(30)\n")
    messages = []
    lines = rerun(root, sympy, c2, "2026-12-17", issues=[140], timeout=1, log=messages.append)
    added = lines_to_append(log, lines)
    assert outcomes(added) == [("140/links/109/example 1: mul 0 3", "bug", "timeout"),
                               ("140/links/109/example 2: add 0 0", "bug", "timeout"),
                               ("140/links/109/control, add 1 0", "bug", "timeout")]
    assert "140/links/109: hard-timeout: script did not complete: killed after 1 s; 3 known check(s) recorded as " \
           "timeout" in messages
    assert "140/links/109.py timed out with others running; run again alone: timed out again" in messages


def test_links_wait_for_their_lines_and_stale_links_are_not_rerun(tmp_path):
    from catalogue import add_links, run_id as rid
    root, sympy, c1 = setup(tmp_path, (102,))
    add_links(root, sympy, c1)
    # A later links run whose lines are not in the log yet: its scripts wait; repro.py does not.
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(dict(read_jsonl(root / "runs.jsonl")[-1], id=rid(102, 2))) + "\n")
    messages = []
    lines = rerun(root, sympy, c1, "2026-12-16", log=messages.append)
    assert {m["check"].split("/")[1] for m in lines} == {"add 2 3", "add 0 0", "mul 2 3", "mul 0 3"}
    assert f"102/links: run {rid(102, 2)} has no publication lines in measurements.jsonl yet; skipped" in messages
    # 102 is analysed again: the links runs are stale, and the new entry has no links.
    publish(root, sympy, 102, c1, n=3)
    lines = rerun(root, sympy, c1, "2026-12-16", log=quiet)
    assert lines and all("/links/" not in m["check"] and m["run"] == rid(102, 3) for m in lines)
