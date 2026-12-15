import json
import shutil
import subprocess
import sys
import time

import pytest
from conftest import FIXTURES, TOOLS

from run_checks import parse_output, run_checks

REPRO = FIXTURES / "102" / "repro.py"
FIXES = FIXTURES / "102" / "fixes"


def results(result):
    return {c["name"]: (c["result"], c["kind"]) for c in result["checks"]}


def test_parse_good_output():
    out = ("OK [a]\nBUG [b c] wrong-result: gave 1, expected 2\n"
           "BUG [d=1] exception: ValueError: x\nBUG [e] timeout: 5 s\n")
    checks, problems = parse_output(out, 1)
    assert problems == []
    assert checks == [
        {"name": "a", "result": "ok", "kind": None, "detail": None},
        {"name": "b c", "result": "bug", "kind": "wrong-result", "detail": "gave 1, expected 2"},
        {"name": "d=1", "result": "bug", "kind": "exception", "detail": "ValueError: x"},
        {"name": "e", "result": "bug", "kind": "timeout", "detail": "5 s"},
    ]
    assert parse_output("OK [a]\nOK [" + "x" * 60 + "]", 0) == (
        [{"name": "a", "result": "ok", "kind": None, "detail": None},
         {"name": "x" * 60, "result": "ok", "kind": None, "detail": None}], [])


@pytest.mark.parametrize("out, code, problem", [
    ("", 0, "no checks printed"),
    ("hello\n", 0, "line 1 does not follow the contract"),
    ("OK [a]\n\n", 0, "line 2 does not follow the contract"),
    ("OK [a]\nresult: 3\n", 0, "line 2 does not follow the contract"),
    ("OK a\n", 0, "does not follow the contract"),
    ("OK []\n", 0, "does not follow the contract"),
    ("OK [a/b]\n", 0, "does not follow the contract"),
    ("OK [a]b]\n", 0, "does not follow the contract"),
    ("OK [" + "x" * 61 + "]\n", 0, "does not follow the contract"),
    ("OK [a] \n", 0, "does not follow the contract"),
    ("BUG [a] wrong-result:\n", 1, "does not follow the contract"),
    ("BUG [a] wrong-result:  \n", 1, "does not follow the contract"),
    ("BUG [a] crash: boom\n", 1, "does not follow the contract"),
    ("BUG [a]: boom\n", 1, "does not follow the contract"),
    ("OK [a]\nOK [a]\n", 0, "duplicate check name 'a'"),
    ("OK [a]\n", 1, "exit status 1 but only OK lines printed"),
    ("BUG [a] exception: E\n", 0, "exit status 0 but a BUG line printed"),
    ("OK [a]\n", 2, "exit status 2 (must be 0 or 1)"),
    ("OK [a]\n", -9, "exit status -9"),
])
def test_parse_broken_output(out, code, problem):
    _, problems = parse_output(out, code)
    assert any(problem in p for p in problems), problems


@pytest.mark.parametrize("tree", ["sympy_git", "sympy_tree"])
def test_run_clean_and_with_fixes(request, tree):
    sympy = request.getfixturevalue(tree)
    before = sorted(p.relative_to(sympy) for p in sympy.rglob("*.py"))
    clean = run_checks(REPRO, sympy)
    assert clean["status"] == "ran" and clean["exit_code"] == 1 and clean["problems"] == []
    assert results(clean) == {"add 2 3": ("bug", "wrong-result"), "add 0 0": ("ok", None),
                              "mul 2 3": ("bug", "wrong-result"), "mul 0 3": ("bug", "exception")}
    add = run_checks(REPRO, sympy, [FIXES / "add.diff"])
    assert add["status"] == "ran"
    assert results(add)["add 2 3"] == ("ok", None) and results(add)["mul 2 3"] == ("bug", "wrong-result")
    both = run_checks(REPRO, sympy, [FIXES / "add.diff", FIXES / "mul.diff"])  # mul.diff has a preamble
    assert both["exit_code"] == 0 and {r for r, _ in results(both).values()} == {"ok"}
    # The tree itself is never changed.
    assert sorted(p.relative_to(sympy) for p in sympy.rglob("*.py")) == before
    assert "a - b" in (sympy / "sympy" / "adding.py").read_text()
    if tree == "sympy_git":
        status = subprocess.run(["git", "status", "--short", "--untracked-files=no"], cwd=sympy,
                                capture_output=True, text=True).stdout
        assert status == ""


