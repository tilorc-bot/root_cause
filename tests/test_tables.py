import copy
import json
import subprocess
import sys

import pytest
from conftest import TOOLS

from tables import (baseline_status, current_links_runs, current_runs, lines_to_append, measurement_problems,
                    parse_check, read_jsonl, run_problems, validate)

C1, C2 = "1" * 40, "2" * 40
RUN = {
    "id": "31760-20261214-172449", "issue": 31760, "format": 1,
    "steps": {
        "triage": {"model": "m", "effort": "high", "prompt": "triage-v1", "seconds": 279.1,
                   "tokens": {"input": 10, "output": 2}},
        "cause": {"model": "m", "effort": "high", "prompt": "cause-v1", "seconds": None, "tokens": None},
    },
    "codex": "codex-cli 0.177.4", "image": None, "python": None, "pipeline_commit": None,
    "sympy_commit": C1, "cache_commit": None, "date": "2026-12-14",
}
RUN2 = dict(RUN, id="31760-20261220-080000", date="2026-12-20")


def line(check="Gaussian", result="bug", kind="wrong-result", commit=C1, run=RUN["id"], with_fix=None, job="check"):
    out = {"commit": commit, "date": "2026-12-15", "job": job, "check": f"31760/{check}", "run": run}
    if with_fix:
        out.update(with_fix=f"31760/{with_fix}", fix_run=run)
    out["result"] = result
    if result == "bug":
        out.update(kind=kind, detail="gave 1, expected 2")
    return out


def ok(check="Gaussian", **kw):
    return line(check, "ok", **kw)


def test_good_lines():
    assert run_problems(RUN) == []
    assert run_problems(dict(RUN, format=2)) == []
    assert measurement_problems(line()) == []
    assert measurement_problems(ok()) == []
    assert measurement_problems(ok(with_fix="combined.diff")) == []


@pytest.mark.parametrize("change, problem", [
    ({"id": "31760-2026-12-14"}, "id must look like"),
    ({"id": "31761-20261214-172449"}, "id does not start with the issue number"),
    ({"issue": "31760"}, "issue must be a positive integer"),
    ({"format": 4}, "format must be 1, 2 or 3"),
    ({"format": 0}, "format must be 1, 2 or 3"),
    ({"format": "2"}, "format must be 1, 2 or 3"),
    ({"format": True}, "format must be 1, 2 or 3"),
    ({"steps": {}}, "steps must be a non-empty object"),
    ({"steps": {"review": RUN["steps"]["triage"]}}, "steps must be a non-empty object"),
    ({"steps": {"triage": {"model": "m"}}}, "steps.triage must have exactly the keys"),
    ({"steps": {"triage": dict(RUN["steps"]["triage"], model="")}}, "steps.triage.model"),
    ({"steps": {"triage": dict(RUN["steps"]["triage"], seconds="5")}}, "steps.triage.seconds"),
    ({"steps": {"triage": dict(RUN["steps"]["triage"], tokens={"input": -1})}}, "steps.triage.tokens"),
    ({"steps": {"triage": dict(RUN["steps"]["triage"], tokens=[1])}}, "steps.triage.tokens"),
    ({"codex": None}, "codex must be a non-empty string"),
    ({"image": ""}, "image must be a non-empty string or null"),
    ({"sympy_commit": None}, "sympy_commit must be a 40-character commit id"),
    ({"sympy_commit": "2ab88a2"}, "sympy_commit must be a 40-character commit id"),
    ({"pipeline_commit": "x"}, "pipeline_commit must be a 40-character commit id or null"),
    ({"date": "2026-13-01"}, "date must be YYYY-MM-DD"),
    ({"extra": 1}, "keys must be exactly"),
])
def test_bad_run_lines(change, problem):
    problems = run_problems(dict(copy.deepcopy(RUN), **change))
    assert any(problem in p for p in problems), problems


@pytest.mark.parametrize("bad, problem", [
    (dict(ok(), kind="exception"), "keys must be exactly"),
    ({k: v for k, v in line().items() if k != "detail"}, "keys must be exactly"),
    ({k: v for k, v in ok(with_fix="a.diff").items() if k != "fix_run"}, "keys must be exactly"),
    (dict(ok(), commit="abc"), "commit must be"),
    (dict(ok(), date="15 Dec"), "date must be"),
    (dict(ok(), job="publish"), "job must be one of"),
    (dict(ok(), check="Gaussian"), "check must look like"),
    (dict(ok(), check="31760/a/b"), "check must look like"),
    (dict(ok(), run="r1"), "run must be a run id"),
    (dict(ok(with_fix="a.diff"), with_fix="31760/a.patch"), "with_fix must look like"),
    (dict(ok(), result="pass"), "result must be ok or bug"),
    (dict(line(), kind="crash"), "kind must be one of"),
    (dict(line(), detail=""), "detail must be a non-empty string"),
    (dict(ok(), run="31761-20261214-172449"), "check and run are for different issues"),
    (dict(ok(with_fix="a.diff"), fix_run="31761-20261214-172449"), "with_fix and fix_run are for different"),
])
def test_bad_measurement_lines(bad, problem):
    problems = measurement_problems(bad)
    assert any(problem in p for p in problems), problems


