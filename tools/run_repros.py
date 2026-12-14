#!/usr/bin/env python3
"""Run reproduction scripts with the exit-code contract and report per issue.

    tools/run_repros.py --all
    tools/run_repros.py --changed-from origin/main
    tools/run_repros.py --issue 31760

Each script runs as `python repro.py` in a fresh temporary directory, with
whatever SymPy the interpreter imports, under a timeout. Results are
classified by tools/rclib/repro.py (0 fixed, 1 with a BUG: line bug present,
anything else broken). The script exits 1 if any script is broken or timed
out; "bug present" is the expected state for an open issue and is not a
failure. Writes a Markdown table to $GITHUB_STEP_SUMMARY when set, and JSON
to --json-out.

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
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rclib.common import entry_dir, iter_entry_dirs, load_json  # noqa: E402
from rclib.repro import DEFAULT_TIMEOUT, classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def run_one(script: Path, timeout: int) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "repro.py"
        shutil.copy(script, dst)
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_TOKEN", "ACTIONS_"))}
        try:
            p = subprocess.run([sys.executable, "repro.py"], cwd=tmp, capture_output=True, text=True,
                               timeout=timeout, env=env)
            res = classify(p.returncode, p.stdout)
            res.update(exit_code=p.returncode, stdout=p.stdout[-2000:], stderr=p.stderr[-2000:])
        except subprocess.TimeoutExpired as e:
            res = classify(None, (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or ""), True)
            res.update(exit_code=None, stdout="", stderr=f"timed out after {timeout}s")
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--changed-from")
    g.add_argument("--issue", type=int, action="append")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--sympy-commit", default="unknown")
    ap.add_argument("--json-out")
    a = ap.parse_args(argv)

    if a.all:
        nums = [int(d.name) for d in iter_entry_dirs(ROOT) if (d / "repro.py").is_file()]
    elif a.issue:
        nums = a.issue
    else:
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", f"{a.changed_from}...HEAD"],
                             capture_output=True, text=True, check=True).stdout
        nums = sorted({int(m.group(1)) for m in
                       (re.match(r"^catalogue/\d+xx/(\d+)/repro\.py$", l) for l in out.splitlines()) if m})
    results = []
    for n in nums:
        d = entry_dir(ROOT, n)
        script = d / "repro.py"
        if not script.is_file():
            results.append({"issue": n, "outcome": "missing", "exit_code": None})
            continue
        recorded = None
        try:
            recorded = (load_json(d / "entry.json").get("last_run") or {}).get("outcome")
        except (OSError, ValueError, AttributeError):
            pass
        r = run_one(script, a.timeout)
        r.update(issue=n, recorded_outcome=recorded)
        results.append(r)
        print(f"issue {n}: {r['outcome']} (exit {r['exit_code']})"
              + (f" -- recorded {recorded}" if recorded and recorded != r["outcome"] else ""), flush=True)

    bad = [r for r in results if r["outcome"] in ("script-error", "timeout", "missing")]
    md = [f"## Reproduction scripts on SymPy `{a.sympy_commit[:12]}`\n",
          "| Issue | Result | Exit | BUG line | Recorded in entry |", "| --- | --- | --- | --- | --- |"]
    for r in results:
        note = r.get("recorded_outcome") or ""
        if note and note != r["outcome"]:
            note += " (changed)"
        bug = (r.get("bug_line") or "").replace("|", "\\|")[:160]
        md.append(f"| {r['issue']} | {r['outcome']} | {r['exit_code']} | {bug} | {note} |")
    md.append(f"\n{len(results)} script(s), {len(bad)} broken or timed out.")
    for r in bad:
        if r.get("stderr"):
            md.append(f"\n<details><summary>issue {r['issue']} stderr</summary>\n\n```\n{r['stderr'][-1500:]}\n```\n</details>")
    text = "\n".join(md) + "\n"
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)
    if a.json_out:
        Path(a.json_out).write_text(json.dumps({"sympy_commit": a.sympy_commit, "results": results}, indent=2))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
