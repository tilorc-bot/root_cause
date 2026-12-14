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
    assert any("BUG:" in x for x in out) and any("no check" in x for x in out)
    s2 = f"# {provenance_line(PROV)}\nimport sys\nprint('BUG: always')\nsys.exit(1)\n"
    assert any("no check" in x for x in errs(root, entry(), s2))


def test_constant_only_check_fails():
    # review 2, finding 3: an unreachable check on literals is not a check
    s = "import sys\nprint(42)\nif 1 == 2:\n    print('BUG: x')\n    sys.exit(1)\n"
    assert any("no check" in x for x in static_errors(s))


def test_no_exception_check_is_accepted():
    # review 2, finding 3: "no exception is raised" is a legitimate check
    s = ("import sys\nfrom sympy import integrate, symbols\nx = symbols('x')\ntry:\n    integrate(x, x)\n"
         "except Exception as e:\n    print(f'BUG: exception {type(e).__name__}: {e}')\n    sys.exit(1)\n")
    assert static_errors(s) == []


def test_truncated_output_is_never_a_pass():
    # review 2, findings 1 and 3: the cut part could hold the BUG line
    assert classify(0, "x" * 100, truncated=True)["outcome"] == "script-error"
    assert classify(1, "BUG: x\n" + "y" * 100, truncated=True)["outcome"] == "script-error"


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


def _soon(hours):
    import datetime as dt
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")


@pytest.mark.parametrize("field,value", [("ran_at", "2026-13-40T00:00:00Z"), ("ran_at", "yesterday"),
                                          ("ran_at", "2026-12-14T17:29:43"), ("ran_at", "2999-01-01T00:00:00Z"),
                                          ("ran_at", "2026-12-14T10:00:00+00:90"),  # review 2, finding 11
                                          ("ran_at", _soon(2))])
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


WD = {"kind": "agent-working-diff", "status": "recorded", "file": "working.diff", "base_commit": SHA,
      "files_changed": ["sympy/core/expr.py"], "lines_added": 1, "lines_removed": 0, "problems": [],
      "replay_status": "complete",
      "replay": [{"issue": 31760, "script": "this-entry", "before": "bug-present", "before_line": "BUG: got 3",
                  "after": "fixed", "after_line": None, "changed": True}],
      "context": {"model": "m", "reasoning_effort": "high", "prompt_version": "review-v3", "hidden": ["cluster:0001"]}}
DIFF = f"# {provenance_line(PROV)}\n--- a\n+++ b\n"


def test_working_diff_consistency(root):
    assert errs(root, entry(working_diff=WD), GOOD_SCRIPT, DIFF) == []
    assert errs(root, entry(working_diff=WD), GOOD_SCRIPT, None)  # file missing
    bad = copy.deepcopy(WD)
    bad["replay"][0]["changed"] = False
    assert errs(root, entry(working_diff=bad), GOOD_SCRIPT, DIFF)


def test_replay_records(root):
    # review 2, finding 1: a changed BUG line with the same outcome is a change
    wd = copy.deepcopy(WD)
    wd["replay"].append({"issue": 30319, "script": "pending", "before": "bug-present", "before_line": "BUG: 1 | 2",
                         "after": "bug-present", "after_line": "BUG: 2", "changed": True})
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, DIFF) == []
    wd["replay"][1]["changed"] = False
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, DIFF)
    # review 2, finding 4: the baseline of this entry's script is its last_run
    wd = copy.deepcopy(WD)
    wd["replay"][0]["before"] = "fixed"
    wd["replay"][0]["before_line"] = None
    assert any("baseline" in x for x in errs(root, entry(working_diff=wd), GOOD_SCRIPT, DIFF))
    # review 2, finding 2: incomplete is never complete, and must say why
    wd = copy.deepcopy(WD)
    wd["status"] = "incomplete"
    wd["file"] = None
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, None)
    wd["problems"] = ["binary file sympy/x.png cannot be represented"]
    wd["replay_status"] = "incomplete"
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, None) == []
    wd["replay_status"] = "complete"
    assert errs(root, entry(working_diff=wd), GOOD_SCRIPT, None)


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


