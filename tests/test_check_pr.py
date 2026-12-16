import json
import shutil
import subprocess
import sys

import pytest
from conftest import FIXTURES, TOOLS, commit_all, git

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
    (root / "entries" / "102" / "triage.json").write_text('{"verdict": "already-fixed", "reason": "r"}')
    shutil.rmtree(root / "entries" / "102" / "fixes")
    for name in ("report.md", "cause.json"):
        (root / "entries" / "102" / name).unlink()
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
    base = commit_all(root, "a run in the base")
    (root / "entries" / "102" / "report.md").write_text("changed\n")
    commit_all(root, "change the entry only")
    failures, _ = check(root, base, log=quiet)
    assert failures == [f"entries/102/ changed, but its run {RUN} is not added by this pull request"]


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
    commit_all(root, "a format 2 run for 102, with the entry unchanged")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert failures == [f"entries/102/: lint: cause.json: same_cause_as[{i}]: must be an object with the keys "
                        "issue, kind, part, and optionally quote, comment, own_part (entry format 2)" for i in (0, 1)]


# Format 3: an entry that writes its links, and a pull request that only adds links to a published entry.

LINKS_RUN = "102-20261216-120000"


def links_run_line(sympy_commit, run_id=LINKS_RUN, base=RUN):
    line = run_line(run_id, 102, sympy_commit, 3)
    line.update(base_run=base, steps={"links": line["steps"]["triage"]})
    return line


def measured(root, sympy_git, run, **kwargs):
    problems, _, lines = verify(root / "entries" / "102", sympy_git, run, log=quiet, **kwargs)
    assert problems == [], problems
    return lines


def append(root, name, rows):
    with open(root / name, "a") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))


def test_format_3_entry_with_its_links(pr, sympy_git):
    root, add_entry, run_check, _ = pr
    shutil.copytree(FIXTURES / "140", root / "entries" / "102")
    lines = measured(root, sympy_git, RUN, entry_format=3)
    assert any("/links/" in m["check"] for m in lines)
    shutil.rmtree(root / "entries" / "102")
    add_entry(lines, source="140", entry_format=3)
    assert run_check() == ([], [])


def test_format_3_entry_with_a_missing_link_line_fails(pr, sympy_git):
    root, add_entry, run_check, _ = pr
    shutil.copytree(FIXTURES / "140", root / "entries" / "102")
    lines = measured(root, sympy_git, RUN, entry_format=3)
    shutil.rmtree(root / "entries" / "102")
    add_entry([m for m in lines if m["check"] != "102/links/120/add 1 1" or "with_fix" in m], source="140",
              entry_format=3)
    assert run_check()[0] == ["entries/102/: 102/links/120/add 1 1: measured bug, but no line was published"]


@pytest.fixture
def links_pr(pr, sympy_git):
    """Entry 102 (format 1) published in the base; the pull request adds links to it."""
    root, add_entry, _, _ = pr
    add_entry()
    base = git(root, "rev-parse", "HEAD")
    commit = git(sympy_git, "rev-parse", "HEAD")
    shutil.copytree(FIXTURES / "links-102", root / "entries" / "102", dirs_exist_ok=True)
    lines = measured(root, sympy_git, LINKS_RUN, base_run=RUN, base_format=1)

    def add_links(lines=lines, run=None):
        append(root, "runs.jsonl", [run or links_run_line(commit)])
        append(root, "measurements.jsonl", lines)
        commit_all(root, "add links to 102")

    def run_check():
        return check(root, base, root.parent / "work", str(sympy_git), log=quiet)

    return root, add_links, run_check, lines


def test_links_added_to_a_published_entry(links_pr):
    root, add_links, run_check, lines = links_pr
    assert {m["run"] for m in lines} == {LINKS_RUN}
    add_links()
    assert run_check() == ([], [])


def test_links_without_their_lines_are_verified_only(links_pr):
    root, add_links, run_check, lines = links_pr
    add_links([])
    assert run_check() == ([], [f"entries/102/: no measurement lines added for run {LINKS_RUN}; verified only"])


def test_links_pull_request_must_not_touch_the_base_files(links_pr):
    root, add_links, run_check, _ = links_pr
    (root / "entries" / "102" / "report.md").write_text("changed\n")
    (root / "entries" / "102" / "fixes" / "add.diff").unlink()
    add_links()
    assert run_check()[0] == [
        f"entries/102/fixes/add.diff: changed, but run {LINKS_RUN} only adds links (links.json and links/)",
        f"entries/102/report.md: changed, but run {LINKS_RUN} only adds links (links.json and links/)"]


def test_links_on_a_run_that_is_not_current_fail(links_pr, sympy_git):
    root, add_links, run_check, _ = links_pr
    commit = git(sympy_git, "rev-parse", "HEAD")
    append(root, "runs.jsonl", [run_line("102-20261215-130000", 102, commit)])  # 102 analysed again
    add_links()
    failures, _ = run_check()
    assert failures == [f"entries/102/: run {LINKS_RUN} adds links, so this pull request may add no other run for "
                        "issue 102 (102-20261215-130000)"]


def test_stale_links_run_fails(pr, sympy_git):
    root, add_entry, _, _ = pr
    add_entry()
    commit = git(sympy_git, "rev-parse", "HEAD")
    append(root, "runs.jsonl", [run_line("102-20261215-130000", 102, commit)])
    base = commit_all(root, "102 analysed again")
    shutil.copytree(FIXTURES / "links-102", root / "entries" / "102", dirs_exist_ok=True)
    append(root, "runs.jsonl", [links_run_line(commit)])  # on the earlier run
    commit_all(root, "links on the earlier run")
    failures, _ = check(root, base, root.parent / "work", str(sympy_git), log=quiet)
    assert failures == [f"entries/102/: run {LINKS_RUN} adds links to run {RUN}, which is not the current run of "
                        "issue 102 (102-20261215-130000)"]


def test_links_that_contradict_their_relation_fail(links_pr):
    root, add_links, run_check, _ = links_pr
    path = root / "entries" / "102" / "links.json"
    items = json.loads(path.read_text())["links"]
    items[1].update(relation="already-fixed")
    del items[1]["own_part"]
    path.write_text(json.dumps({"links": items}))
    add_links([])
    assert run_check()[0] == [
        "entries/102/: links.json: links[1] (issue 120, already-fixed): check(s) fail on the clean tree: add 1 1"]


def test_without_base_an_entry_with_added_links_is_checked_in_two_parts(links_pr, sympy_git):
    root, add_links, _, _ = links_pr
    add_links()
    assert check(root, None, root.parent / "work2", str(sympy_git), log=quiet) == ([], [])