def test_fix_does_not_apply(sympy_tree):
    result = run_checks(REPRO, sympy_tree, [FIXES / "add.diff", FIXES / "combined.diff"])
    assert result["status"] == "fix-does-not-apply" and result["checks"] == []
    assert len(result["problems"]) == 1 and result["problems"][0].startswith("combined.diff does not apply")


def test_fix_is_applied_to_the_committed_tree_of_a_git_checkout(sympy_git):
    # Uncommitted changes are not in the copy that fixes are applied to (git archive HEAD).
    (sympy_git / "sympy" / "adding.py").write_text("def add(a, b):\n    return 0\n")
    assert run_checks(REPRO, sympy_git, [FIXES / "add.diff"])["status"] == "ran"


def test_script_runs_in_an_empty_folder_with_the_tree_on_the_path(tmp_path, sympy_tree):
    script = tmp_path / "repro.py"
    script.write_text("import os, sys, sympy\n"
                      "ok = os.listdir('.') == [] and sympy.__file__.startswith(os.environ['PYTHONPATH'])\n"
                      f"ok = ok and sys.argv == [{str(script)!r}] and __file__ == {str(script)!r}\n"
                      "ok = ok and __name__ == '__main__'\n"
                      "print('OK [env]' if ok else f'BUG [env] wrong-result: {os.listdir()} {sympy.__file__}')\n"
                      "sys.exit(0 if ok else 1)\n")
    # A sympy.py next to the script must not be imported instead of the tree.
    (tmp_path / "sympy.py").write_text("raise SystemExit('the script folder is on sys.path')\n")
    result = run_checks(script, sympy_tree)
    assert result["status"] == "ran" and results(result) == {"env": ("ok", None)}, result


def test_script_that_raises_after_a_bug_line_is_broken(tmp_path, sympy_tree):
    script = tmp_path / "repro.py"
    script.write_text("print('BUG [a] wrong-result: gave 1, expected 2')\nraise RuntimeError('oops')\n")
    result = run_checks(script, sympy_tree)
    assert result["status"] == "broken" and result["exit_code"] == 99
    assert result["problems"] == ["exit status 99: the script raised an uncaught exception (traceback on stderr)"]
    assert "RuntimeError: oops" in result["stderr"]
    # SystemExit passes through unchanged.
    script.write_text("print('BUG [a] wrong-result: gave 1, expected 2')\nraise SystemExit(1)\n")
    assert run_checks(script, sympy_tree)["status"] == "ran"
    script.write_text("import sys\nprint('OK [a]')\nsys.exit(3)\n")
    assert run_checks(script, sympy_tree)["problems"] == ["exit status 3 (must be 0 or 1)"]


def test_tree_must_contain_sympy(tmp_path, sympy_tree):
    empty = tmp_path / "not-sympy"
    empty.mkdir()
    result = run_checks(REPRO, empty)
    assert result["status"] == "broken" and result["checks"] == []
    assert result["problems"] == [f"{empty} is not a SymPy source tree (no sympy/__init__.py)"]
    assert run_checks(REPRO, empty, [FIXES / "add.diff"])["status"] == "broken"
    run = run_tool(TOOLS / "run_checks.py", REPRO, "--sympy", empty)
    assert run.returncode == 2 and "not a SymPy source tree" in run.stdout
    # A fix that deletes sympy/__init__.py leaves no SymPy to run against.
    delete = tmp_path / "delete.diff"
    text = (sympy_tree / "sympy" / "__init__.py").read_text().splitlines()
    delete.write_text("diff --git a/sympy/__init__.py b/sympy/__init__.py\ndeleted file mode 100644\n"
                      f"--- a/sympy/__init__.py\n+++ /dev/null\n@@ -1,{len(text)} +0,0 @@\n"
                      + "".join(f"-{t}\n" for t in text))
    result = run_checks(REPRO, sympy_tree, [delete])
    assert result["status"] == "broken"
    assert result["problems"] == ["with the fixes applied, the tree has no sympy/__init__.py"]


def test_fixes_need_git(monkeypatch, sympy_tree):
    import run_checks as module
    monkeypatch.setattr(module.shutil, "which", lambda name: None)
    result = run_checks(REPRO, sympy_tree, [FIXES / "add.diff"])
    assert result["status"] == "fix-does-not-apply"
    assert result["problems"] == ["git is needed to apply fixes; it is not on PATH"]