HDR = f"<!-- {provenance_line(PROV)} -->\n"


def test_merged_fix_needs_one_common_commit(root):
    # review 2, finding 4: two different fixes do not show one fix changes both
    c = cluster(level_a="merged-fix", level_b="merged-fix", cluster_level="merged-fix")
    c["members"][0]["fix_commit"] = SHA
    c["members"][1]["fix_commit"] = "6e0fbf835526ba851c5c2fdcf2822dcf98c1562f"
    d = write_cluster(root, c, HDR + MD)
    assert any("same fix_commit" in x for x in Catalogue(root).check_cluster_dir(d))
    c["members"][1]["fix_commit"] = SHA
    d = write_cluster(root, c, HDR + MD)
    assert Catalogue(root).check_cluster_dir(d) == []


def test_working_diff_replay_needs_backing(root):
    # review 2, finding 4: the level needs a complete replay that changed both scripts
    c = cluster(level_a="working-diff-replay", level_b="working-diff-replay", cluster_level="working-diff-replay")
    d = write_cluster(root, c, HDR + MD)
    assert any("working-diff-replay needs" in x for x in Catalogue(root).check_cluster_dir(d))
    wd = copy.deepcopy(WD)
    wd["replay"].append({"issue": 30319, "script": "pending", "before": "bug-present", "before_line": "BUG: 4",
                         "after": "fixed", "after_line": None, "changed": True})
    ed = root / "catalogue" / "317xx" / "31760"
    ed.mkdir(parents=True)
    (ed / "entry.json").write_text(json.dumps(entry(working_diff=wd)))
    assert Catalogue(root).check_cluster_dir(d) == []
    wd["replay_status"] = "incomplete"
    wd["problems"] = ["scripts skipped"]
    (ed / "entry.json").write_text(json.dumps(entry(working_diff=wd)))
    assert any("working-diff-replay needs" in x for x in Catalogue(root).check_cluster_dir(d))


def test_rejected_pair_cannot_form_a_cluster(root):
    # review 2, finding 4
    (root / "clusters" / "rejected.json").write_text(json.dumps({"pairs": [
        {"a": "issue:31760", "b": "issue:30319", "reason": "different code", "rejected_by": "t", "date": "2026-12-14"}]}))
    d = write_cluster(root, cluster(), HDR + MD)
    assert any("rejected pair" in x for x in Catalogue(root).check_cluster_dir(d))


def test_template_and_subheading_only_sections_fail():
    # review 2, finding 10
    tpl = (ROOT / "clusters" / "TEMPLATE.md").read_text()
    assert any("template" in x for x in evidence_section_errors(tpl, tpl))
    md = MD.replace("Both scripts reproduce; tracing shows the same empty singularity set in both runs.",
                    "### A very long subheading that says nothing at all really")
    assert evidence_section_errors(md) == ["section 'evidence' is empty"]


def test_existing_cluster_0001_valid():
    assert Catalogue(ROOT).check_cluster_dir(next((ROOT / "clusters").glob("0001-*"))) == []


def test_run_repros_kills_children_and_compares_bug_line(tmp_path):
    # review 2, findings 9 and 3
    import time

    import run_repros
    s = tmp_path / "child.py"
    s.write_text("import subprocess, sys\nsubprocess.Popen([sys.executable, '-c', 'import time; time.sleep(5)'])\n")
    t = time.monotonic()
    run_repros.run_one(s, 1)
    assert time.monotonic() - t < 3
    big = tmp_path / "big.py"
    big.write_text("import sys\nsys.stdout.write('x' * 1_000_001)\nprint('BUG: late')\n")
    assert run_repros.run_one(big, 30)["outcome"] == "script-error"


def test_run_repros_fails_on_different_bug_line(tmp_path, monkeypatch):
    import run_repros
    root = tmp_path / "cat"
    d = root / "catalogue" / "317xx" / "31760"
    d.mkdir(parents=True)
    (d / "repro.py").write_text("import sys\nprint('BUG: got 100')\nsys.exit(1)\n")
    e = entry()
    (d / "entry.json").write_text(json.dumps(e))
    monkeypatch.setattr(run_repros, "ROOT", root)
    with pytest.raises(SystemExit) as ex:
        run_repros.main(["--issue", "31760", "--json-out", str(tmp_path / "o.json")])
    assert ex.value.code == 1
    res = json.loads((tmp_path / "o.json").read_text())["results"][0]
    assert any("BUG line" in m for m in res["mismatch"])