def test_append_baseline_only_when_changed():
    existing = [line(), ok("left half")]
    same = [line(commit=C2), ok("left half", commit=C2)]
    assert lines_to_append(existing, same) == []
    assert lines_to_append([], same) == same  # nothing recorded yet
    changed = [ok(commit=C2), line("left half", commit=C2)]
    assert lines_to_append(existing, changed) == changed
    kind = [line(kind="exception", commit=C2)]
    assert lines_to_append(existing, kind) == kind  # (result, kind) is compared
    # The comparison is with the last line for the same (check, run).
    assert lines_to_append(existing + [ok(commit=C2)], [line(commit=C2)]) == [line(commit=C2)]
    other_run = [line(run=RUN2["id"])]
    assert lines_to_append(existing, other_run) == other_run
    # Within one batch, a repeated outcome is added once.
    assert lines_to_append([], [line(), line(commit=C2)]) == [line()]


def test_append_with_fix_only_when_it_changes_something():
    baseline = [line(commit=C2), ok("left half", commit=C2)]
    fixed = ok(commit=C2, with_fix="combined.diff")
    no_change = line(commit=C2, with_fix="combined.diff")
    broken = line("left half", kind="exception", commit=C2, with_fix="combined.diff")
    assert lines_to_append([], baseline + [fixed, no_change, broken]) == baseline + [fixed, broken]
    # The baseline on the same commit comes from the batch (even when not itself added) ...
    assert lines_to_append([line(commit=C1)], [line(commit=C2), fixed]) == [fixed]
    assert lines_to_append([line(commit=C1)], [ok(commit=C2), fixed]) == [ok(commit=C2)]
    # ... or else from a baseline recorded on that same commit ...
    assert lines_to_append([line(commit=C2)], [fixed]) == [fixed]
    assert lines_to_append([line(commit=C2), ok(commit=C1)], [fixed]) == [fixed]
    assert lines_to_append([ok(commit=C2)], [fixed]) == []
    # ... and never from another commit: that is an error.
    with pytest.raises(ValueError, match=f"no baseline for 31760/Gaussian .* on commit {C2}"):
        lines_to_append([line(commit=C1)], [fixed])
    with pytest.raises(ValueError):
        lines_to_append([], [fixed])
    # The same with-fix line is not repeated ...
    assert lines_to_append([line(commit=C1), fixed], [line(commit=C2), fixed]) == []
    # ... unless something else was recorded for the key since.
    other = line(kind="timeout", commit=C2, with_fix="combined.diff")
    assert lines_to_append([line(commit=C1), fixed, other], [line(commit=C2), fixed]) == [fixed]
    # A different fix is a different key.
    single = ok(commit=C2, with_fix="erf.diff")
    assert lines_to_append([line(commit=C1), fixed], [line(commit=C2), single]) == [single]


def test_baseline_status_and_current_runs():
    runs = [RUN, RUN2]
    assert current_runs(runs) == {31760: RUN2["id"]}
    lines = [line(), ok("left half"), ok(commit=C2), ok(with_fix="a.diff"), line(run=RUN2["id"])]
    status = baseline_status(lines)
    assert status["31760/Gaussian"] == line(run=RUN2["id"]) and status["31760/left half"] == ok("left half")
    assert baseline_status(lines[:3]) == {"31760/Gaussian": ok(commit=C2), "31760/left half": ok("left half")}
    assert baseline_status(lines, runs) == {"31760/Gaussian": line(run=RUN2["id"])}


def make_catalogue(root, runs, measurements, folders):
    root.mkdir(exist_ok=True)
    (root / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in runs))
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in measurements))
    (root / "entries").mkdir()
    (root / "entries" / ".gitkeep").write_text("")
    for f in folders:
        (root / "entries" / str(f)).mkdir()
    return root