def test_broken_script(tmp_path, sympy_tree):
    script = tmp_path / "repro.py"
    script.write_text("print('OK [a]')\nraise RuntimeError('oops')\n")
    result = run_checks(script, sympy_tree)
    assert result["status"] == "broken" and result["exit_code"] == 99
    assert "RuntimeError: oops" in result["stderr"]
    script.write_text("print('OK [a]')\nraise SystemExit(1)\n")
    result = run_checks(script, sympy_tree)
    assert result["problems"] == ["exit status 1 but only OK lines printed"]


def test_hard_timeout_kills_the_process_group(tmp_path, sympy_tree):
    script = tmp_path / "repro.py"
    # A child process holding stdout open must be killed too, or the run would wait for it.
    script.write_text("import subprocess, sys, time\n"
                      "print('OK [a]', flush=True)\n"
                      "subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                      "time.sleep(60)\n")
    start = time.monotonic()
    result = run_checks(script, sympy_tree, timeout=1)
    assert time.monotonic() - start < 20
    assert result["status"] == "hard-timeout" and result["exit_code"] is None
    assert result["problems"] == ["killed after 1 s"]
    assert results(result) == {"a": ("ok", None)}


def run_tool(*args, cwd=None):
    return subprocess.run([sys.executable, "-I", *map(str, args)], capture_output=True, text=True, cwd=cwd)


def test_command_line_exit_status_and_json(sympy_tree, tmp_path):
    run = run_tool(TOOLS / "run_checks.py", REPRO, "--sympy", sympy_tree)
    assert run.returncode == 1 and "BUG [add 2 3] wrong-result: gave -1, expected 5" in run.stdout
    assert "status: ran; 4 checks, 3 BUG" in run.stdout
    run = run_tool(TOOLS / "run_checks.py", REPRO, "--sympy", sympy_tree, "--json",
                   "--fix", FIXES / "combined.diff")
    assert run.returncode == 0
    data = json.loads(run.stdout)
    assert set(data) == {"status", "problems", "checks", "exit_code", "seconds", "stderr"}
    assert data["status"] == "ran" and len(data["checks"]) == 4
    run = run_tool(TOOLS / "run_checks.py", REPRO, "--sympy", sympy_tree, "--fix", FIXES / "add.diff",
                   FIXES / "combined.diff")
    assert run.returncode == 2 and "fix-does-not-apply" in run.stdout
    assert run_tool(TOOLS / "run_checks.py", "--help").returncode == 0


def test_run_checks_works_alone(tmp_path, sympy_tree):
    """run_checks.py must work when copied alone into another folder."""
    alone = tmp_path / "alone"
    alone.mkdir()
    shutil.copy(TOOLS / "run_checks.py", alone)
    run = run_tool(alone / "run_checks.py", REPRO, "--sympy", sympy_tree, "--fix", FIXES / "combined.diff",
                   cwd=alone)
    assert run.returncode == 0, run.stdout + run.stderr


@pytest.mark.parametrize("tree", ["sympy_git", "sympy_tree"])
def test_copy_gets_a_version_file(request, tree, tmp_path):
    """A SymPy checkout asks git for its version; the copy for a fix has no .git, so it gets sympy/_version.py."""
    sympy = request.getfixturevalue(tree)
    script = tmp_path / "repro.py"
    script.write_text("from sympy._version import __version__\nprint(f'BUG [version] wrong-result: {__version__}')\n"
                      "raise SystemExit(1)\n")
    fix = [FIXES / "add.diff"]
    assert run_checks(script, sympy, fix)["checks"][0]["detail"] == "0+unknown.uninstalled"
    if tree == "sympy_tree":
        (sympy / "sympy" / "_version.py").write_text("__version__ = '1.99'\n__commit_id__ = None\n")
        assert run_checks(script, sympy, fix)["checks"][0]["detail"] == "1.99"


def test_long_detail_is_cut():
    checks, problems = parse_output("BUG [a] wrong-result: " + "x" * 600 + "\nBUG [b] exception: " + "y" * 500, 1)
    assert problems == []
    assert checks[0]["detail"] == "x" * 497 + "..." and checks[1]["detail"] == "y" * 500
