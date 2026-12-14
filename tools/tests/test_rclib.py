"""Tests for tools/rclib (no SymPy, no network): python -m pytest -q tools/tests"""
from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from rclib.common import provenance_line  # noqa: E402
from rclib.locations import build_index, resolve  # noqa: E402
from rclib.repro import classify, last_run_errors, static_errors  # noqa: E402
from rclib.validate import Catalogue, evidence_section_errors, placeholder_commit  # noqa: E402

SHA = "2ab88a235492ff3805a1fc2fe033147df403a78c"
PROV = {"model": "gpt-test", "reasoning_effort": "high", "prompt_version": "review-v2", "date": "2026-12-14"}
GOOD_SCRIPT = f"""# {provenance_line(PROV)}
import sys
from sympy import S
got = S(1) + 1
if got != 2:
    print(f"BUG: got {{got}}")
    sys.exit(1)
"""


@pytest.fixture()
def root(tmp_path):
    shutil.copytree(ROOT / "schema", tmp_path / "schema")
    (tmp_path / "clusters").mkdir()
    shutil.copy(ROOT / "clusters" / "rejected.json", tmp_path / "clusters" / "rejected.json")
    for n in (31760, 30319):
        d = tmp_path / "index" / f"{n // 100}xx" / str(n)
        d.mkdir(parents=True)
        (d / "issue.json").write_text("{}")
    return tmp_path


def entry(**kw):
    e = {
        "schema_version": 2, "issue": 31760, "summary": "integrate returns a negative value.",
        "kind": "bug", "symptom": "wrong-result", "mechanism": None, "features": [], "entry_points": [],
        "component": ["core.expr"], "exception_type": None,
        "regression": {"status": "unknown", "introduced_in": None, "source": None},
        "proposed_terms": [],
        "locations": [{"kind": "failure-site", "source": "llm", "sympy_commit": SHA, "path": "sympy/core/expr.py",
                       "lines": [1, 2], "symbol": "sympy.core.expr.Expr", "snippet": "x"}],
        "reproduction": {"script": "repro.py", "no_script_reason": None, "explanation": "asserts the value"},
        "last_run": {"exit_code": 1, "outcome": "bug-present", "sympy_commit": SHA, "ran_at": "2026-12-14T17:29:43Z",
                     "runner": "test", "bug_line": "BUG: got 3"},
        "duplicates": {"reviewed": True, "answer": "No duplicate found; searched the index.", "considered": [], "clusters": []},
        "working_diff": None,
        "provenance": PROV,
    }
    for k, v in kw.items():
        e[k] = v
    return e


def errs(root, e, script=GOOD_SCRIPT, diff=None):
    return Catalogue(root).check_entry_obj(e, "t", script, e["issue"], diff)


def test_valid_entry(root):
    assert errs(root, entry()) == []


def test_print_only_script_fails(root):
    s = f"# {provenance_line(PROV)}\n# Contract: exit 1 with a 'BUG:' line\nprint(1 + 1)\n"
    out = errs(root, entry(), s)
    assert any("BUG:" in x for x in out) and any("comparison" in x for x in out)
    s2 = f"# {provenance_line(PROV)}\nimport sys\nprint('BUG: always')\nsys.exit(1)\n"
    assert any("comparison" in x or "branch" in x for x in errs(root, entry(), s2))


@pytest.mark.parametrize("lr", [
    {"exit_code": 0, "outcome": "fixed", "bug_line": "BUG: still"},        # exit 0 with a BUG line
    {"exit_code": 1, "outcome": "bug-present", "bug_line": None},          # exit 1 without one
    {"exit_code": 2, "outcome": "fixed", "bug_line": None},                # verdict vs exit code
    {"exit_code": 0, "outcome": "bug-present", "bug_line": "BUG: x"},
    {"exit_code": 1, "outcome": "script-error", "bug_line": None},         # broken script
    {"exit_code": 0, "outcome": "timeout", "bug_line": None},
])
def test_contradictory_last_run(root, lr):
    base = entry()["last_run"]
    e = entry(last_run={**base, **lr}, exception_type=None)
    assert errs(root, e), lr


def test_classify_contract():
    assert classify(0, "BUG: x")["outcome"] == "script-error"
    assert classify(1, "")["outcome"] == "script-error"
    assert classify(1, "BUG: exception TypeError: no")["exception_type"] == "TypeError"
    assert classify(0, "ok")["outcome"] == "fixed"
    assert last_run_errors({"exit_code": 1, "outcome": "bug-present", "bug_line": "BUG: x"}) == []


@pytest.mark.parametrize("sha", ["0" * 40, "deadbeef" * 5, "0123456789abcdef" * 2 + "01234567", "ab" * 20])
def test_placeholder_commits(root, sha):
    assert placeholder_commit(sha)
    e = entry()
    e["last_run"]["sympy_commit"] = sha
    assert any("placeholder" in x for x in errs(root, e))


def test_real_commit_is_not_placeholder():
    assert not placeholder_commit(SHA)


@pytest.mark.parametrize("field,value", [("ran_at", "2026-13-40T00:00:00Z"), ("ran_at", "yesterday"),
                                          ("ran_at", "2026-12-14T17:29:43"), ("ran_at", "2999-01-01T00:00:00Z")])
def test_invalid_dates(root, field, value):
    e = entry()
    e["last_run"][field] = value
    assert errs(root, e)
    e = entry(provenance={**PROV, "date": "2026-02-30"})
    assert any("date" in x for x in errs(root, e))