def test_validate(tmp_path):
    assert validate(make_catalogue(tmp_path / "empty", [], [], [])) == []
    good = make_catalogue(tmp_path / "good", [RUN, RUN2], [line(), ok(with_fix="a.diff")], [31760])
    assert validate(good) == []
    bad = make_catalogue(
        tmp_path / "bad",
        [RUN, RUN, dict(RUN, id="5-20261214-172449", issue=5), dict(RUN, format=4)],
        [line(run="31760-20990101-000000"), dict(ok(with_fix="a.diff"), fix_run="31760-20990101-000000"),
         dict(ok(), result="pass")],
        [31760, 7, "notes"])
    assert validate(bad) == [
        "runs.jsonl line 2: duplicate id 31760-20261214-172449",
        "runs.jsonl line 4: format must be 1, 2 or 3",
        "runs.jsonl line 4: duplicate id 31760-20261214-172449",
        "measurements.jsonl line 1: run 31760-20990101-000000 is not in runs.jsonl",
        "measurements.jsonl line 2: fix_run 31760-20990101-000000 is not in runs.jsonl",
        "measurements.jsonl line 3: result must be ok or bug",
        "runs.jsonl: issue 5 has a run but no entries/5/ folder",
        "entries/7/: no run for this folder in runs.jsonl",
        "entries/notes/: no run for this folder in runs.jsonl",
    ]
    (bad / "runs.jsonl").write_text("{\n")
    assert validate(bad)[0] == "runs.jsonl line 1: not valid JSON: " + validate(bad)[0].split(": ", 2)[2]


def test_repository_tables_are_valid():
    assert validate() == []


def tables_tool(root, *args):
    return subprocess.run([sys.executable, str(TOOLS / "tables.py"), "--root", str(root), *map(str, args)],
                          capture_output=True, text=True)


def test_command_line(tmp_path):
    root = make_catalogue(tmp_path / "cat", [], [], [31760])
    assert tables_tool(root, "validate").returncode == 1
    (tmp_path / "run.jsonl").write_text(json.dumps(RUN) + "\n")
    r = tables_tool(root, "append", "runs", tmp_path / "run.jsonl")
    assert r.returncode == 0 and r.stdout == "appended 1 line(s) to runs.jsonl\n"
    r = tables_tool(root, "append", "runs", tmp_path / "run.jsonl")
    assert r.returncode == 1 and "already in runs.jsonl" in r.stdout
    assert tables_tool(root, "validate").returncode == 0
    (tmp_path / "m.jsonl").write_text("".join(json.dumps(m) + "\n" for m in [line(), ok("left half")]))
    assert tables_tool(root, "append", "measurements", tmp_path / "m.jsonl").stdout == \
        "appended 2 line(s) to measurements.jsonl\n"
    assert tables_tool(root, "append", "measurements", tmp_path / "m.jsonl").stdout == \
        "appended 0 line(s) to measurements.jsonl\n"
    assert read_jsonl(root / "measurements.jsonl") == [line(), ok("left half")]
    (tmp_path / "bad.jsonl").write_text(json.dumps(line(run=RUN2["id"])) + "\n")
    r = tables_tool(root, "append", "measurements", tmp_path / "bad.jsonl")
    assert r.returncode == 1 and "is not in runs.jsonl" in r.stdout
    assert tables_tool(root, "validate").returncode == 0
    assert tables_tool(root, "--help").returncode == 0


def test_command_line_errors(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN], [], [31760])
    r = tables_tool(root, "append", "measurements", tmp_path / "missing.jsonl")
    assert r.returncode == 1 and "no such file" in r.stdout
    (tmp_path / "fix-only.jsonl").write_text(json.dumps(ok(with_fix="a.diff")) + "\n")
    r = tables_tool(root, "append", "measurements", tmp_path / "fix-only.jsonl")
    assert r.returncode == 1 and "no baseline for 31760/Gaussian" in r.stdout
    assert read_jsonl(root / "measurements.jsonl") == []


def test_lines_are_split_on_newline_only(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN], [], [31760])
    # U+2028, U+2029, U+0085 and the like are line breaks for str.splitlines(), not for JSON lines.
    odd = dict(line(), detail="gave a\u2028b\u2029c\x85d\x1ce, expected f")
    (tmp_path / "m.jsonl").write_text(json.dumps(odd, ensure_ascii=False) + "\n", encoding="utf-8")
    assert tables_tool(root, "append", "measurements", tmp_path / "m.jsonl").returncode == 0
    assert "\u2028" in (root / "measurements.jsonl").read_text(encoding="utf-8")
    assert read_jsonl(root / "measurements.jsonl") == [odd]
    assert validate(root) == []
    # Appending to a file whose last line has no newline starts a new line.
    (root / "measurements.jsonl").write_text(json.dumps(odd, ensure_ascii=False), encoding="utf-8")
    (tmp_path / "m2.jsonl").write_text(json.dumps(ok()) + "\n")
    assert tables_tool(root, "append", "measurements", tmp_path / "m2.jsonl").returncode == 0
    assert read_jsonl(root / "measurements.jsonl") == [odd, ok()]


