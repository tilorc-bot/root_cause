import copy
import json
import shutil
import subprocess
import sys

import pytest
from conftest import TOOLS

from tables import (baseline_status, current_runs, lines_to_append, measurement_problems, read_jsonl,
                    run_problems, validate)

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
    assert run_problems(dict(RUN, format=2)) == [] and run_problems(dict(RUN, format=3)) == []
    assert measurement_problems(line()) == []
    assert measurement_problems(ok()) == []
    assert measurement_problems(ok(with_fix="combined.diff")) == []


@pytest.mark.parametrize("change, problem", [
    ({"id": "31760-2026-12-14"}, "id must look like"),
    ({"id": "31761-20261214-172449"}, "id does not start with the issue number"),
    ({"issue": "31760"}, "issue must be a positive integer"),
    ({"format": 4}, "format must be 1, 2 or 3"),
    ({"format": 0}, "format must be 1, 2 or 3"),
    ({"format": "3"}, "format must be 1, 2 or 3"),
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


def test_current_run_is_the_one_the_entry_names(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN, RUN2], [], [31760])
    lines = [line(), ok("left half"), line(run=RUN2["id"])]
    assert baseline_status(lines, [RUN, RUN2], root) == {"31760/Gaussian": line(run=RUN2["id"])}
    (root / "entries" / "31760" / "run.json").write_text(json.dumps(RUN) + "\n")
    assert current_runs([RUN, RUN2], root) == {31760: RUN["id"]}
    assert baseline_status(lines, [RUN, RUN2], root) == {"31760/Gaussian": line(), "31760/left half": ok("left half")}


TRIAGE = json.dumps({"verdict": "user-error", "reason": "r"})


def make_catalogue(root, runs, measurements, folders):
    """A catalogue whose entries/<issue>/ folders are `folders`; an issue with runs gets a one-file entry, written
    as the publisher does by each of its runs (the analysis folder of each, and run.json)."""
    root.mkdir(exist_ok=True)
    (root / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in runs))
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in measurements))
    (root / "entries").mkdir()
    (root / "entries" / ".gitkeep").write_text("")
    for f in folders:
        (root / "entries" / str(f)).mkdir()
    for run in runs:
        if run.get("issue") in folders and not run_problems(run):
            write_entry(root, run)
    return root


def write_entry(root, run):
    """A one-file entry written by `run`, with its run.json and analysis folder, as the publisher writes them."""
    entry = root / "entries" / str(run["issue"])
    entry.mkdir(exist_ok=True)
    (entry / "triage.json").write_text(TRIAGE)
    (entry / "run.json").write_text(json.dumps(run) + "\n")
    folder = root / "analyses" / str(run["issue"]) / run["id"]
    if not folder.exists():
        shutil.copytree(entry, folder)