def test_bug_excused_as_not_a_bug(root):
    e = entry(reproduction={"script": None, "no_script_reason": "not-a-bug", "explanation": "nothing to assert"},
              last_run=None)
    assert any("not-a-bug" in x for x in errs(root, e, None))


def test_working_diff_consistency(root):
    wd = {"kind": "agent-working-diff", "status": "recorded", "file": "working.diff", "base_commit": SHA,
          "files_changed": ["sympy/core/expr.py"], "lines_added": 1, "lines_removed": 0,
          "replay": [{"issue": 31760, "script": "this-entry", "before": "bug-present", "after": "fixed", "changed": True}],
          "context": {"model": "m", "reasoning_effort": "high", "prompt_version": "review-v2", "hidden": ["cluster:0001"]}}
    diff = f"# {provenance_line(PROV)}\n--- a\n+++ b\n"
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, diff) == []
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, None)  # file missing
    bad = copy.deepcopy(wd)
    bad["replay"][0]["changed"] = False
    assert errs(root, entry(working_diff=bad), GOOD_SCRIPT, diff)


def write_cluster(root, rec, md):
    d = root / "clusters" / f"{rec['id']}-test-cluster"
    d.mkdir(parents=True, exist_ok=True)
    (d / "cluster.json").write_text(json.dumps(rec))
    (d / "README.md").write_text(md)
    return d


MD = """# 0009: test
## Shared root cause
The singularity check misses poles inside function arguments, in Expr._eval_interval.
## Evidence
Both scripts reproduce; tracing shows the same empty singularity set in both runs.
## Differences
One integrand is continuous, the other jumps; the same check is involved in both.
## Not checked
Whether the proposed upstream patch fixes both; the other examples were not run.
"""


def cluster(level_a="code-reading", level_b="reproduced-traced", cluster_level="code-reading", locs=(0,)):
    loc = entry()["locations"][0]
    m = lambda n, lvl: {"issue": n, "part": None, "evidence_level": lvl, "locations": list(locs),  # noqa: E731
                        "evidence": "README.md", "fix_commit": None, "provenance": PROV}
    return {"id": "0009", "title": "Poles inside function arguments are missed", "evidence_level": cluster_level,
            "locations": [loc], "members": [m(31760, level_a), m(30319, level_b)], "provenance": PROV}


def test_cluster_valid(root):
    d = write_cluster(root, cluster(), f"<!-- {provenance_line(PROV)} -->\n" + MD)
    assert Catalogue(root).check_cluster_dir(d) == []


def test_cluster_level_is_derived(root):
    d = write_cluster(root, cluster(cluster_level="reproduced-traced"), f"<!-- {provenance_line(PROV)} -->\n" + MD)
    assert any("derived" in x for x in Catalogue(root).check_cluster_dir(d))


def test_cluster_member_location_and_sections(root):
    d = write_cluster(root, cluster(locs=(3,)), f"<!-- {provenance_line(PROV)} -->\n" + MD)
    assert any("location index 3" in x for x in Catalogue(root).check_cluster_dir(d))
    empty = MD.replace("Whether the proposed upstream patch fixes both; the other examples were not run.", "")
    assert evidence_section_errors(empty) == ["section 'not checked' is empty"]
    d = write_cluster(root, cluster(), f"<!-- {provenance_line(PROV)} -->\n" + empty)
    assert any("empty" in x for x in Catalogue(root).check_cluster_dir(d))


def test_merged_fix_needs_commit(root):
    d = write_cluster(root, cluster(level_a="merged-fix", level_b="merged-fix", cluster_level="merged-fix"),
                      f"<!-- {provenance_line(PROV)} -->\n" + MD)
    assert any("fix_commit" in x for x in Catalogue(root).check_cluster_dir(d))


def test_existing_cluster_0001_valid():
    assert Catalogue(ROOT).check_cluster_dir(next((ROOT / "clusters").glob("0001-*"))) == []


def test_static_check_accepts_common_styles():
    s = "import sys\ndef main():\n    if 1 != 2:\n        print('BUG: x')\n        return 1\n    return 0\nraise SystemExit(main())\n"
    assert static_errors(s) == []


def git(repo, *a):
    subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True)
    return subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def test_location_resolves_to_current_name_and_index_dedupes(tmp_path):
    repo = tmp_path / "sympy"
    (repo / "sympy").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "t")
    f = repo / "sympy" / "mod.py"
    f.write_text("class A:\n    def old(self):\n        x = 1\n        return x + 41\n")
    git(repo, "add", ".")
    c1 = git(repo, "commit", "-q", "-m", "1")
    f.write_text("class A:\n    def new_name(self):\n        x = 1\n        return x + 41\n")
    git(repo, "commit", "-q", "-am", "2")
    loc = {"kind": "root-cause", "source": "llm", "sympy_commit": c1, "path": "sympy/mod.py", "lines": [4, 4],
           "symbol": "sympy.mod.A.old", "snippet": "return x + 41"}
    r = resolve(str(repo), loc, "HEAD")
    assert r["status"] == "snippet-only" and r["symbol"] == "sympy.mod.A.new_name"
    idx = build_index([("issue:1", loc, r), ("issue:1", loc, r)])
    assert len(idx["by_symbol"]["sympy.mod.A.new_name"]) == 1 and len(idx["by_file"]["sympy/mod.py"]) == 1
