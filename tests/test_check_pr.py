import json
import shutil
import subprocess
import sys

import pytest
from conftest import FIXTURES, TOOLS, commit_all, git, write_history

from check_pr import check, compare
from verify import verify

RUN = "102-20261215-120000"


def quiet(_):
    pass


def run_line(run_id, issue, sympy_commit, entry_format=1):
    return {"id": run_id, "issue": issue, "format": entry_format,
            "steps": {"triage": {"model": "m", "effort": "high", "prompt": "p1", "seconds": 1.0, "tokens": None}},
            "codex": "codex-cli 1", "image": None, "python": None, "pipeline_commit": None,
            "sympy_commit": sympy_commit, "cache_commit": None, "date": "2026-12-15"}


def write_lines(path, rows):
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))


@pytest.fixture
def pr(tmp_path, sympy_git):
    """A catalogue repository with an empty base commit, and the measured lines for entry 102."""
    root = tmp_path / "catalogue"
    (root / "entries").mkdir(parents=True)
    (root / "entries" / ".gitkeep").write_text("")
    (root / "runs.jsonl").write_text("")
    (root / "measurements.jsonl").write_text("")
    git(root, "init", "-q")
    base = commit_all(root, "base")
    commit = git(sympy_git, "rev-parse", "HEAD")
    _, _, lines = verify(FIXTURES / "102", sympy_git, RUN, log=quiet, entry_format=1)
    assert lines

    def add_entry(lines=lines, run=True, source="102", entry_format=1):
        """Add `source` as entry 102, written by a run in `entry_format`."""
        shutil.copytree(FIXTURES / source, root / "entries" / "102", dirs_exist_ok=True)
        if run:
            with open(root / "runs.jsonl", "a") as f:
                f.write(json.dumps(run_line(RUN, 102, commit, entry_format)) + "\n")
            write_history(root, run_line(RUN, 102, commit, entry_format))
        with open(root / "measurements.jsonl", "a") as f:
            f.write("".join(json.dumps(m) + "\n" for m in lines))
        commit_all(root, "add 102")

    def run_check():
        return check(root, base, tmp_path / "work", str(sympy_git), log=quiet)

    return root, add_entry, run_check, lines


def test_matching_measurements_pass(pr):
    root, add_entry, run_check, _ = pr
    add_entry()
    assert run_check() == ([], [])


def test_entry_without_measurement_lines_is_verified_only(pr):
    _, add_entry, run_check, _ = pr
    add_entry([])
    failures, notes = run_check()
    assert failures == []
    assert notes == [f"entries/102/: no measurement lines added for run {RUN}; verified only"]


def test_entry_without_measurement_lines_must_pass_verify(pr):
    root, add_entry, run_check, _ = pr
    add_entry([])
    for folder in (root / "entries" / "102", root / "history" / "102" / RUN):  # the entry, and its copy
        (folder / "triage.json").write_text('{"verdict": "already-fixed", "reason": "r"}')
        shutil.rmtree(folder / "fixes")
        for name in ("report.md", "cause.json"):
            (folder / name).unlink()
    commit_all(root, "make 102 already-fixed")
    assert run_check()[0] == ["entries/102/: verdict is already-fixed but 3 check(s) print BUG on the clean tree"]


def test_no_entries_changed_passes(pr):
    root, _, run_check, _ = pr
    (root / "README.md").write_text("x")
    commit_all(root)
    assert run_check() == ([], [])


def test_different_result_fails(pr):
    _, add_entry, run_check, lines = pr
    lines = [dict(m) for m in lines]
    lines[1].update(result="bug", kind="wrong-result", detail="made up")
    add_entry(lines)
    failures, _ = run_check()
    assert failures == ["entries/102/: 102/add 0 0: published bug, measured ok"]


def test_different_kind_or_detail_is_only_reported(pr):
    _, add_entry, run_check, lines = pr
    lines = [dict(m) for m in lines]
    lines[0].update(kind="timeout", detail="after 50 s")
    add_entry(lines)
    failures, notes = run_check()
    assert failures == [] and len(notes) == 1 and notes[0].startswith("entries/102/: 102/add 2 3: published timeout")


