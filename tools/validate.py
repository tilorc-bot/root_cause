#!/usr/bin/env python3
"""Validate the catalogue (no LLM). Exit 1 if anything is wrong.

Checks every catalogue entry and cluster record against schema/ and
schema/vocabulary.yml, and the entry requirements:

* kind from the vocabulary;
* repro.py meeting the contract, or a no_script_reason from the vocabulary;
* for bugs: symptom and at least one location record;
* the last recorded run of repro.py on SymPy master, with the commit;
* provenance (model, reasoning effort, prompt version, date) on every
  model-written file.

Options:
  --pr-base REF          also require a complete entry for every issue whose
                         index/ or catalogue/ files differ from REF (used on
                         pull requests: an add-issue PR fails until the
                         entry is filled in)
  --require N            require an entry for issue N (repeatable)
  --check-names          import SymPy and resolve entry points and features
  --sympy-repo PATH      check every location record against this SymPy git
                         clone at the location's recorded commit
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rclib.common import iter_cluster_dirs, iter_entry_dirs, load_json  # noqa: E402
from rclib.validate import Catalogue, check_names  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PATH_RE = re.compile(r"^(?:index|catalogue)/\d+xx/(\d+)/")


def changed_issues(base: str) -> set[int]:
    out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", f"{base}...HEAD"],
                         capture_output=True, text=True, check=True).stdout
    return {int(m.group(1)) for m in map(PATH_RE.match, out.splitlines()) if m}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pr-base")
    ap.add_argument("--require", type=int, action="append", default=[])
    ap.add_argument("--check-names", action="store_true")
    ap.add_argument("--sympy-repo")
    a = ap.parse_args(argv)

    cat = Catalogue(ROOT)
    require = set(a.require)
    if a.pr_base:
        require |= changed_issues(a.pr_base)
    errs = cat.validate_all(require)
    entries = []
    for d in iter_entry_dirs(ROOT):
        try:
            e = load_json(d / "entry.json")
            if not cat.entry_validator.is_valid(e):
                continue
            entries.append(e)
        except (OSError, ValueError):
            pass
    if a.check_names:
        errs += check_names(entries, cat.vocab)
    if a.sympy_repo:
        from rclib.locations import check_at_commit
        locs = [(f"issue {e['issue']}", l) for e in entries for l in e["locations"]]
        for d in iter_cluster_dirs(ROOT):
            try:
                locs += [(f"cluster {d.name[:4]}", l) for l in load_json(d / "cluster.json")["locations"]]
            except (OSError, ValueError, KeyError):
                pass
        for who, loc in locs:
            errs += [f"{who}: location: {m}" for m in check_at_commit(a.sympy_repo, loc)]

    lines = [f"Validated {len(entries)} complete entries"
             + (f"; required entries for issues {sorted(require)}" if require else "")]
    if errs:
        lines.append(f"\n{len(errs)} problem(s):")
        lines += [f"- {e}" for e in errs]
    else:
        lines.append("\nNo problems.")
    text = "\n".join(lines)
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("## Catalogue validation\n\n" + text + "\n")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
