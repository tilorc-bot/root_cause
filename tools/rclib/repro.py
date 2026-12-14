"""The reproduction-script contract and the classification of a run.

Contract for catalogue/<shard>/<n>/repro.py:

* exit 0  -- the correct behaviour was observed (the bug is fixed);
* exit 1  -- the bug is still present. Before exiting 1 the script prints one
  line to stdout starting with "BUG:" that says what was observed. When the
  bug is an exception, the line is "BUG: exception <ExceptionType>: <message>",
  built from the caught exception (type(e).__name__), so the exception type is
  measured, not judged;
* anything else -- the script itself is broken.

An uncaught exception also makes Python exit 1, so an exit 1 without a "BUG:"
line is classified as a broken script. Scripts must assert the correct
behaviour (compare against the right answer), not just print a result. A
script for a hang must bound its own run time (for example with
signal.alarm) and report "BUG: timeout ..."; the runner's outer timeout only
catches scripts that fail to do so, and is reported as "timeout".
"""

from __future__ import annotations

import re

BUG_EXC_RE = re.compile(r"^BUG: exception ([A-Za-z_][A-Za-z0-9_.]*)")
DEFAULT_TIMEOUT = 300


def classify(exit_code: int | None, stdout: str, timed_out: bool = False) -> dict:
    bug_line = None
    for line in (stdout or "").splitlines():
        if line.startswith("BUG:"):
            bug_line = line.strip()[:500]
            break
    exception_type = None
    if timed_out:
        outcome = "timeout"
    elif exit_code == 0:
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