def test_missing_lines_fail(pr):
    _, add_entry, run_check, lines = pr
    add_entry([m for m in lines if m["check"] != "102/add 0 0" and m.get("with_fix") != "102/add.diff"])
    failures, _ = run_check()
    assert failures == [
        "entries/102/: 102/add 0 0: measured ok, but no line was published",
        "entries/102/: 102/add 2 3 with 102/add.diff: measured ok (baseline bug), but no line was published",
    ]


def test_unknown_check_fails(pr):
    _, add_entry, run_check, lines = pr
    add_entry(lines + [dict(lines[1], check="102/nope")])
    assert run_check()[0] == ["entries/102/: 102/nope: published, but verify measured no such check or fix"]


def test_entry_needs_a_new_run(pr):
    root, add_entry, run_check, lines = pr
    add_entry(run=False)
    assert run_check()[0] == ["entries/102/: no run for this issue in runs.jsonl"]
    write_lines(root / "runs.jsonl", [run_line(RUN, 102, "0" * 40)])
    write_history(root, run_line(RUN, 102, "0" * 40))
    base = commit_all(root, "a run in the base")
    (root / "entries" / "102" / "report.md").write_text("changed\n")
    commit_all(root, "change the entry only")
    failures, _ = check(root, base, log=quiet)
    assert failures == [f"entries/102/: differs from history/102/{RUN}/, the entry its run wrote",
                        f"entries/102/ changed, but its run {RUN} is not added by this pull request"]


def test_tables_are_append_only(pr):
    root, add_entry, run_check, lines = pr
    add_entry()
    base = git(root, "rev-parse", "HEAD")
    write_lines(root / "measurements.jsonl", lines[1:])
    commit_all(root, "drop a line")
    failures, _ = check(root, base, log=quiet)
    assert failures == ["measurements.jsonl: existing lines were changed or removed (lines may only be appended)"]


def test_entry_that_fails_verify(pr):
    root, add_entry, run_check, lines = pr
    (root / "entries" / "102").mkdir()
    (root / "entries" / "102" / "notes.txt").write_text("x")
    add_entry()
    assert run_check()[0] == ["entries/102/: lint: notes.txt: unexpected file"]


def test_without_base_checks_everything(pr, tmp_path, sympy_git):
    root, add_entry, _, _ = pr
    add_entry()
    assert check(root, None, tmp_path / "work2", str(sympy_git), log=quiet) == ([], [])


def test_compare_ignores_unchanged_fixes():
    base = {"check": "1/a", "result": "bug", "kind": "exception", "detail": "E"}
    same = dict(base, with_fix="1/f.diff")
    assert compare([base], [base, same]) == ([], [])
    assert compare([base, same], [base, same]) == ([], [])


def test_command_line(pr, tmp_path, sympy_git):
    root, add_entry, _, _ = pr
    base = git(root, "rev-parse", "HEAD")
    add_entry()
    run = subprocess.run([sys.executable, str(TOOLS / "check_pr.py"), "--root", str(root), "--base", base,
                          "--work", str(tmp_path / "w"), "--sympy-url", str(sympy_git)],
                         capture_output=True, text=True)
    assert run.returncode == 0, run.stdout + run.stderr
    assert run.stdout.endswith("0 failure(s), 0 note(s)\n")


def test_format_2_entry_passes(pr):
    _, add_entry, run_check, lines = pr
    add_entry(source="130", entry_format=2)
    assert run_check() == ([], [])


def test_entry_is_linted_in_its_run_format(pr):
    _, add_entry, run_check, _ = pr
    add_entry([], source="102", entry_format=2)  # a format 1 entry (no kind) with a format 2 run
    failures, _ = run_check()
    assert failures == [f"entries/102/: lint: cause.json: same_cause_as[{i}]: must be an object with the keys "
                        "issue, kind, part, and optionally quote, comment, own_part (entry format 2)" for i in (0, 1)]


