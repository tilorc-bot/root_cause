#!/usr/bin/env python3
"""Rebuild the derived files (no LLM):

    derived/locations.json        every location record of every entry and
                                  cluster, re-resolved against a SymPy commit,
                                  plus an index from symbol and from file to
                                  the issues and clusters that point there
    derived/upstream-labels.json  per entry: suggested upstream labels, and a
                                  flag when the catalogue's labels disagree
                                  with the upstream ones

    tools/derive.py --sympy-repo ~/sympy [--target origin/master]

"Which issues involve Expr._eval_interval?" is then a lookup in
derived/locations.json["by_symbol"]. Status per location: found (symbol and
snippet match), symbol-only (symbol found, snippet changed), renamed (file
was renamed), snippet-only (symbol gone, snippet found), stale (neither).

Entry points are mapped to their defining modules by importing SymPy; if
SymPy cannot be imported that part of the upstream-label comparison is
skipped and noted.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rclib.common import dump_json, index_dir, iter_cluster_dirs, iter_entry_dirs, load_json, load_yaml  # noqa: E402
from rclib.locations import build_index, resolve, rev_parse  # noqa: E402
from rclib.upstream import compare  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def collect(root: Path):
    """(ref, location) pairs and complete entries from a catalogue tree."""
    entries, locs = [], []
    for d in iter_entry_dirs(root):
        try:
            e = load_json(d / "entry.json")
        except (OSError, ValueError):
            continue
        if not isinstance(e, dict) or "locations" not in e:
            continue
        entries.append(e)
        locs += [(f"issue:{e['issue']}", l) for l in e["locations"]]
    for d in iter_cluster_dirs(root):
        try:
            c = load_json(d / "cluster.json")
        except (OSError, ValueError):
            continue
        locs += [(f"cluster:{c['id']}", l) for l in c.get("locations", [])]
    return entries, locs


def locations_index(locs, sympy_repo: str, target: str) -> dict:
    sha = rev_parse(sympy_repo, target)
    rows, recs = [], []
    for ref, loc in locs:
        res = resolve(sympy_repo, loc, sha)
        rows.append({"ref": ref, "kind": loc["kind"], "recorded": {k: loc[k] for k in ("sympy_commit", "path", "lines", "symbol")},
                     "current": res})
        recs.append((ref, loc, res))
    return {"sympy_commit": sha, "locations": rows, **build_index(recs)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sympy-repo", required=True)
    ap.add_argument("--target", default="origin/master")
    a = ap.parse_args(argv)
    entries, locs = collect(ROOT)
    dump_json(locations_index(locs, a.sympy_repo, a.target), ROOT / "derived" / "locations.json")

    mapping = load_yaml(ROOT / "schema" / "upstream-labels.yml")
    try:
        from rclib.validate import entry_point_modules
        import sympy  # noqa: F401
        epm = entry_point_modules
        note = None
    except ImportError:
        epm = lambda eps: []  # noqa: E731
        note = "SymPy not importable: entry points were not mapped to modules"
    out = {"note": note, "entries": {}}
    for e in entries:
        meta = index_dir(ROOT, e["issue"]) / "issue.json"
        upstream = load_json(meta)["labels"] if meta.is_file() else []
        r = compare(e, upstream, mapping, epm(e.get("entry_points", [])))
        out["entries"][str(e["issue"])] = {"upstream": upstream, **r}
    dump_json(out, ROOT / "derived" / "upstream-labels.json")
    print(f"{len(locs)} locations, {len(entries)} entries", file=sys.stderr)


if __name__ == "__main__":
    main()
