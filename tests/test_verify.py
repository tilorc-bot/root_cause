import json
import shutil
import subprocess
import sys

import pytest
from conftest import FIXTURES, TOOLS

from tables import measurement_problems
from verify import relation_problems
from verify import verify as verify_entry


def verify(*args, entry_format=1, **kwargs):
    """Verify in entry format 1, the format of the fixtures other than 130."""
    return verify_entry(*args, entry_format=entry_format, **kwargs)


RUN = "102-20261215-120000"


def quiet(_):
    pass


def keys(lines):
    return [(m["check"], m.get("with_fix"), m["result"], m.get("kind")) for m in lines]


@pytest.mark.parametrize("tree", ["sympy_git", "sympy_tree"])
def test_complete_entry(entry, request, tree):
    sympy = request.getfixturevalue(tree)
    commit = None if tree == "sympy_git" else "f" * 40
    problems, measured, lines = verify(entry("102"), sympy, RUN, commit=commit, date="2026-12-15", log=quiet)
    assert problems == []
    assert len(measured) == 16  # 4 checks: clean, and with each of the 3 fixes
    assert keys(lines) == [
        ("102/add 2 3", None, "bug", "wrong-result"),
        ("102/add 0 0", None, "ok", None),
        ("102/mul 2 3", None, "bug", "wrong-result"),
        ("102/mul 0 3", None, "bug", "exception"),
        ("102/add 2 3", "102/add.diff", "ok", None),
        ("102/add 2 3", "102/combined.diff", "ok", None),
        ("102/mul 2 3", "102/combined.diff", "ok", None),
        ("102/mul 0 3", "102/combined.diff", "ok", None),
        ("102/mul 2 3", "102/mul.diff", "ok", None),
        ("102/mul 0 3", "102/mul.diff", "ok", None),
    ]
    for m in lines:
        assert measurement_problems(m) == []
        assert m["run"] == RUN and m["date"] == "2026-12-15" and m["job"] == "check"
        assert m.get("fix_run", RUN) == RUN
    if tree == "sympy_git":
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=sympy, capture_output=True, text=True).stdout
        assert lines[0]["commit"] == head.strip()
    else:
        assert lines[0]["commit"] == "f" * 40


def test_commit_required_without_git(entry, sympy_tree):
    problems, _, _ = verify(entry("102"), sympy_tree, RUN, log=quiet)
    assert problems == [f"{sympy_tree} is not a git checkout: give --commit"]


def test_run_must_belong_to_the_entry(entry, sympy_git):
    assert verify(entry("102"), sympy_git, "103-20261215-120000", log=quiet)[0] == [
        "run 103-20261215-120000 is not a run of issue 102"]


def test_fix_that_fixes_nothing_is_not_an_error(entry, sympy_git):
    e = entry("102")
    for name in ("add.diff", "mul.diff", "combined.diff"):
        (e / "fixes" / name).unlink()
    # Change only a docstring.
    (e / "fixes" / "docs.diff").write_text(
        "--- a/sympy/adding.py\n+++ b/sympy/adding.py\n@@ -1,3 +1,3 @@\n def add(a, b):\n"
        '-    """Return a + b."""\n+    """Return the sum of a and b."""\n     return a - b\n')
    problems, measured, lines = verify(e, sympy_git, RUN, log=quiet)
    assert problems == [] and len(measured) == 8 and len(lines) == 4


def test_verdict_consistency(entry, sympy_git):
    e = entry("103")  # already-fixed, and add(0, 0) is right
    problems, _, lines = verify(e, sympy_git, "103-20261215-120000", log=quiet)
    assert problems == [] and keys(lines) == [("103/add 0 0", None, "ok", None)]
    (e / "repro.py").write_text("print('BUG [x] wrong-result: still wrong')\nraise SystemExit(1)\n")
    assert verify(e, sympy_git, "103-20261215-120000", log=quiet)[0] == [
        "verdict is already-fixed but 1 check(s) print BUG on the clean tree"]
    e = entry("109")  # confirmed
    assert verify(e, sympy_git, "109-20261215-120000", log=quiet)[0] == []
    (e / "repro.py").write_text("print('OK [x]')\n")
    assert verify(e, sympy_git, "109-20261215-120000", log=quiet)[0] == [
        "verdict is confirmed but every check is OK on the clean tree"]


def test_entry_without_script(entry, sympy_git):
    assert verify(entry("101"), sympy_git, "101-20261215-120000", log=quiet) == ([], [], [])


def test_lint_problems_stop_the_check(entry, sympy_git):
    e = entry("102")
    (e / "notes.txt").write_text("x")
    assert verify(e, sympy_git, RUN, log=quiet)[0] == ["lint: notes.txt: unexpected file"]


