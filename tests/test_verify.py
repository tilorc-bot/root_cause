import json
import os
import subprocess
import sys

import pytest
from conftest import TOOLS

from tables import measurement_problems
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


def test_run_must_be_the_one_run_json_names(entry, sympy_git):
    """A default entry is named by its issue only: its run.json says which run wrote it, so the lines are not
    labelled with another analysis's id. A folder without run.json (a session's, before publication) is accepted."""
    e = entry("102")
    other = "102-20261215-120100"
    (e / "run.json").write_text(json.dumps({"id": RUN, "issue": 102}) + "\n")
    assert verify(e, sympy_git, other, log=quiet)[0] == [f"run.json names run '{RUN}', not {other}"]
    problems, measured, _ = verify(e, sympy_git, RUN, log=quiet)
    assert problems == [] and {m["run"] for m in measured} == {RUN}
    (e / "run.json").write_text("[]\n")
    assert verify(e, sympy_git, RUN, log=quiet)[0] == [f"run.json names run None, not {RUN}"]
    (e / "run.json").unlink()
    assert verify(e, sympy_git, other, log=quiet)[0] == []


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
    problems, _, lines = verify_entry(e, sympy_git, run, log=quiet)
    assert problems == [] and len(lines) == 10
    assert verify_entry(e, sympy_git, run, log=quiet, entry_format=2)[0] == []
    problems = verify_entry(e, sympy_git, run, log=quiet, entry_format=1)[0]
    assert problems == [f"lint: cause.json: same_cause_as[{i}]: must be an object with exactly the keys issue, part "
                        "(entry format 1)" for i in (0, 1)]
    problems = verify_entry(entry("102"), sympy_git, RUN, log=quiet)[0]
    expected = "issue, kind, part, and optionally quote, comment, own_part (entry format 2)"
    assert len(problems) == 2 and all(expected in p for p in problems)


def test_format_command_line(entry, sympy_git):
    """Without --format: ENTRY_FORMAT when set, otherwise the newest format (3); --format always wins."""
    entries = {name: entry(name) for name in ("102", "130", "140")}

    def run(name, *args, entry_format=None):
        env = {k: v for k, v in os.environ.items() if k != "ENTRY_FORMAT"}
        if entry_format is not None:
            env["ENTRY_FORMAT"] = entry_format
        return subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(entries[name]), "--sympy", str(sympy_git),
                               "--run", f"{name}-20261215-120000", *args], capture_output=True, text=True, env=env)
    assert run("140").returncode == 0
    r = run("130")
    assert r.returncode == 1 and "keys must be exactly candidates" in r.stdout
    assert run("130", entry_format="2").returncode == 0
    assert run("130", "--format", "2").returncode == 0
    assert run("130", "--format", "2", entry_format="3").returncode == 0
    r = run("102", entry_format="2")
    assert r.returncode == 1 and "and optionally quote, comment, own_part (entry format 2)" in r.stdout
    assert run("102", "--format", "1", entry_format="2").returncode == 0
    r = run("140", entry_format="5")
    assert r.returncode == 2 and "ENTRY_FORMAT must be one of 1, 2, 3" in r.stderr


def test_format_3(entry, sympy_git):
    run, e = "140-20261215-120000", entry("140")
    problems, _, lines = verify_entry(e, sympy_git, run, log=quiet, entry_format=3)
    assert problems == [] and len(lines) == 10
    assert keys(lines)[:4] == [("140/add 2 3", None, "bug", "wrong-result"), ("140/add 0 0", None, "ok", None),
                               ("140/mul 2 3", None, "bug", "wrong-result"), ("140/mul 0 3", None, "bug", "exception")]
    assert verify_entry(e, sympy_git, run, log=quiet, entry_format=2)[0] == [
        "lint: cause.json: keys must be exactly cause_in, same_cause_as; found candidates"]
    r = subprocess.run([sys.executable, str(TOOLS / "verify.py"), str(e), "--sympy", str(sympy_git), "--run", run,
                        "--format", "3"], capture_output=True, text=True)
    assert r.returncode == 0 and len(r.stdout.splitlines()) == 10
