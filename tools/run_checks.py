#!/usr/bin/env python3
"""Run one repro.py against a SymPy source tree and parse its checks.

    python run_checks.py REPRO_PY --sympy PATH [--fix DIFF ...] [--timeout SECONDS] [--json]

The script runs in a subprocess with PATH first on PYTHONPATH (so `import
sympy` gets that tree), in an empty temporary working directory, and is
killed with its whole process group after --timeout seconds (default 120).

With --fix, a throwaway copy of the tree is made (`git archive HEAD` when
PATH is a git checkout, otherwise a plain copy), the diffs are applied to the
copy in the order given, and the script runs against the copy. PATH itself is
never changed. PATH need not be a git checkout. As the copy has no .git, a
sympy/_version.py is added to it when missing (copied from PATH, or SymPy's
fallback version "0+unknown.uninstalled"), since SymPy otherwise asks git
for its version. --fix needs git (`git apply`). PATH must contain
sympy/__init__.py, so that an installed SymPy is never used by mistake.

The script contract: one line per check on stdout and nothing else,

    OK [name]
    BUG [name] kind: detail

with kind one of wrong-result, exception, timeout; exit status 0 when every
line is OK, 1 when at least one is BUG. A detail longer than 500 characters
is cut to its first 497 and "...". Names are 1 to 60 characters with no
']', '/' or newline, unique within the script; at least one check.

Result status: ran, broken (output or exit status breaks the contract, the
script raised an uncaught exception, or PATH is not a SymPy tree),
hard-timeout, fix-does-not-apply. Exit status of this tool: 0 when it ran and
every check is OK, 1 when it ran with at least one BUG, 2 otherwise.

This file is self-contained (standard library only) so that it can be
copied alone into another directory.
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

KINDS = ("wrong-result", "exception", "timeout")
NAME = r"([^\]/\n]{1,60})"
OK_LINE = re.compile(rf"OK \[{NAME}\]\Z")
BUG_LINE = re.compile(rf"BUG \[{NAME}\] ({'|'.join(KINDS)}): (.*\S.*)\Z")
DEFAULT_TIMEOUT = 120
MAX_DETAIL = 500  # a longer detail is cut to its first 497 characters and "..."
RAISED = 99  # exit status of the wrapper when the script raises an uncaught exception
# Runs the script as __main__ (argv[0] and __file__ are its path). SystemExit
# passes through unchanged; any other uncaught exception prints its traceback
# and exits with RAISED, so that it cannot pass for "a check failed" (exit 1).
WRAPPER = f"""
import runpy, sys, traceback
sys.argv = sys.argv[1:]
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit:
    raise
except BaseException:
    traceback.print_exc()
    sys.exit({RAISED})
"""


def parse_output(stdout, exit_code):
    """Parse a script's stdout per the contract. Return (checks, problems)."""
    checks, problems, seen = [], [], set()
    lines = stdout.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    for n, line in enumerate(lines, 1):
        ok, bug = OK_LINE.match(line), BUG_LINE.match(line)
        if ok:
            check = {"name": ok.group(1), "result": "ok", "kind": None, "detail": None}
        elif bug:
            detail = bug.group(3)
            if len(detail) > MAX_DETAIL:
                detail = detail[:MAX_DETAIL - 3] + "..."
            check = {"name": bug.group(1), "result": "bug", "kind": bug.group(2), "detail": detail}
        else:
            problems.append(f"stdout line {n} does not follow the contract: {line[:200]!r}")
            continue
        if check["name"] in seen:
            problems.append(f"stdout line {n}: duplicate check name {check['name']!r}")
            continue
        seen.add(check["name"])
        checks.append(check)
    if not checks:
        problems.append("no checks printed")
    bugs = any(c["result"] == "bug" for c in checks)
    if exit_code == RAISED:
        problems.append(f"exit status {RAISED}: the script raised an uncaught exception (traceback on stderr)")
    elif exit_code not in (0, 1):
        problems.append(f"exit status {exit_code} (must be 0 or 1)")
    elif checks and exit_code != int(bugs):
        problems.append(f"exit status {exit_code} but {'a BUG line' if bugs else 'only OK lines'} printed")
    return checks, problems


def copy_tree(sympy, dest):
    """Copy the SymPy tree at `sympy` to `dest` (which must not exist), without .git."""
    if (Path(sympy) / ".git").exists():
        dest.mkdir()
        archive = subprocess.Popen(["git", "-C", str(sympy), "archive", "HEAD"], stdout=subprocess.PIPE)
        tar = subprocess.run(["tar", "-x", "-C", str(dest)], stdin=archive.stdout, capture_output=True)
        archive.stdout.close()
        if archive.wait() or tar.returncode:
            raise RuntimeError(f"could not copy {sympy} with git archive: {tar.stderr.decode()}")
    else:
        shutil.copytree(sympy, dest, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    # A SymPy checkout finds its version with git, which the copy lacks. Give the
    # copy the original's generated version file, or SymPy's own fallback version.
    version = Path(sympy) / "sympy" / "_version.py"
    if (dest / "sympy").is_dir() and not (dest / "sympy" / "_version.py").exists():
        if version.is_file():
            shutil.copy(version, dest / "sympy" / "_version.py")
        else:
            (dest / "sympy" / "_version.py").write_text('__version__ = "0+unknown.uninstalled"\n__commit_id__ = None\n')


def apply_diff(tree, diff):
    """Apply one diff inside `tree`. Return an error message, or None."""
    # The ceiling stops git from treating a repository above the copy as its own.
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(Path(tree).parent))
    r = subprocess.run(["git", "apply", str(Path(diff).resolve())], cwd=tree, env=env, capture_output=True,
                       text=True)
    if r.returncode:
        return f"{Path(diff).name} does not apply: {' '.join((r.stderr + r.stdout).split())}"
    return None


