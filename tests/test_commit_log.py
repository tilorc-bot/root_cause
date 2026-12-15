import json
import subprocess
import sys

import pytest
from catalogue import empty_catalogue, run_id, run_line
from conftest import TOOLS, commit_all, git

import commit_log
from commit_log import append_and_push, record
from tables import append_jsonl, read_jsonl, read_state

C1, C2 = "1" * 40, "2" * 40
R102, R103 = run_id(102), run_id(103)
IDENTITY = ("-c", "user.name=test", "-c", "user.email=test@example.invalid")


def line(check="102/add 2 3", result="bug", commit=C1, run=R102, job="rerun", **fix):
    out = {"commit": commit, "date": "2026-12-16", "job": job, "check": check, "run": run, **fix, "result": result}
    if result == "bug":
        out.update(kind="wrong-result", detail="gave -1, expected 5")
    return out


def catalogue(root, runs=(102, 103)):
    empty_catalogue(root)
    append_jsonl(root / "runs.jsonl", [run_line(i, C1) for i in runs])
    for i in runs:
        (root / "entries" / str(i)).mkdir()
        (root / "entries" / str(i) / "triage.json").write_text("{}")
    return root


def test_record_appends_by_the_rules_and_updates_state(tmp_path):
    root = catalogue(tmp_path / "cat")
    assert record(root, [line(), line("102/add 0 0", "ok")]) == 2
    assert record(root, [line(commit=C2), line("102/add 0 0", "ok", commit=C2)]) == 0
    assert record(root, [line(result="ok", commit=C2)], rerun_commit=C2) == 1
    assert read_state(root) == {"cross_checked_runs": [], "rerun_commit": C2}
    assert [m["result"] for m in read_jsonl(root / "measurements.jsonl")] == ["bug", "ok", "ok"]
    # A cross-checked run is added once; ids that are no longer current are dropped.
    record(root, [], cross_checked=R102)
    record(root, [], cross_checked=R102)
    assert read_state(root)["cross_checked_runs"] == [R102]
    append_jsonl(root / "runs.jsonl", [run_line(102, C1, n=1)])  # issue 102 triaged again
    record(root, [], cross_checked=R103)
    assert read_state(root) == {"cross_checked_runs": [R103], "rerun_commit": C2}


def test_record_refuses_bad_lines_and_changes_nothing(tmp_path):
    root = catalogue(tmp_path / "cat")
    before = (root / "measurements.jsonl").read_text(), (root / "state.json").read_text()
    for bad, problem in [
        ([dict(line(result="ok"), result="pass")], "line 1: result must be ok or bug"),
        ([line(run="102-20991231-000000")], "line 1: run 102-20991231-000000 is not in runs.jsonl"),
        ([line(with_fix="103/a.diff", fix_run=R103)], "no baseline for 102/add 2 3"),
    ]:
        with pytest.raises(ValueError, match=problem):
            record(root, bad, rerun_commit=C2)
    with pytest.raises(ValueError, match="not a 40-character commit id"):
        record(root, [], rerun_commit="abc")
    with pytest.raises(ValueError, match="not a run id"):
        record(root, [], cross_checked="102")
    assert ((root / "measurements.jsonl").read_text(), (root / "state.json").read_text()) == before


@pytest.fixture
def remote(tmp_path):
    """A bare repository with a catalogue on main, and two clones of it: ours and a competing writer's."""
    seed = catalogue(tmp_path / "seed")
    git(seed, "init", "-q", "-b", "main")
    commit_all(seed, "seed")
    bare = tmp_path / "remote.git"
    git(tmp_path, "clone", "-q", "--bare", str(seed), str(bare))
    clones = []
    for name in ("ours", "theirs"):
        git(tmp_path, "clone", "-q", str(bare), name)
        git(tmp_path / name, "config", "user.name", "test")
        git(tmp_path / name, "config", "user.email", "test@example.invalid")
        clones.append(tmp_path / name)
    return bare, *clones


def remote_file(bare, name):
    return git(bare, "show", f"main:{name}")


def test_competing_push_between_compute_and_push(remote, monkeypatch):
    bare, ours, theirs = remote
    ours_lines = [line(result="ok", commit=C2), line("102/add 0 0", "ok", commit=C2)]  # computed first
    theirs_lines = [line("103/add 0 0", "ok", run=R103, job="check"), line(result="ok", commit=C2)]
    real_git = commit_log.git
    pushes = []

    def git_with_competitor(root, *args):
        if args[0] == "push" and not pushes:
            # Another writer appends to the same file and pushes first.
            assert record(theirs, theirs_lines) == 2
            git(theirs, "commit", "-qam", "their lines")
            git(theirs, "push", "-q", "origin", "main")
        if args[0] == "push":
            pushes.append(args)
        return real_git(root, *args)

    monkeypatch.setattr(commit_log, "git", git_with_competitor)
    messages = []
    assert append_and_push(ours, ours_lines, "our lines", rerun_commit=C2, log=messages.append) == 0
    assert len(pushes) == 2 and messages[0].startswith("push rejected (attempt 1)")
    assert messages[-1] == "recorded 1 line(s) and pushed"
    # Their lines are kept, and ours were derived again against them: their OK line for
    # 102/add 2 3 is already the last one, so only 102/add 0 0 is added.
    log = [json.loads(x) for x in remote_file(bare, "measurements.jsonl").splitlines()]
    assert log == theirs_lines + [ours_lines[1]]
    assert json.loads(remote_file(bare, "state.json"))["rerun_commit"] == C2
    # A straight line of commits: no merge, no rebase.
    assert git(bare, "log", "--format=%s", "main").splitlines() == ["our lines", "their lines", "seed"]
    assert git(bare, "rev-list", "--merges", "main") == ""


def test_nothing_to_record_makes_no_commit(remote):
    bare, ours, _ = remote
    head = git(bare, "rev-parse", "main")
    messages = []
    assert append_and_push(ours, [], "nothing", log=messages.append) == 0
    assert messages == ["nothing to record"] and git(bare, "rev-parse", "main") == head


def test_push_that_keeps_failing(remote, monkeypatch):
    _, ours, _ = remote
    real_git = commit_log.git
    monkeypatch.setattr(commit_log, "git", lambda root, *args: real_git(root, *(
        ["push", "origin", "HEAD:refs/heads/no/such/../ref"] if args[0] == "push" else args)))
    messages = []
    assert append_and_push(ours, [line()], "x", log=messages.append) == 2
    assert len(messages) == commit_log.ATTEMPTS


def test_command_line(remote, tmp_path):
    bare, ours, _ = remote
    lines = tmp_path / "lines.jsonl"
    lines.write_text(json.dumps(line()) + "\n")
    tool = [sys.executable, str(TOOLS / "commit_log.py"), "--root", str(ours)]
    run = subprocess.run([*tool, str(lines), "--message", "rerun", "--cross-checked", R102], capture_output=True,
                         text=True)
    assert run.returncode == 0 and run.stdout == "recorded 1 line(s) and pushed\n", run.stdout + run.stderr
    assert json.loads(remote_file(bare, "state.json"))["cross_checked_runs"] == [R102]
    lines.write_text(json.dumps(dict(line(result="ok"), result="pass")) + "\n")
    run = subprocess.run([*tool, str(lines), "--message", "x"], capture_output=True, text=True)
    assert run.returncode == 1 and "result must be ok or bug" in run.stdout
    assert subprocess.run([*tool, "--help"], capture_output=True).returncode == 0