def test_open_missing_prs_counts_only_opened(tmp_path):
    # review 2, finding 8: issues with existing branches must not use up the slots
    fake = tmp_path / "fake_open.sh"
    fake.write_text("#!/bin/sh\necho $1 >> \"$LOG\"\ncase $1 in 1|2|3|4|5) exit 3;; esac\nexit 0\n")
    fake.chmod(0o755)
    log = tmp_path / "log"
    p = subprocess.run([str(TOOLS / "open_missing_prs.sh"), "2"], input="1\n2\n3\n4\n5\n6\n7\n8\n", text=True,
                       capture_output=True, env={"PATH": "/usr/bin:/bin", "OPEN_ISSUE_PR": str(fake), "LOG": str(log)})
    assert p.returncode == 0, p.stderr
    assert log.read_text().split() == ["1", "2", "3", "4", "5", "6", "7"] and "opened 2" in p.stdout


def test_static_check_accepts_common_styles():
    s = "import sys\nfrom sympy import S\ndef main():\n    if S(1) + 1 != 2:\n        print('BUG: x')\n        return 1\n    return 0\nraise SystemExit(main())\n"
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


def test_open_issue_pr_refreshes_index_for_catalogued_issue(tmp_path):
    # review 2, finding 8: a reopened issue with an entry gets its index record refreshed
    origin, work, bin_ = tmp_path / "origin.git", tmp_path / "work", tmp_path / "bin"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    (work / "tools").mkdir(parents=True)
    shutil.copy(TOOLS / "open_issue_pr.sh", work / "tools" / "open_issue_pr.sh")
    (work / "tools" / "sync_index.py").write_text(
        "import sys, pathlib\nn = sys.argv[-1]\nd = pathlib.Path('index/317xx') / n\nd.mkdir(parents=True, exist_ok=True)\n"
        "(d / 'issue.json').write_text('{\"state\": \"open\"}')\n")
    (work / "tools" / "validate.py").write_text("print('ok')\n")
    d = work / "index" / "317xx" / "31760"
    d.mkdir(parents=True)
    (d / "issue.json").write_text('{"state": "closed"}')
    e = work / "catalogue" / "317xx" / "31760"
    e.mkdir(parents=True)
    (e / "entry.json").write_text('{"schema_version": 2, "issue": 31760}')
    env = {"PATH": f"{bin_}:/usr/bin:/bin", "HOME": str(tmp_path), "GITHUB_REPOSITORY": "o/r",
           "GIT_CONFIG_GLOBAL": "/dev/null"}
    for cmd in (["init", "-q", "-b", "main"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.com",
                                                        "commit", "-q", "-m", "init"],
                ["remote", "add", "origin", str(origin)], ["push", "-q", "origin", "main"]):
        subprocess.run(["git", *cmd], cwd=work, check=True, env=env)
    bin_.mkdir()
    (bin_ / "gh").write_text("#!/bin/sh\necho \"$@\" >> \"$HOME/gh.log\"\n[ \"$1\" = api ] && cat > /dev/null\n"
                             "echo https://example.invalid/pr/1\n")
    (bin_ / "gh").chmod(0o755)
    (bin_ / "python").symlink_to(sys.executable)
    p = subprocess.run(["bash", "tools/open_issue_pr.sh", "31760"], cwd=work, env=env, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "refresh-index/31760" in subprocess.run(["git", "branch", "-a"], cwd=work, capture_output=True,
                                                   text=True).stdout
    assert "Refresh index record of issue 31760" in (tmp_path / "gh.log").read_text()
    p = subprocess.run(["bash", "tools/open_issue_pr.sh", "31760"], cwd=work, env=env, capture_output=True, text=True)
    assert p.returncode == 3  # the branch exists now: nothing to do, not an error