def test_validate(tmp_path):
    assert validate(make_catalogue(tmp_path / "empty", [], [], [])) == []
    good = make_catalogue(tmp_path / "good", [RUN, RUN2], [line(), ok(with_fix="a.diff")], [31760])
    assert validate(good) == []
    bad = make_catalogue(
        tmp_path / "bad",
        [RUN, RUN, dict(RUN, id="5-20261214-172449", issue=5), dict(RUN, format=4)],
        [line(run="31760-20990101-000000"),
         dict(ok(with_fix="a.diff"), job="cross-check", fix_run="31760-20990101-000000"),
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
        "runs.jsonl: run 5-20261214-172449 has no analyses/5/5-20261214-172449/ folder",
    ]
    (bad / "runs.jsonl").write_text("{\n")
    assert validate(bad)[0] == "runs.jsonl line 1: not valid JSON: " + validate(bad)[0].split(": ", 2)[2]


def test_analyses(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN, RUN2], [], [31760])
    old, new = root / "analyses" / "31760" / RUN["id"], root / "analyses" / "31760" / RUN2["id"]
    entry = root / "entries" / "31760"
    assert validate(root) == [] and (old / "run.json").is_file() and (entry / "run.json").read_text() == \
        (new / "run.json").read_text()
    differs = f"entries/31760/: differs from analyses/31760/{RUN2['id']}/, the analysis its run.json names"
    # The default entry is a copy of the analysis its run.json names, run.json included: any of the issue's runs.
    assert current_runs([RUN, RUN2], root) == {31760: RUN2["id"]}
    shutil.rmtree(entry)
    shutil.copytree(old, entry)  # as tools/set_default.py does
    assert validate(root) == [] and current_runs([RUN, RUN2], root) == {31760: RUN["id"]}
    shutil.rmtree(entry)
    shutil.copytree(new, entry)
    (entry / "run.json").write_text(json.dumps(dict(RUN2, id="31760-20990101-000000")) + "\n")
    assert validate(root) == ["entries/31760/: run.json: does not name a run of issue 31760 in runs.jsonl"]
    assert current_runs([RUN, RUN2], root) == {31760: RUN2["id"]}  # then the last line, as before run.json
    (entry / "run.json").write_text(json.dumps(dict(RUN2, date="2026-12-21")) + "\n")
    assert validate(root) == [f"entries/31760/: run.json: differs from the line of run {RUN2['id']} in runs.jsonl"]
    (entry / "run.json").write_text(json.dumps(RUN2, indent=1) + "\n")  # equal as JSON, but not the same bytes
    assert validate(root) == [differs]
    shutil.copy(new / "run.json", entry / "run.json")
    (entry / "repro.py").write_text("print('OK [x]')\n")
    assert validate(root) == [differs]
    (entry / "repro.py").unlink()
    (entry / "run.json").unlink()
    assert validate(root) == ["entries/31760/: run.json: missing"]
    shutil.copy(new / "run.json", entry / "run.json")
    # Every run has its folder, whose run.json is its line, and every folder has a run.
    (old / "run.json").write_text(json.dumps(RUN2) + "\n")
    assert validate(root) == [f"analyses/31760/{RUN['id']}/: run.json: must be the line of run {RUN['id']}, but "
                              f"its id is '{RUN2['id']}'"]
    shutil.rmtree(old)
    assert validate(root) == [f"runs.jsonl: run {RUN['id']} has no analyses/31760/{RUN['id']}/ folder"]
    shutil.copytree(new, old)
    shutil.copytree(new, root / "analyses" / "31760" / "31760-20990101-000000")
    shutil.copytree(new, root / "analyses" / "5" / RUN2["id"])
    (root / "analyses" / "notes.txt").write_text("x")
    (old / "run.json").write_text(json.dumps(RUN) + "\n")
    assert validate(root) == [
        "analyses/31760/31760-20990101-000000: no run of issue 31760 with this id in runs.jsonl",
        f"analyses/5/{RUN2['id']}: no run of issue 5 with this id in runs.jsonl",
        "analyses/notes.txt: not a folder named by an issue number",
    ]


def test_analyses_folders_are_linted_in_their_run_format(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN, dict(RUN2, format=3)], [], [31760])
    old = root / "analyses" / "31760" / RUN["id"]
    triage = {"verdict": "confirmed", "reason": "r"}
    for folder in (old, root / "entries" / "31760", root / "analyses" / "31760" / RUN2["id"]):
        (folder / "triage.json").write_text(json.dumps(triage))
        (folder / "repro.py").write_text("print('BUG [x] wrong-result: 1')\n")
        (folder / "report.md").write_text("cause\n")
        (folder / "fixes").mkdir()
        (folder / "fixes" / "f.diff").write_text("--- a/sympy/x.py\n+++ b/sympy/x.py\n@@ -1 +1 @@\n-a\n+b\n")
    (old / "cause.json").write_text(json.dumps({"cause_in": "sympy", "same_cause_as": [{"issue": 5, "part": "p"}]}))
    for folder in (root / "entries" / "31760", root / "analyses" / "31760" / RUN2["id"]):
        (folder / "cause.json").write_text(json.dumps({"candidates": [{"issue": 5, "why": "w"}]}))
    assert validate(root) == []
    (old / "notes.txt").write_text("x")
    assert validate(root) == [f"analyses/31760/{RUN['id']}/: notes.txt: unexpected file"]


