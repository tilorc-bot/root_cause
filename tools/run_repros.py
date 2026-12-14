#!/usr/bin/env python3
"""Run reproduction scripts with the exit-code contract and compare with the record.

    tools/run_repros.py --all
    tools/run_repros.py --changed-from origin/main --sympy-repo PATH --at-recorded-commit
    tools/run_repros.py --issue 31760

Each script runs as `python repro.py` in a fresh temporary directory, with
whatever SymPy the interpreter imports, under a timeout, and its output is
capped. Results are classified by tools/rclib/repro.py (0 without a BUG: line
fixed, 1 with a BUG: line bug present, anything else broken).

The re-run is compared with the entry's last_run (outcome, exit code, the
BUG line and the measured exception type). Output beyond 1 MB per stream is
cut, and a cut run counts as a broken script, never as a pass. The script
runs in its own process group, which is killed at the timeout and when the
script exits. With --at-recorded-commit (and --sympy-repo, a
SymPy git clone that the interpreter imports, e.g. installed with
`pip install -e`), each script runs at the SymPy commit its entry records,
so any difference means the recorded result is wrong. Without it, scripts run
on whatever SymPy is installed (normally master), and a difference means the
record is out of date (for example, the bug was fixed upstream).

Exit status 1 if any script is broken, timed out, or disagrees with its
record. Writes a Markdown table to $GITHUB_STEP_SUMMARY when set, and JSON to
--json-out.

This runs untrusted code from issue reports. Run it only where nothing
secret is reachable (the run-repros workflow has a read-only token and no
secrets).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rclib.common import entry_dir, iter_entry_dirs, load_json  # noqa: E402
from rclib.repro import DEFAULT_TIMEOUT, TIMEOUT_EXIT, classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_CAP = 1_000_000  # bytes kept per stream


def _drain(stream, buf: bytearray, cut: list):
    while True:
        chunk = stream.read(65536)
        if not chunk:
            return
        if len(buf) + len(chunk) > OUTPUT_CAP:
            cut.append(True)
        if len(buf) < OUTPUT_CAP:
            buf += chunk[: OUTPUT_CAP - len(buf)]


def _kill_group(p):
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def run_one(script: Path, timeout: int) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "repro.py"
        shutil.copy(script, dst)
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_TOKEN", "ACTIONS_"))}
        # Own process group, so children the script leaves behind are killed with it
        # and cannot hold the output pipes (and the runner) open past the timeout.
        p = subprocess.Popen([sys.executable, "repro.py"], cwd=tmp, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, env=env, start_new_session=True)
        out, err, cut = bytearray(), bytearray(), []
        ts = [threading.Thread(target=_drain, args=(p.stdout, out, cut), daemon=True),
              threading.Thread(target=_drain, args=(p.stderr, err, cut), daemon=True)]
        for t in ts:
            t.start()
        try:
            p.wait(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            timed_out = True
        _kill_group(p)
        p.wait()
        for t in ts:
            t.join(5)
        stdout, stderr = out.decode(errors="replace"), err.decode(errors="replace")
        res = classify(None if timed_out else p.returncode, stdout, timed_out, truncated=bool(cut))
        res["truncated"] = bool(cut)
        res.update(exit_code=TIMEOUT_EXIT if timed_out else p.returncode, stdout=stdout[-2000:],
                   stderr=(f"timed out after {timeout}s" if timed_out else stderr[-2000:]))
    return res


def checkout(repo: str, commit: str) -> str | None:
    p = subprocess.run(["git", "-C", repo, "checkout", "-q", "--detach", commit], capture_output=True, text=True)
    return None if p.returncode == 0 else p.stderr.strip()[:300]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--changed-from")
    g.add_argument("--issue", type=int, action="append")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--sympy-commit", default="unknown", help="label for the installed SymPy (reports only)")
    ap.add_argument("--sympy-repo", help="SymPy git clone the interpreter imports")
    ap.add_argument("--at-recorded-commit", action="store_true",
                    help="run each script at its entry's last_run.sympy_commit (needs --sympy-repo)")
    ap.add_argument("--json-out")
    a = ap.parse_args(argv)
    if a.at_recorded_commit and not a.sympy_repo:
        ap.error("--at-recorded-commit needs --sympy-repo")

    if a.all:
        nums = [int(d.name) for d in iter_entry_dirs(ROOT) if (d / "repro.py").is_file()]
    elif a.issue:
        nums = a.issue
    else:
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", "--diff-filter=d", f"{a.changed_from}...HEAD"],
                             capture_output=True, text=True, check=True).stdout
        nums = sorted({int(m.group(1)) for m in
                       (re.match(r"^catalogue/\d+xx/(\d+)/(repro\.py|entry\.json)$", l) for l in out.splitlines()) if m})
    jobs = []
    for n in nums:
        d = entry_dir(ROOT, n)
        try:
            e = load_json(d / "entry.json")
        except (OSError, ValueError):
            e = None
        lr = (e or {}).get("last_run") if isinstance(e, dict) else None
        jobs.append((n, d / "repro.py", lr, (e or {}).get("exception_type") if isinstance(e, dict) else None))
    if a.at_recorded_commit:
        jobs.sort(key=lambda j: (j[2] or {}).get("sympy_commit") or "")
    results = []
    current = None
    for n, script, lr, exc in jobs:
        if not script.is_file():
            if lr is None:
                continue  # no script and no recorded run: nothing to check
            results.append({"issue": n, "outcome": "missing", "exit_code": None, "mismatch": ["repro.py is missing"]})
            continue
        at = None
        if a.at_recorded_commit:
            at = (lr or {}).get("sympy_commit")
            if not at:
                results.append({"issue": n, "outcome": "missing", "exit_code": None,
                                "mismatch": ["repro.py exists but the entry records no last_run"]})
                continue
            if at != current:
                err = checkout(a.sympy_repo, at)
                if err:
                    results.append({"issue": n, "outcome": "missing", "exit_code": None,
                                    "mismatch": [f"cannot check out SymPy {at[:12]}: {err}"]})
                    continue
                current = at
        r = run_one(script, a.timeout)
        mismatch = []
        if lr is None:
            mismatch.append("the entry records no last_run")
        else:
            if r["outcome"] != lr.get("outcome"):
                mismatch.append(f"outcome {r['outcome']}, recorded {lr.get('outcome')}")
            if r["exit_code"] != lr.get("exit_code"):
                mismatch.append(f"exit {r['exit_code']}, recorded {lr.get('exit_code')}")
            if r["outcome"] == "bug-present" and r["exception_type"] != exc:
                mismatch.append(f"exception type {r['exception_type']}, recorded {exc}")
            if r["bug_line"] != lr.get("bug_line"):
                mismatch.append(f"BUG line {r['bug_line']!r}, recorded {lr.get('bug_line')!r}")
        r.update(issue=n, recorded=lr, ran_at_commit=at or a.sympy_commit, mismatch=mismatch)
        results.append(r)
        print(f"issue {n}: {r['outcome']} (exit {r['exit_code']}) at {(at or a.sympy_commit)[:12]}"
              + (f" -- MISMATCH: {'; '.join(mismatch)}" if mismatch else ""), flush=True)

    broken = [r for r in results if r["outcome"] in ("script-error", "timeout", "missing")]
    mism = [r for r in results if r.get("mismatch")]
    where = "the commit each entry records" if a.at_recorded_commit else f"SymPy `{a.sympy_commit[:12]}`"
    md = [f"## Reproduction scripts on {where}\n",
          "| Issue | Result | Exit | BUG line | Recorded | Mismatch |", "| --- | --- | --- | --- | --- | --- |"]
    for r in results:
        rec = (r.get("recorded") or {})
        bug = (r.get("bug_line") or "").replace("|", "\\|")[:160]
        mm = "; ".join(r.get("mismatch") or []).replace("|", "\\|")
        md.append(f"| {r['issue']} | {r['outcome']} | {r['exit_code']} | {bug} | "
                  f"{rec.get('outcome', '')} (exit {rec.get('exit_code', '')}) | {mm} |")
    md.append(f"\n{len(results)} script(s), {len(broken)} broken or timed out, {len(mism)} disagree with the record.")
    if mism and not a.at_recorded_commit:
        md.append("\nOn master a disagreement usually means the record is out of date (for example the bug "
                  "was fixed upstream): re-run the script and update last_run.")
    for r in broken:
        if r.get("stderr"):
            md.append(f"\n<details><summary>issue {r['issue']} stderr</summary>\n\n```\n{r['stderr'][-1500:]}\n```\n</details>")
    text = "\n".join(md) + "\n"
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)
    if a.json_out:
        Path(a.json_out).write_text(json.dumps({"sympy_commit": a.sympy_commit, "at_recorded_commit": a.at_recorded_commit,
                                                "results": results}, indent=2))
    sys.exit(1 if broken or mism else 0)


if __name__ == "__main__":
    main()