def test_fix_that_does_not_apply(entry, sympy_git):
    e = entry("102")
    (sympy_git / "sympy" / "adding.py").write_text("def add(a, b):\n    return a - b\n")
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qam", "x"],
                   cwd=sympy_git, check=True)
    problems = verify(e, sympy_git, RUN, log=quiet)[0]
    assert len(problems) == 2 and all("does not apply" in p for p in problems)


def test_broken_script_and_fix_that_breaks_it(entry, sympy_tree):
    e = entry("109")
    (e / "repro.py").write_text("print('hello')\n")
    problems = verify(e, sympy_tree, "109-20261215-120000", commit="f" * 40, log=quiet)[0]
    assert problems[0].startswith("repro.py on the clean tree: broken: stdout line 1")
    e = entry("102", "110")
    (e / "fixes" / "combined.diff").write_text(
        (e / "fixes" / "combined.diff").read_text().replace("+    return a + b", "+    return a +"))
    problems = verify(e, sympy_tree, "110-20261215-120000", commit="f" * 40, log=quiet)[0]
    assert problems == ["with combined.diff: broken: no checks printed", "with combined.diff: broken: exit status 99: "
                        "the script raised an uncaught exception (traceback on stderr)"]
    (e / "repro.py").write_text((e / "repro.py").read_text().replace(
        'CHECKS = [', 'import sympy.adding\nCHECKS = [("new", lambda: 1, 1)] if "return a + b" in '
        'open(sympy.adding.__file__).read() else []\nCHECKS += ['))
    (e / "fixes" / "combined.diff").write_text((e / "fixes" / "mul.diff").read_text())
    problems = verify(e, sympy_tree, "110-20261215-120000", commit="f" * 40, log=quiet)[0]
    assert problems == ["with add.diff: the script printed different check names than on the clean tree"]


def test_command_line(entry, sympy_git, tmp_path):
    out = tmp_path / "lines.jsonl"
    run = subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(entry("102")), "--sympy", str(sympy_git),
                          "--run", RUN, "--format", "1", "--job", "rerun", "--date", "2027-01-02", "--out", str(out)],
                         capture_output=True, text=True)
    assert run.returncode == 0 and run.stdout == ""
    assert "clean tree: ran, 4 checks, 3 BUG, 1 OK" in run.stderr
    lines = [json.loads(x) for x in out.read_text().splitlines()]
    assert len(lines) == 10 and {(m["job"], m["date"]) for m in lines} == {("rerun", "2027-01-02")}
    e = entry("102", "111")
    (e / "report.md").unlink()
    run = subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(e), "--sympy", str(sympy_git),
                          "--run", "111-20261215-120000", "--format", "1"], capture_output=True, text=True)
    assert run.returncode == 1 and run.stdout.startswith("lint: report.md: missing")
    assert subprocess.run([sys.executable, str(TOOLS / "verify.py"), "--help"]).returncode == 0


def test_format_2(entry, sympy_git):
    run, e = "130-20261215-120000", entry("130")
    problems, _, lines = verify_entry(e, sympy_git, run, log=quiet, entry_format=2)
    assert problems == [] and len(lines) == 10
    problems = verify_entry(e, sympy_git, run, log=quiet, entry_format=1)[0]
    assert problems == [f"lint: cause.json: same_cause_as[{i}]: must be an object with exactly the keys issue, part "
                        "(entry format 1)" for i in (0, 1)]
    problems = verify_entry(entry("102"), sympy_git, RUN, log=quiet, entry_format=2)[0]
    expected = "issue, kind, part, and optionally quote, comment, own_part (entry format 2)"
    assert len(problems) == 2 and all(expected in p for p in problems)


def test_format_command_line(entry, sympy_git):
    entries = {name: entry(name) for name in ("102", "130")}

    def run(name, *args):
        return subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(entries[name]), "--sympy", str(sympy_git),
                               "--run", f"{name}-20261215-120000", *args], capture_output=True, text=True)
    assert run("130", "--format", "2").returncode == 0
    r = run("130")  # the default is format 3
    assert r.returncode == 1 and "keys must be exactly cause_in, candidates" in r.stdout
    r = run("102", "--format", "2")
    assert r.returncode == 1 and "and optionally quote, comment, own_part (entry format 2)" in r.stdout
    assert run("102", "--format", "1").returncode == 0


# Format 3: the scripts in links/ and what their results must bear out.
RUN3 = "140-20261215-120000"


def results(clean, **fixes):
    """run_checks-like results of one link script: {name: "ok" | "bug" | "timeout"} on the clean tree and with fixes."""
    def result(checks):
        return {"status": "ran", "checks": [
            {"name": n, "result": "ok" if r == "ok" else "bug", "kind": None if r == "ok" else
             ("timeout" if r == "timeout" else "wrong-result"), "detail": None if r == "ok" else "d"}
            for n, r in checks.items()]}
    return {None: result(clean), **{f"{name}.diff": result(checks) for name, checks in fixes.items()}}