# Format 3: the links step, runs with base_run, and the names of link checks.

STEP = RUN["steps"]["triage"]
RUN3 = dict(RUN, id="31760-20261221-080000", format=3, steps={"triage": STEP, "cause": STEP, "fix": STEP,
                                                                "links": STEP}, date="2026-12-21")


def links_run(base, n=0, date="2026-12-22"):
    """A run that only adds links to the run `base`."""
    return dict(RUN, id=f"31760-20261222-08000{n}", format=3, base_run=base["id"], steps={"links": STEP}, date=date)


def test_format_3_run_lines():
    assert run_problems(RUN3) == [] and run_problems(links_run(RUN)) == [] and run_problems(links_run(RUN3)) == []
    assert run_problems(dict(RUN, steps={"links": STEP})) == [
        "steps must be a non-empty object with keys among triage, cause, fix"]
    assert run_problems(dict(links_run(RUN), steps={"triage": STEP, "links": STEP})) == [
        "steps must be a non-empty object with keys among links (a run with base_run has only the links step)"]
    assert run_problems(dict(links_run(RUN), format=2)) == ["a run with base_run must have format 3"]
    assert run_problems(dict(links_run(RUN), base_run="x")) == ["base_run must be a run id"]
    assert run_problems(dict(links_run(RUN), base_run="5-20261214-172449")) == ["base_run is a run of another issue"]
    run = links_run(RUN)
    assert run_problems(dict(run, base_run=run["id"])) == ["base_run is the run itself"]
    assert "keys must be exactly" in run_problems(dict(RUN, base=RUN["id"]))[0]


def test_link_check_names():
    assert parse_check("31760/Gaussian") == (31760, None, "Gaussian")
    assert parse_check("31760/links/30319/example 4: pole") == (31760, 30319, "example 4: pole")
    link = ok("links/30319/example 4: pole")
    assert measurement_problems(link) == [] and measurement_problems(dict(link, with_fix="31760/a.diff",
                                                                          fix_run=RUN["id"])) == []
    for bad, problem in [
        (ok("links/30319/a/b"), "check must look like"),
        (ok("links/x/a"), "check must look like"),
        (ok("links/31760/a"), "a check of links/<N>.py must name another issue than its own"),
        (dict(link, with_fix="5/a.diff", fix_run="5-20261214-172449"),
         "a check of links/<N>.py is measured only with its own entry's fixes"),
    ]:
        assert any(problem in p for p in measurement_problems(bad)), (bad, measurement_problems(bad))


def test_current_run_and_current_links_run():
    """A full format 3 run, then a run that adds links to it, then a re-analysis: the links run becomes stale."""
    runs = [RUN3]
    assert current_runs(runs) == current_links_runs(runs) == {31760: RUN3["id"]}
    later = links_run(RUN3)
    runs.append(later)
    assert current_runs(runs) == {31760: RUN3["id"]} and current_links_runs(runs) == {31760: later["id"]}
    runs.append(RUN2)  # re-analysed in format 1: no links any more
    assert current_runs(runs) == {31760: RUN2["id"]} and current_links_runs(runs) == {}
    runs.append(links_run(RUN3, 1))  # a stale links run (its base is no longer current) is ignored
    assert current_runs(runs) == {31760: RUN2["id"]} and current_links_runs(runs) == {}
    runs.append(links_run(RUN2, 2))  # links added to the format 1 entry
    assert current_runs(runs) == {31760: RUN2["id"]} and current_links_runs(runs) == {31760: links_run(RUN2, 2)["id"]}
    # Own checks are current for the current run, link checks for the current links run.
    links_id = links_run(RUN2, 2)["id"]
    lines = [line(run=RUN2["id"]), ok("links/30319/a", run=RUN3["id"]), line("links/30319/a", run=links_id),
             ok("links/30319/b", run=later["id"]), ok(run=links_id)]
    assert baseline_status(lines, runs) == {"31760/Gaussian": line(run=RUN2["id"]),
                                            "31760/links/30319/a": line("links/30319/a", run=links_id)}


def test_validate_base_run(tmp_path):
    later, stale = links_run(RUN), links_run(RUN, 1)
    good = make_catalogue(tmp_path / "good", [RUN, later, RUN2, stale], [ok("links/5/a", run=later["id"])], [31760])
    assert validate(good) == []
    bad = make_catalogue(tmp_path / "bad", [later, RUN, links_run(later, 1)], [], [31760])
    assert validate(bad) == [
        f"runs.jsonl line 1: base_run {RUN['id']} is not an earlier run without base_run",
        f"runs.jsonl line 3: base_run {later['id']} is not an earlier run without base_run"]
