"""The reproduction-script contract, the classification of a run, and the
static check that a script asserts behaviour.

Contract for catalogue/<shard>/<n>/repro.py:

* exit 0  -- the correct behaviour was observed (the bug is fixed). The
  script prints no "BUG:" line;
* exit 1  -- the bug is still present. Before exiting 1 the script prints one
  line to stdout starting with "BUG:" that says what was observed. When the
  bug is an exception, the line is "BUG: exception <ExceptionType>: <message>",
  built from the caught exception (type(e).__name__), so the exception type is
  measured, not judged;
* anything else -- the script itself is broken.

Contradictory runs are counted as broken scripts: exit 1 without a "BUG:"
line (an uncaught exception also makes Python exit 1), exit 0 with one, and
any run whose output was longer than the runner keeps (the part that was cut
could hold a "BUG:" line). The BUG line should be deterministic (no timings
or object addresses): re-runs compare it with the recorded one.

Scripts must assert the correct behaviour (compare against the right answer,
or check that no exception is raised), not just print a result. The static
check below (static_errors) looks for the shape of such a script: a "BUG:"
string in the code (comments do not count), a comparison that involves a
computed value, an assertion, or an exception handler that reports a BUG
line or exits non-zero, and an explicit exit that can be non-zero. It cannot
prove that the check is reachable or meaningful; it only rejects scripts
that plainly cannot fail, such as a script that only prints.
A script for a hang must bound its own run time (for example with
signal.alarm) and report "BUG: timeout ..."; the runner's outer timeout only
catches scripts that fail to do so, and is reported as "timeout".
"""

from __future__ import annotations

import ast
import re

BUG_EXC_RE = re.compile(r"^BUG: exception ([A-Za-z_][A-Za-z0-9_.]*)")
DEFAULT_TIMEOUT = 300
OUTCOMES = ("fixed", "bug-present", "script-error", "timeout")
# exit_code recorded for a run that the runner had to stop
TIMEOUT_EXIT = -1


def first_bug_line(stdout: str | None) -> str | None:
    for line in (stdout or "").splitlines():
        if line.startswith("BUG:"):
            return line.strip()[:500]
    return None


def classify(exit_code: int | None, stdout: str, timed_out: bool = False, truncated: bool = False) -> dict:
    """Outcome of one run. `stdout` is the start of the output; `truncated` says it was cut.

    Every runner (CI, the gate, the replay) classifies through this function
    with the same rule for cut output, so before/after comparisons agree."""
    bug_line = first_bug_line(stdout)
    exception_type = None
    if timed_out or exit_code is None:
        outcome = "timeout"
    elif truncated:
        outcome = "script-error"  # the cut part could hold a BUG: line, or contradict the one seen
    elif exit_code == 0 and not bug_line:
        outcome = "fixed"
    elif exit_code == 1 and bug_line:
        outcome = "bug-present"
        m = BUG_EXC_RE.match(bug_line)
        if m:
            exception_type = m.group(1)
    else:
        outcome = "script-error"
    return {"outcome": outcome, "bug_line": bug_line if outcome == "bug-present" else None,
            "exception_type": exception_type}


def last_run_errors(lr: dict) -> list[str]:
    """Contradictions inside a recorded last_run (exit code, outcome and BUG line)."""
    errs = []
    code, outcome, bug = lr.get("exit_code"), lr.get("outcome"), lr.get("bug_line")
    if outcome == "timeout":
        if code != TIMEOUT_EXIT:
            errs.append(f"outcome timeout needs exit_code {TIMEOUT_EXIT}, got {code}")
        return errs
    if code == TIMEOUT_EXIT:
        errs.append(f"exit_code {TIMEOUT_EXIT} is only recorded for a timeout, not {outcome}")
        return errs
    if bug is not None and not str(bug).startswith("BUG:"):
        errs.append("bug_line must start with 'BUG:'")
    want = classify(code, bug or "")["outcome"]
    if outcome != want:
        errs.append(f"outcome {outcome} contradicts exit code {code} "
                    f"{'with' if bug else 'without'} a BUG: line (that is {want})")
    if outcome != "bug-present" and bug is not None:
        errs.append(f"bug_line is only recorded for bug-present, not {outcome}")
    return errs


_EXIT_FUNCS = {("sys", "exit"), (None, "exit"), (None, "quit"), ("os", "_exit")}


def _exit_can_fail(node: ast.AST) -> bool:
    """An exit call or raise SystemExit whose code is not a constant 0/None/False."""
    args = None
    if isinstance(node, ast.Call):
        f = node.func
        key = (f.value.id, f.attr) if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) else \
            (None, f.id) if isinstance(f, ast.Name) else None
        if key in _EXIT_FUNCS:
            args = node.args
    elif isinstance(node, ast.Raise) and node.exc is not None:
        exc = node.exc
        if isinstance(exc, ast.Call) and isinstance(exc.func, ast.Name) and exc.func.id == "SystemExit":
            args = exc.args
        elif isinstance(exc, ast.Name) and exc.id == "SystemExit":
            return False
    if args is None:
        return False
    if not args:
        return False
    a = args[0]
    return not (isinstance(a, ast.Constant) and a.value in (0, None, False))


def _computed(node: ast.AST) -> bool:
    """A comparison operand that is not a literal (so the comparison can go either way)."""
    return not isinstance(node, ast.Constant) and not (
        isinstance(node, (ast.Tuple, ast.List)) and all(isinstance(e, ast.Constant) for e in node.elts))


def _reports_failure(nodes) -> bool:
    """Code that prints a BUG: line or exits non-zero."""
    for n in nodes:
        for sub in ast.walk(n):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, str) and "BUG:" in sub.value:
                return True
            if _exit_can_fail(sub):
                return True
    return False


def static_errors(text: str) -> list[str]:
    """Static evidence that a script asserts behaviour rather than just printing.

    Not a proof: it rejects print-only scripts and scripts that plainly cannot
    fail. A check that is unreachable at run time (if False: ...) is not caught."""
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return [f"does not parse: {e}"]
    has_bug_str = has_check = has_exit = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and "BUG:" in node.value:
            has_bug_str = True
        elif isinstance(node, ast.Compare) and any(_computed(x) for x in [node.left, *node.comparators]):
            has_check = True
        elif isinstance(node, ast.Assert) and _computed(node.test):
            has_check = True
        elif isinstance(node, ast.Call) and isinstance(node.func, (ast.Attribute, ast.Name)) and \
                (node.func.attr if isinstance(node.func, ast.Attribute) else node.func.id) in (
                    "equals", "isinstance", "allclose", "isclose", "almosteq"):
            has_check = True
        elif isinstance(node, ast.Try) or (hasattr(ast, "TryStar") and isinstance(node, ast.TryStar)):
            # "no exception is raised": the handler is where the failure is reported
            if any(_reports_failure(h.body) for h in node.handlers):
                has_check = True
        if _exit_can_fail(node):
            has_exit = True
    errs = []
    if not has_bug_str:
        errs.append("no 'BUG:' string in the code (comments do not count)")
    if not has_check:
        errs.append("no check: no comparison with a computed value, assertion, or exception handler that "
                    "reports a BUG line; the script must check the correct behaviour, not just print")
    if not has_exit:
        errs.append("no explicit non-zero exit (sys.exit(1), raise SystemExit(...))")
    return errs