def item(relation, **extra):
    return dict({"issue": 5, "relation": relation, "why": "w"}, **extra)


@pytest.mark.parametrize("relation, clean, fixes, ok", [
    ("duplicate", {"a": "bug", "b": "ok"}, {}, True),
    ("duplicate", {"a": "timeout"}, {}, True),  # a time-out on master counts as failing
    ("duplicate", {"a": "ok", "b": "ok"}, {}, False),
    ("duplicate", {"a": "ok", "control, b": "bug"}, {}, False),  # a failing control is no evidence
    ("same-cause", {"a": "bug"}, {}, True),
    ("same-cause", {"a": "ok"}, {}, False),
    ("same-fix-only", {"a": "bug", "b": "bug"}, {"f": {"a": "bug", "b": "ok"}}, True),
    ("same-fix-only", {"a": "timeout"}, {"f": {"a": "ok"}}, True),
    ("same-fix-only", {"a": "bug"}, {"f": {"a": "bug"}, "g": {"a": "timeout"}}, False),  # a time-out is no pass
    ("same-fix-only", {"a": "bug"}, {}, False),  # no fix
    ("same-fix-only", {"a": "ok", "b": "bug"}, {"f": {"a": "ok", "b": "bug"}}, False),
    ("same-fix-only", {"a": "bug", "control, b": "bug"}, {"f": {"a": "bug", "control, b": "ok"}}, False),
    ("already-fixed", {"a": "ok", "b": "ok"}, {}, True),
    ("already-fixed", {"a": "ok", "control, b": "bug"}, {}, True),  # controls do not count
    ("already-fixed", {"a": "ok", "b": "bug"}, {}, False),
    ("already-fixed", {"a": "ok", "b": "timeout"}, {}, False),
    ("already-fixed", {"control, a": "ok"}, {}, False),  # no check other than controls
    ("unrelated", {"a": "bug"}, {"f": {"a": "ok"}}, True),
    ("unrelated", {"a": "ok"}, {}, True),
])
def test_each_relation_against_the_measurements(relation, clean, fixes, ok):
    problems = relation_problems([item(relation)], {5: results(clean, **fixes)})
    assert (problems == []) == ok, problems
    if not ok:
        assert len(problems) == 1 and problems[0].startswith(f"links.json: links[0] (issue 5, {relation}): ")


def test_relation_messages_name_the_item_and_the_checks():
    assert relation_problems([item("unrelated"), item("duplicate")], {5: results({"a": "ok", "b": "ok"})}) == [
        "links.json: links[1] (issue 5, duplicate): none of its checks fails on the clean tree (checks: a, b)"]
    assert relation_problems([item("already-fixed")], {5: results({"a": "ok", "b": "bug", "c": "bug"})}) == [
        "links.json: links[0] (issue 5, already-fixed): check(s) fail on the clean tree: b, c"]
    assert relation_problems([item("same-fix-only")], {5: results({"a": "bug"}, f={"a": "bug"})}) == [
        "links.json: links[0] (issue 5, same-fix-only): none of its checks fails on the clean tree and passes "
        "with a fix (checks: a)"]


def test_several_items_for_one_issue_each_take_their_checks():
    measured = {5: results({"ex 1: a": "bug", "ex 1: control, b": "ok", "ex 2: a": "ok", "control, c": "bug"},
                           f={"ex 1: a": "ok", "ex 1: control, b": "ok", "ex 2: a": "ok", "control, c": "bug"})}
    items = [item("same-fix-only", checks=["ex 1"]), item("already-fixed", checks=["ex 2"])]
    assert relation_problems(items, measured) == []
    swapped = [item("same-fix-only", checks=["ex 2"]), item("already-fixed", checks=["ex 1"])]
    assert relation_problems(swapped, measured) == [
        "links.json: links[0] (issue 5, same-fix-only): none of its checks fails on the clean tree and passes "
        "with a fix (checks: ex 2: a)",
        "links.json: links[1] (issue 5, already-fixed): check(s) fail on the clean tree: ex 1: a"]
    # Every check other than a control belongs to an item, and every name in checks names a check.
    measured = {5: results({"ex 1: a": "bug", "ex 2: a": "ok", "ex 3: d": "ok", "control, c": "ok"},
                           f={"ex 1: a": "ok", "ex 2: a": "ok", "ex 3: d": "ok", "control, c": "ok"})}
    assert relation_problems(items + [item("unrelated", checks=["ex 4"])], measured) == [
        "links.json: links[2] (issue 5, unrelated): no check of links/5.py is named 'ex 4' and a colon",
        "links/5.py: check 'ex 3: d' belongs to no item of links.json (its name must begin with one of an item's "
        "checks and a colon)"]