def test_format_1_run_with_kind_fails(pr):
    _, add_entry, run_check, _ = pr
    add_entry([], source="130", entry_format=1)
    failures, _ = run_check()
    assert len(failures) == 2 and all("issue, part (entry format 1)" in f for f in failures)


def test_new_run_for_an_unchanged_entry_is_verified(pr, sympy_git):
    root, add_entry, run_check, _ = pr
    add_entry()  # a format 1 entry with items in same_cause_as
    base = git(root, "rev-parse", "HEAD")
    new_run = run_line("102-20261216-120000", 102, git(sympy_git, "rev-parse", "HEAD"), entry_format=2)
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(new_run) + "\n")
    write_history(root, new_run)
    commit_all(root, "a format 2 run for 102, with the entry unchanged (but its run.json)")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert failures == [f"entries/102/: lint: cause.json: same_cause_as[{i}]: must be an object with the keys "
                        "issue, kind, part, and optionally quote, comment, own_part (entry format 2)" for i in (0, 1)]


def test_format_3_entry_passes(pr, sympy_git):
    _, add_entry, run_check, _ = pr
    _, _, lines = verify(FIXTURES / "140", sympy_git, RUN.replace("102", "140"), log=quiet, entry_format=3)
    lines = [dict(m, check=m["check"].replace("140/", "102/"), run=RUN,
                  **({"with_fix": m["with_fix"].replace("140/", "102/"), "fix_run": RUN} if "with_fix" in m else {}))
             for m in lines]
    add_entry(lines, source="140", entry_format=3)
    assert run_check() == ([], [])


def test_format_3_entry_with_a_format_2_run_fails(pr):
    _, add_entry, run_check, _ = pr
    add_entry([], source="140", entry_format=2)
    assert run_check()[0] == [
        "entries/102/: lint: cause.json: keys must be exactly cause_in, same_cause_as; found candidates"]


def test_history_folder_must_come_with_the_entry(pr):
    root, add_entry, run_check, _ = pr
    add_entry()
    shutil.rmtree(root / "history")
    commit_all(root, "no history folder")
    assert run_check()[0] == [f"runs.jsonl: run {RUN} has no history/102/{RUN}/ folder"]


def test_history_folder_must_equal_the_entry(pr):
    root, add_entry, run_check, _ = pr
    add_entry()
    (root / "history" / "102" / RUN / "report.md").write_text("another report\n")
    commit_all(root, "a different history folder")
    assert run_check()[0] == [f"entries/102/: differs from history/102/{RUN}/, the entry its run wrote"]


def test_history_is_never_changed(pr, sympy_git):
    root, add_entry, _, _ = pr
    add_entry()
    base = git(root, "rev-parse", "HEAD")
    folder = root / "history" / "102" / RUN
    (folder / "report.md").write_text("changed\n")
    (folder / "repro.py").unlink()
    (folder / "notes.txt").write_text("x")
    commit_all(root, "change a history folder")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert failures[:3] == [
        f"history/102/{RUN}/report.md: a file of history/ was changed or deleted (history folders are never changed)",
        f"history/102/{RUN}/repro.py: a file of history/ was changed or deleted (history folders are never changed)",
        f"history/102/{RUN}/: files were added to an existing history folder (history folders are never changed)"]
    git(root, "reset", "-q", "--hard", base)
    shutil.rmtree(root / "history" / "102")
    commit_all(root, "delete a history folder")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert f"history/102/{RUN}/run.json: a file of history/ was changed or deleted (history folders are never " \
        "changed)" in failures


def test_history_folder_of_a_run_not_added(pr, sympy_git):
    root, add_entry, _, _ = pr
    add_entry()
    base = git(root, "rev-parse", "HEAD")
    shutil.copytree(root / "history" / "102" / RUN, root / "history" / "102" / "102-20261216-120000")
    commit_all(root, "a history folder without its run")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert failures == [
        "history/102/102-20261216-120000/: added, but its run is not one this pull request adds",
        "history/102/102-20261216-120000: no run of issue 102 with this id in runs.jsonl"]