def test_engine():
    assert run_problems(dict(RUN, engine="claude")) == [] and run_problems(dict(RUN, engine="codex")) == []
    assert run_problems(dict(RUN, engine="gemini")) == ["engine must be one of codex, claude"]
    assert run_problems(dict(RUN, extra=1)) == [
        "keys must be exactly " + ", ".join(RUN) + ", and optionally engine"]


def test_symbolic_links_are_rejected(tmp_path):
    """An entry or analysis folder holds regular files only: a link, to a file or a folder or nowhere, at the folder
    itself or anywhere below it, would let a copy of the analysis read another issue's files."""
    root = make_catalogue(tmp_path / "cat", [RUN, RUN2], [], [31760])
    entry, analysis = root / "entries" / "31760", root / "analyses" / "31760" / RUN2["id"]
    other = tmp_path / "elsewhere" / "fixes"
    other.mkdir(parents=True)
    (other / "f.diff").write_text("x\n")
    assert validate(root) == []
    link = "a symbolic link (an entry holds regular files only)"
    for folder in (entry, analysis):  # the same link in both: the byte comparison alone would pass it
        (folder / "fixes").symlink_to(other)
    assert validate(root) == [f"analyses/31760/{RUN2['id']}/: fixes: {link}", f"entries/31760/: fixes: {link}"]
    for folder in (entry, analysis):
        (folder / "fixes").unlink()
        (folder / "sub").mkdir()
        (folder / "sub" / "gone").symlink_to(tmp_path / "nowhere")  # dangling, below the top
    assert validate(root) == [f"analyses/31760/{RUN2['id']}/: sub/gone: {link}", f"entries/31760/: sub/gone: {link}"]
    for folder in (entry, analysis):
        shutil.rmtree(folder / "sub")
    (entry / "run.json").unlink()
    (entry / "run.json").symlink_to(analysis / "run.json")  # a file link
    assert validate(root) == [f"entries/31760/: run.json: {link}"]
    shutil.rmtree(entry)
    entry.symlink_to(analysis)  # the folders themselves
    assert validate(root) == [f"entries/31760/: the folder itself: {link}"]
    entry.unlink()
    shutil.copytree(analysis, entry)
    moved = analysis.rename(tmp_path / "moved")
    analysis.symlink_to(moved)
    assert validate(root) == [f"analyses/31760/{RUN2['id']}/: the folder itself: {link}"]


def test_run_json_must_be_a_valid_run_line(tmp_path):
    """true equals 1 in Python, but a run line's format, issue and token counts are integers."""
    root = make_catalogue(tmp_path / "cat", [RUN, RUN2], [], [31760])
    for name, bad in (("format", dict(RUN2, format=True)), ("tokens", copy.deepcopy(RUN2))):
        if name == "tokens":
            bad["steps"]["triage"]["tokens"]["output"] = 2.0
        assert bad == RUN2
        for folder in (root / "entries" / "31760", root / "analyses" / "31760" / RUN2["id"]):
            (folder / "run.json").write_text(json.dumps(bad) + "\n")
        problem = run_problems(bad)[0]
        assert validate(root) == [f"analyses/31760/{RUN2['id']}/: run.json: {problem}",
                                  f"entries/31760/: run.json: {problem}"]


def test_fix_run_of_check_and_cross_check_lines():
    """A check line measures an entry with its own fixes, a cross-check line with another run's."""
    own = line(with_fix="a.diff")
    assert measurement_problems(own) == []
    assert measurement_problems(dict(own, fix_run=RUN2["id"])) == ["a check line with a fix must have fix_run equal "
                                                                    "to run"]
    across = dict(own, job="cross-check", fix_run=RUN2["id"])
    assert measurement_problems(across) == []
    assert measurement_problems(dict(across, fix_run=RUN["id"])) == ["a cross-check line must have a fix_run other "
                                                                     "than run"]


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
    r = tables_tool(root, "validate")
    assert r.returncode == 1 and r.stdout == (f"runs.jsonl: run {RUN['id']} has no analyses/31760/{RUN['id']}/ "
                                              "folder\nentries/31760/: run.json: missing\n")
    write_entry(root, RUN)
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