def test_format_3_entry(entry, sympy_git):
    e = entry("140")
    problems, measured, lines = verify_entry(e, sympy_git, RUN3, log=quiet)
    assert problems == []
    assert [m["check"] for m in lines if "with_fix" not in m] == [
        "140/add 2 3", "140/add 0 0", "140/mul 2 3", "140/mul 0 3", "140/links/103/add 0 0",
        "140/links/109/example 1: mul 0 3", "140/links/109/example 2: add 0 0", "140/links/109/control, add 1 0",
        "140/links/120/add 1 1"]
    assert keys(m for m in lines if "with_fix" in m and "/links/" in m["check"]) == [
        ("140/links/109/example 1: mul 0 3", "140/combined.diff", "ok", None),
        ("140/links/109/example 1: mul 0 3", "140/mul.diff", "ok", None),
        ("140/links/120/add 1 1", "140/add.diff", "ok", None),
        ("140/links/120/add 1 1", "140/combined.diff", "ok", None)]
    assert all(measurement_problems(m) == [] and m["run"] == RUN3 and m.get("fix_run", RUN3) == RUN3 for m in lines)
    # A relation the results contradict fails verification.
    items = json.loads((e / "links.json").read_text())["links"]
    items[0]["relation"] = "already-fixed"
    del items[0]["own_part"]
    (e / "links.json").write_text(json.dumps({"links": items}))
    assert verify_entry(e, sympy_git, RUN3, log=quiet)[0] == [
        "links.json: links[0] (issue 120, already-fixed): check(s) fail on the clean tree: add 1 1"]


def test_a_link_script_keeps_the_contract(entry, sympy_git):
    e = entry("140")
    (e / "links" / "103.py").write_text("print('hello')\n")
    assert verify_entry(e, sympy_git, RUN3, log=quiet)[0][0].startswith(
        "links/103.py on the clean tree: broken: stdout line 1 does not follow the contract")
    (e / "links" / "103.py").write_text(
        "import sympy.adding\nprint('OK [a]')\nif 'return a + b' in open(sympy.adding.__file__).read():\n    print('OK [b]')\n")
    assert verify_entry(e, sympy_git, RUN3, log=quiet)[0] == [
        "links/103.py with add.diff: the script printed different check names than on the clean tree",
        "links/103.py with combined.diff: the script printed different check names than on the clean tree"]
    (e / "links" / "103.py").write_text("import time\ntime.sleep(30)\n")
    assert verify_entry(e, sympy_git, RUN3, log=quiet, timeout=1)[0] == [
        "links/103.py on the clean tree: hard-timeout: killed after 1 s"]


def test_links_added_to_a_format_1_entry(entry, sympy_git, tmp_path):
    e = entry("102")
    shutil.copytree(FIXTURES / "links-102", e, dirs_exist_ok=True)
    links_run = "102-20261216-120000"
    problems, _, lines = verify_entry(e, sympy_git, links_run, log=quiet, base_run=RUN, base_format=1)
    assert problems == []
    # Only the link scripts are run; their lines name the links run, and the base run for the fixes.
    assert keys(lines) == [
        ("102/links/109/mul 0 3", None, "bug", "exception"),
        ("102/links/109/mul 0 3", "102/combined.diff", "ok", None),
        ("102/links/109/mul 0 3", "102/mul.diff", "ok", None),
        ("102/links/120/add 1 1", None, "bug", "wrong-result"),
        ("102/links/120/add 1 1", "102/add.diff", "ok", None),
        ("102/links/120/add 1 1", "102/combined.diff", "ok", None)]
    assert {(m["run"], m.get("fix_run", RUN)) for m in lines} == {(links_run, RUN)}
    # The rest is linted in its own format.
    assert verify_entry(e, sympy_git, links_run, log=quiet, base_run=RUN, base_format=2)[0][0].startswith(
        "lint: cause.json: same_cause_as[0]: must be an object with the keys issue, kind, part")
    assert verify_entry(e, sympy_git, links_run, log=quiet, base_run="103-20261215-120000", base_format=1)[0] == [
        "run 103-20261215-120000 is not a run of issue 102"]
    out = tmp_path / "lines.jsonl"
    run = subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(e), "--sympy", str(sympy_git), "--run",
                          links_run, "--base-run", RUN, "--base-format", "1", "--out", str(out)],
                         capture_output=True, text=True)
    assert run.returncode == 0, run.stdout
    assert [json.loads(x) for x in out.read_text().splitlines()] == [dict(m, commit=m["commit"]) for m in lines]