def run_script(repro, tree, timeout):
    """Run repro.py against `tree`. Return (exit_code or None on timeout, stdout, stderr, seconds)."""
    env = dict(os.environ, PYTHONPATH=str(Path(tree).resolve()))
    with tempfile.TemporaryDirectory(prefix="run_checks-cwd-") as cwd:
        start = time.monotonic()
        # -P: put neither the script's folder nor the working directory on sys.path.
        proc = subprocess.Popen([sys.executable, "-P", "-c", WRAPPER, str(Path(repro).resolve())], cwd=cwd, env=env,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                start_new_session=True)
        try:
            out, err = proc.communicate(timeout=timeout)
            code = proc.returncode
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            out, err = proc.communicate()
            code = None
        seconds = round(time.monotonic() - start, 1)
    return code, out.decode("utf-8", "replace"), err.decode("utf-8", "replace"), seconds


def empty_result(status="ran", problems=()):
    return {"status": status, "problems": list(problems), "checks": [], "exit_code": None, "seconds": None,
            "stderr": ""}


def prepare_tree(sympy, fixes, dest):
    """Copy the SymPy tree at `sympy` to `dest` (which must not exist) and apply `fixes` to the copy in order.

    Return (status, problems): (None, []) when the patched tree is ready, else
    ("fix-does-not-apply" or "broken", [messages]). Scripts can then be run
    against `dest` with run_in_tree, as many as needed."""
    if not (Path(sympy) / "sympy" / "__init__.py").is_file():
        return "broken", [f"{sympy} is not a SymPy source tree (no sympy/__init__.py)"]
    if not shutil.which("git"):
        return "fix-does-not-apply", ["git is needed to apply fixes; it is not on PATH"]
    copy_tree(sympy, Path(dest))
    errors = [e for e in (apply_diff(dest, d) for d in fixes) if e]
    if errors:
        return "fix-does-not-apply", errors
    if not (Path(dest) / "sympy" / "__init__.py").is_file():
        return "broken", ["with the fixes applied, the tree has no sympy/__init__.py"]
    return None, []


def run_in_tree(repro, tree, timeout=DEFAULT_TIMEOUT):
    """Run `repro` against the SymPy tree `tree` as it is. Return the result dict."""
    if not (Path(tree) / "sympy" / "__init__.py").is_file():
        return empty_result("broken", [f"{tree} is not a SymPy source tree (no sympy/__init__.py)"])
    result = empty_result()
    code, out, err, seconds = run_script(repro, tree, timeout)
    result.update(exit_code=code, seconds=seconds, stderr=err[-3000:])
    result["checks"], problems = parse_output(out, code)
    if code is None:
        result.update(status="hard-timeout", problems=[f"killed after {timeout:g} s"])
    elif problems:
        result.update(status="broken", problems=problems)
    return result


def run_checks(repro, sympy, fixes=(), timeout=DEFAULT_TIMEOUT):
    """Run `repro` against the SymPy tree `sympy`, with `fixes` applied to a copy. Return the result dict."""
    if not fixes:
        return run_in_tree(repro, sympy, timeout)
    with tempfile.TemporaryDirectory(prefix="run_checks-") as tmp:
        tree = Path(tmp) / "sympy"
        status, problems = prepare_tree(sympy, fixes, tree)
        if status:
            return empty_result(status, problems)
        return run_in_tree(repro, tree, timeout)


def format_result(result):
    lines = []
    for c in result["checks"]:
        lines.append(f"OK [{c['name']}]" if c["result"] == "ok" else f"BUG [{c['name']}] {c['kind']}: {c['detail']}")
    bugs = sum(c["result"] == "bug" for c in result["checks"])
    lines.append(f"status: {result['status']}; {len(result['checks'])} checks, {bugs} BUG; "
                 f"exit status {result['exit_code']}; {result['seconds']} s")
    lines += [f"problem: {p}" for p in result["problems"]]
    if result["status"] != "ran" and result["stderr"].strip():
        lines += ["stderr (end):", result["stderr"].rstrip()]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repro", metavar="REPRO_PY", help="the script to run")
    parser.add_argument("--sympy", metavar="PATH", required=True,
                        help="a SymPy source tree (the folder that contains the sympy package)")
    parser.add_argument("--fix", metavar="DIFF", nargs="+", action="extend", default=[],
                        help="diff(s) to apply to a copy of the tree before running")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, metavar="SECONDS",
                        help=f"kill the script after this long (default {DEFAULT_TIMEOUT})")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args(argv)
    result = run_checks(args.repro, args.sympy, args.fix, args.timeout)
    print(json.dumps(result, indent=2) if args.json else format_result(result))
    if result["status"] != "ran":
        return 2
    return 1 if any(c["result"] == "bug" for c in result["checks"]) else 0


if __name__ == "__main__":
    sys.exit(main())
