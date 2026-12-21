import json
import os
import shutil
import subprocess
import sys

import pytest
from conftest import FIXTURES, TOOLS

from lint import default_format, diff_problems
from lint import lint as lint_entry


def lint(entry_dir, stage="final", sympy=None):
    """Lint in entry format 1, the format of the fixtures other than 130 (and of the entries published so far)."""
    return lint_entry(entry_dir, stage, sympy, entry_format=1)


KEYS_2 = "the keys issue, kind, part, and optionally quote, comment, own_part (entry format 2)"
VERDICT_FIXTURES = {
    "101": "not-a-bug-report", "102": "confirmed", "103": "already-fixed", "104": "cannot-reproduce",
    "105": "user-error", "106": "expected-behaviour", "107": "missing-feature", "108": "unclear",
    "109": "confirmed",
}
GOOD_DIFF = (FIXTURES / "102" / "fixes" / "add.diff").read_text()


def write_json(path, data):
    path.write_text(json.dumps(data))


def one(problems, text):
    """Assert that exactly one problem was found and that it contains `text`."""
    assert len(problems) == 1 and text in problems[0], problems


@pytest.mark.parametrize("name", sorted(VERDICT_FIXTURES))
def test_fixture_entries_are_clean(name):
    assert json.loads((FIXTURES / name / "triage.json").read_text())["verdict"] == VERDICT_FIXTURES[name]
    assert lint(FIXTURES / name) == []


def test_31760_is_clean_at_the_cause_stage_but_needs_fixes_at_the_end():
    assert lint(FIXTURES / "31760", "triage") == [
        "report.md: not allowed for verdict 'confirmed' at stage 'triage'",
        "cause.json: not allowed for verdict 'confirmed' at stage 'triage'",
    ]
    assert lint(FIXTURES / "31760", "cause") == []
    one(lint(FIXTURES / "31760", "fix"), "needs at least one .diff")
    one(lint(FIXTURES / "31760"), "needs at least one .diff")


def test_folder_name(entry):
    one(lint(entry("101", "abc")), "not an issue number")
    one(lint(entry("101", "0101")), "not an issue number")


def test_analyses_folder_named_by_run_id(entry):
    assert lint(entry("102", "102-20261215-120000")) == []
    one(lint(entry("102", "102-2026121-120000")), "not an issue number (or a run id, for an analysis folder)")


@pytest.mark.parametrize("stage", ["triage", "final"])
def test_run_json_is_allowed_at_every_stage(entry, stage):
    e = entry("101")
    write_json(e / "run.json", {"id": "101-20261215-120000", "issue": 101})
    assert lint(e, stage) == []
    h = entry("102", "102-20261215-120000")
    write_json(h / "run.json", {"id": "102-20261215-120000", "issue": 102})
    assert lint(h, stage) == lint(FIXTURES / "102", stage)  # the same problems as without run.json


@pytest.mark.parametrize("content, text", [
    ("[1]", "run.json: must be a JSON object"),
    ("{", "run.json: is not valid JSON"),
    ('{"id": "102-20261215-120000", "issue": 103}', "run.json: its issue must be 102"),
    ('{"id": "102-20261216-120000", "issue": 102}', "run.json: its id must be 102-20261215-120000"),
])
def test_bad_run_json(entry, content, text):
    h = entry("102", "102-20261215-120000")
    (h / "run.json").write_text(content)
    one(lint(h), text)


def test_unexpected_files(entry):
    e = entry("102")
    (e / "notes.txt").write_text("x")
    (e / "fixes" / "README").write_text("x")
    problems = lint(e)
    assert "notes.txt: unexpected file" in problems
    assert any(p.startswith("fixes/README:") for p in problems)
    assert len(problems) == 2


def test_wrong_kind_of_file(entry):
    e = entry("101")
    (e / "fixes").write_text("not a folder")
    assert "fixes: must be a directory" in lint(e)


@pytest.mark.parametrize("content, text", [
    ("{", "not valid JSON"),
    ("[]", "must be a JSON object"),
    ('{"verdict": "unclear"}', "keys must be exactly verdict, reason"),
    ('{"verdict": "unclear", "reason": "r", "extra": 1}', "keys must be exactly"),
    ('{"verdict": "bug", "reason": "r"}', "is not one of"),
    ('{"verdict": "unclear", "reason": " "}', "reason must be a non-empty string"),
    ('{"verdict": "unclear", "reason": 3}', "reason must be a non-empty string"),
])
def test_triage_json(entry, content, text):
    e = entry("108")
    (e / "triage.json").write_text(content)
    assert any(text in p for p in lint(e)), lint(e)


def test_missing_triage_json(entry):
    e = entry("108")
    (e / "triage.json").unlink()
    assert lint(e) == ["triage.json: missing"]


def test_repro_must_compile(entry):
    e = entry("103")
    (e / "repro.py").write_text("def f(:\n")
    one(lint(e), "repro.py: does not compile")


def test_report_must_not_be_empty(entry):
    e = entry("102")
    (e / "report.md").write_text("\n  \n")
    one(lint(e), "report.md: is empty")


@pytest.mark.parametrize("cause, text", [
    ({"cause_in": "sympy"}, "keys must be exactly cause_in, same_cause_as"),
    ({"cause_in": "", "same_cause_as": []}, "cause_in must be a non-empty string"),
    ({"cause_in": "sympy", "same_cause_as": {}}, "same_cause_as must be a list"),
    ({"cause_in": "sympy", "same_cause_as": [30319]}, "exactly the keys issue, part"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": 1}]}, "exactly the keys issue, part"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": "1", "part": "p"}]}, "positive integer"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": 0, "part": "p"}]}, "positive integer"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": True, "part": "p"}]}, "positive integer"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": 102, "part": "p"}]}, "own issue"),
    ({"cause_in": "sympy", "same_cause_as": [{"issue": 5, "part": ""}]}, "part must be a non-empty string"),
])
def test_cause_json(entry, cause, text):
    e = entry("102")
    write_json(e / "cause.json", cause)
    one(lint(e), text)


@pytest.mark.parametrize("name", ["Add.diff", "-add.diff", "add.patch", "add_x.diff", "add.diff.orig"])
def test_fix_names(entry, name):
    e = entry("102")
    (e / "fixes" / "add.diff").rename(e / "fixes" / name)
    assert any("a fix must be named" in p for p in lint(e)), lint(e)


def test_combined_rule(entry):
    e = entry("102")
    (e / "fixes" / "combined.diff").unlink()
    one(lint(e), "one must be combined.diff")
    (e / "fixes" / "mul.diff").unlink()
    assert lint(e) == []  # a single fix may have any name


def test_fixes_per_verdict(entry):
    e = entry("102")
    shutil.rmtree(e / "fixes")
    one(lint(e), "needs at least one .diff")
    (e / "fixes").mkdir()  # an empty folder counts as no fixes
    one(lint(e), "needs at least one .diff")
    e = entry("109")  # cause outside SymPy: fixes optional, but allowed
    assert lint(e) == []
    (e / "fixes").mkdir()
    (e / "fixes" / "workaround.diff").write_text(GOOD_DIFF)
    assert lint(e) == []


@pytest.mark.parametrize("name, verdict", [("101", "not-a-bug-report"), ("103", "already-fixed")])
def test_files_per_verdict(entry, name, verdict):
    e = entry(name)
    shutil.copy(FIXTURES / "102" / "report.md", e / "report.md")
    one(lint(e), f"report.md: not allowed for verdict '{verdict}'")


def test_already_fixed_needs_repro(entry):
    e = entry("103")
    (e / "repro.py").unlink()
    one(lint(e), "repro.py: missing")
    e = entry("101", "201")
    shutil.copy(FIXTURES / "103" / "repro.py", e)
    one(lint(e), "repro.py: not allowed for verdict 'not-a-bug-report'")


def test_stages(entry):
    e = entry("102")
    assert lint(e, "final") == lint(e, "fix") == []
    assert len(lint(e, "cause")) == 1  # fixes/ not yet allowed
    assert len(lint(e, "triage")) == 3  # nor report.md, cause.json
    shutil.rmtree(e / "fixes")
    assert lint(e, "cause") == []
    (e / "report.md").unlink()
    (e / "cause.json").unlink()
    assert lint(e, "triage") == []
    assert sorted(lint(e, "cause")) == [
        "cause.json: missing (required for verdict 'confirmed' at stage 'cause')",
        "report.md: missing (required for verdict 'confirmed' at stage 'cause')",
    ]
    (e / "repro.py").unlink()
    one(lint(e, "triage"), "repro.py: missing")


def test_later_stages_only_for_confirmed(entry):
    e = entry("103")
    assert lint(e, "triage") == lint(e, "final") == []
    one(lint(e, "cause"), "applies only to confirmed entries")


def test_good_diffs():
    for name in ("add", "mul", "combined"):
        assert diff_problems((FIXTURES / "102" / "fixes" / f"{name}.diff").read_bytes()) == []


def test_diff_with_preamble():
    text = "Fix add.\n\nIt subtracted; now it adds.\n---\n sympy/adding.py | 2 +-\n\n" + GOOD_DIFF
    assert diff_problems(text.encode()) == []
    assert (FIXTURES / "102" / "fixes" / "mul.diff").read_text().startswith("Make mul multiply.")


def test_plain_unified_diff_and_new_file():
    plain = GOOD_DIFF.split("\n", 2)[2]  # without the diff --git and index lines
    assert diff_problems(plain.encode()) == []
    new = "--- /dev/null\n+++ b/sympy/new.py\n@@ -0,0 +1,2 @@\n+x = 1\n+y = 2\n"
    assert diff_problems(new.encode()) == []
    no_newline = "--- a/sympy/x.py\n+++ b/sympy/x.py\n@@ -1 +1 @@\n-x = 1\n\\ No newline at end of file\n+x = 2\n"
    assert diff_problems(no_newline.encode()) == []
    assert diff_problems((no_newline + "\\ No newline at end of file\n").encode()) == []


@pytest.mark.parametrize("text, problem", [
    ("", "contains no diff"),
    ("just some words\n", "contains no diff"),
    (GOOD_DIFF.replace("@@ -1,3 +1,3 @@", "@@ -1,4 +1,3 @@"), "ends inside a hunk"),
    (GOOD_DIFF.replace("@@ -1,3 +1,3 @@", "@@ -1,2 +1,3 @@"), "does not fit the hunk"),
    (GOOD_DIFF.replace("@@ -1,3 +1,3 @@", "@@ nonsense @@"), "malformed hunk header"),
    (GOOD_DIFF + "trailing words\n", "not part of a unified diff"),
    (GOOD_DIFF.replace("a/sympy/adding.py", "a/../etc/passwd"), "not a plain relative path"),
    (GOOD_DIFF.replace("b/sympy/adding.py", "b/.git/hooks/pre-commit"), "not a plain relative path"),
    (GOOD_DIFF.replace("--- a/sympy", "--- /tmp/sympy"), "must start with 'a/'"),
    (GOOD_DIFF.replace("+++ b/", "+++ "), "must start with 'b/'"),
    ("diff --git a/x.png b/x.png\nindex 1..2 100644\nBinary files a/x.png and b/x.png differ\n", "binary"),
    ("diff --git a/x.png b/x.png\nindex 1..2 100644\nGIT binary patch\nliteral 1\n", "binary"),
    ("diff --git a/s b/s\nnew file mode 120000\n--- /dev/null\n+++ b/s\n@@ -0,0 +1 @@\n+/etc\n",
     "symbolic links"),
    ("diff --git a/x b/y\nrename from x\nrename to ../y\n", "not a plain relative path"),
])
def test_bad_diffs(text, problem):
    problems = diff_problems(text.encode())
    assert any(problem in p for p in problems), problems


def test_bad_diff_in_entry(entry):
    e = entry("102")
    (e / "fixes" / "add.diff").write_bytes(b"\xff\xfe")
    one(lint(e), "fixes/add.diff: is not UTF-8")


@pytest.mark.parametrize("tree", ["sympy_git", "sympy_tree"])
def test_fixes_apply_to_sympy(entry, request, tree):
    sympy = request.getfixturevalue(tree)
    e = entry("102")
    assert lint(e, sympy=sympy) == []
    (sympy / "sympy" / "adding.py").write_text("def add(a, b):\n    return 0\n")
    problems = lint(e, sympy=sympy)
    assert [p.split(":")[0] for p in problems] == ["fixes/add.diff", "fixes/combined.diff"]
    assert "does not apply" in problems[0]
    if tree == "sympy_git":
        assert subprocess.run(["git", "status", "--short"], cwd=sympy, capture_output=True,
                              text=True).stdout.strip() == "M sympy/adding.py"


def test_command_line(entry, tmp_path):
    e = entry("102")
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e), "--format", "1"], capture_output=True,
                         text=True)
    assert (run.returncode, run.stdout) == (0, "")
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e), "--format", "1", "--stage", "triage"],
                         capture_output=True, text=True)
    assert run.returncode == 1 and len(run.stdout.splitlines()) == 3
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), "--help"], capture_output=True, text=True)
    assert run.returncode == 0 and "--stage" in run.stdout


def test_lint_works_alone(entry, tmp_path):
    """lint.py must work when copied alone into another folder."""
    alone = tmp_path / "alone"
    alone.mkdir()
    shutil.copy(TOOLS / "lint.py", alone)
    run = subprocess.run([sys.executable, "-I", str(alone / "lint.py"), str(entry("130")), "--format", "2"],
                         capture_output=True, text=True, cwd=alone)
    assert (run.returncode, run.stdout, run.stderr) == (0, "", "")


def test_format_2_entry():
    assert lint_entry(FIXTURES / "130") == lint_entry(FIXTURES / "130", entry_format=2) == []
    assert lint_entry(FIXTURES / "130", entry_format=1) == [
        f"cause.json: same_cause_as[{i}]: must be an object with exactly the keys issue, part (entry format 1)"
        for i in (0, 1)]


def test_empty_same_cause_as_is_valid_in_both_formats(entry):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": []})
    assert lint_entry(e, entry_format=1) == lint_entry(e, entry_format=2) == []


def test_format_1_entry_fails_as_format_2():
    assert lint(FIXTURES / "102") == []
    problems = lint_entry(FIXTURES / "102")
    assert problems == [f"cause.json: same_cause_as[{i}]: must be an object with the keys issue, kind, part, "
                        "and optionally quote, comment, own_part (entry format 2)" for i in (0, 1)]


@pytest.mark.parametrize("item, text", [
    ({"issue": 5, "part": "p"}, KEYS_2),
    ({"issue": 5, "kind": "related", "part": "p"}, "kind must be one of duplicate, same-cause"),
    ({"issue": 5, "kind": "", "part": "p"}, "kind must be one of duplicate, same-cause"),
    ({"issue": 5, "kind": None, "part": "p"}, "kind must be one of duplicate, same-cause"),
    ({"issue": 5, "kind": "duplicate", "part": ""}, "part must be a non-empty string"),
    ({"issue": 130, "kind": "duplicate", "part": "p"}, "own issue"),
])
def test_format_2_items(entry, item, text):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [item]})
    one(lint_entry(e), text)


@pytest.mark.parametrize("kind", ["duplicate", "same-cause"])
def test_format_2_kinds(entry, kind):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [{"issue": 5, "kind": kind, "part": "p"}]})
    assert lint_entry(e) == []


def test_format_1_item_with_kind_fails(entry):
    e = entry("102")
    item = {"issue": 5, "kind": "duplicate", "part": "p"}
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [item]})
    one(lint(e), "exactly the keys issue, part (entry format 1)")


def run_lint(*args, entry_format=None):
    """lint.py on the command line, with ENTRY_FORMAT set to entry_format (removed when None)."""
    env = {k: v for k, v in os.environ.items() if k != "ENTRY_FORMAT"}
    if entry_format is not None:
        env["ENTRY_FORMAT"] = entry_format
    return subprocess.run([sys.executable, str(TOOLS / "lint.py"), *map(str, args)], capture_output=True, text=True,
                          env=env)


def test_format_command_line(entry):
    e = entry("102")
    run = run_lint(e, entry_format="2")
    assert run.returncode == 1 and KEYS_2 in run.stdout
    assert run_lint(e, "--format", "4").returncode == 2
    run = run_lint(entry("130"), entry_format="2")
    assert (run.returncode, run.stdout) == (0, "")


def test_default_format():
    assert default_format({}) == 3
    assert [default_format({"ENTRY_FORMAT": v}) for v in ("1", "2", "3")] == [1, 2, 3]
    for bad in ("4", "0", "", "two", "2.0"):
        with pytest.raises(ValueError, match="ENTRY_FORMAT must be one of 1, 2, 3"):
            default_format({"ENTRY_FORMAT": bad})


def test_format_default_from_the_environment():
    """Without --format: ENTRY_FORMAT when set, otherwise the newest format; --format always wins."""
    r = run_lint(FIXTURES / "140")  # format 3 entry, no variable: the newest format
    assert (r.returncode, r.stdout) == (0, "")
    r = run_lint(FIXTURES / "130")  # format 2 entry
    assert r.returncode == 1 and "keys must be exactly candidates, and optionally cause_in" in r.stdout
    assert run_lint(FIXTURES / "130", entry_format="2").returncode == 0
    r = run_lint(FIXTURES / "140", entry_format="2")
    assert r.returncode == 1 and "keys must be exactly cause_in, same_cause_as" in r.stdout
    assert (run_lint(FIXTURES / "140", "--format", "3", entry_format="2").returncode,
            run_lint(FIXTURES / "130", "--format", "2", entry_format="3").returncode) == (0, 0)
    for bad in ("4", "x", ""):
        r = run_lint(FIXTURES / "140", entry_format=bad)
        assert r.returncode == 2 and "ENTRY_FORMAT must be one of 1, 2, 3" in r.stderr
    assert "otherwise 3; now 2" in " ".join(run_lint("--help", entry_format="2").stdout.split())


GOOD_ITEM = {"issue": 5, "kind": "duplicate", "part": "the srepr section's Piecewise example"}


@pytest.mark.parametrize("extra", [
    {},
    {"quote": "srepr(Piecewise((AccumBounds(0, 1), x > 0)))"},
    {"comment": 1234567890},
    {"quote": "q" * 200, "comment": 1},
    {"quote": "  leading spaces and ünïcode, kept as copied"},
])
def test_optional_quote_and_comment(entry, extra):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, **extra)]})
    assert lint_entry(e) == []


@pytest.mark.parametrize("extra, text", [
    ({"quote": ""}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "   "}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "q" * 201}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "first line\nsecond line"}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "ends with a newline\n"}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "a\r\nb"}, "quote must be one line of 1 to 200 characters"),
    ({"quote": "a b"}, "quote must be one line of 1 to 200 characters"),
    ({"quote": 5}, "quote must be one line of 1 to 200 characters"),
    ({"quote": None}, "quote must be one line of 1 to 200 characters"),
    ({"quote": ["a"]}, "quote must be one line of 1 to 200 characters"),
    ({"comment": 0}, "comment must be a positive integer"),
    ({"comment": -3}, "comment must be a positive integer"),
    ({"comment": "123"}, "comment must be a positive integer"),
    ({"comment": 1.0}, "comment must be a positive integer"),
    ({"comment": True}, "comment must be a positive integer"),
    ({"comment": None}, "comment must be a positive integer"),
    ({"url": "https://example.invalid"}, KEYS_2),
    ({"quote": "q", "line": 170}, KEYS_2),
])
def test_bad_quote_and_comment(entry, extra, text):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, **extra)]})
    one(lint_entry(e), text)


def test_optional_keys_need_the_required_ones(entry):
    e = entry("130")
    item = {"issue": 5, "part": "p", "quote": "q", "comment": 1}  # no kind
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [item]})
    one(lint_entry(e), KEYS_2)


@pytest.mark.parametrize("extra", [{"quote": "q"}, {"comment": 1}, {"quote": "q", "comment": 1}])
def test_format_1_with_quote_or_comment_fails(entry, extra):
    e = entry("102")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict({"issue": 5, "part": "p"}, **extra)]})
    one(lint(e), "must be an object with exactly the keys issue, part (entry format 1)")


@pytest.mark.parametrize("own_part", [
    "the whole issue",
    "the second failure, with Rational",
    "not reported in this issue: the direct checksol failure",
    "o" * 200,
])
def test_optional_own_part(entry, own_part):
    e = entry("130")
    for extra in ({"own_part": own_part}, {"own_part": own_part, "quote": "q", "comment": 7}):
        write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, **extra)]})
        assert lint_entry(e) == []


@pytest.mark.parametrize("own_part", ["", "  ", "o" * 201, "two\nlines", "ends with a newline\n", "a\r\nb", "a b",
                                      5, None, True, ["the whole issue"], {"part": "x"}])
def test_bad_own_part(entry, own_part):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, own_part=own_part)]})
    one(lint_entry(e), "own_part must be one line of 1 to 200 characters")


def test_own_part_needs_the_required_keys_and_other_names_fail(entry):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy",
                                  "same_cause_as": [{"issue": 5, "part": "p", "own_part": "the whole issue"}]})
    one(lint_entry(e), KEYS_2)
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, ownpart="the whole issue")]})
    one(lint_entry(e), KEYS_2)


@pytest.mark.parametrize("extra", [{"own_part": "the whole issue"}, {"own_part": "x", "quote": "q", "comment": 1}])
def test_format_1_with_own_part_fails(entry, extra):
    e = entry("102")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict({"issue": 5, "part": "p"}, **extra)]})
    one(lint(e), "must be an object with exactly the keys issue, part (entry format 1)")


# Format 3: cause.json lists candidates, and cause_in is optional.

def lint3(entry_dir, stage="final", sympy=None):
    return lint_entry(entry_dir, stage, sympy, entry_format=3)


GOOD_CANDIDATE = {"issue": 109, "why": "109 reports mul raising for a zero first argument."}


def test_format_3_entry():
    assert lint3(FIXTURES / "140") == lint3(FIXTURES / "140", "fix") == []
    assert lint_entry(FIXTURES / "140", entry_format=2) == [
        "cause.json: keys must be exactly cause_in, same_cause_as; found candidates"]
    assert lint3(FIXTURES / "130") == [
        "cause.json: keys must be exactly candidates, and optionally cause_in; found cause_in, same_cause_as"]


@pytest.mark.parametrize("cause", [
    {"candidates": []},
    {"candidates": [GOOD_CANDIDATE]},
    {"candidates": [GOOD_CANDIDATE, {"issue": 120, "why": "w" * 600}]},
    {"cause_in": "sympy", "candidates": [GOOD_CANDIDATE]},
    {"candidates": [{"issue": 5, "why": "  kept as written, with ünïcode and a #31760 citation"}]},
])
def test_good_candidates(entry, cause):
    e = entry("140")
    write_json(e / "cause.json", cause)
    assert lint3(e) == []


@pytest.mark.parametrize("candidates, text", [
    ({}, "candidates must be a list"),
    (None, "candidates must be a list"),
    ([5], "must be an object with exactly the keys issue, why"),
    ([{"issue": 109}], "must be an object with exactly the keys issue, why"),
    ([dict(GOOD_CANDIDATE, part="p")], "must be an object with exactly the keys issue, why"),
    ([dict(GOOD_CANDIDATE, kind="duplicate")], "must be an object with exactly the keys issue, why"),
    ([dict(GOOD_CANDIDATE, issue=0)], "issue must be a positive integer"),
    ([dict(GOOD_CANDIDATE, issue="109")], "issue must be a positive integer"),
    ([dict(GOOD_CANDIDATE, issue=True)], "issue must be a positive integer"),
    ([dict(GOOD_CANDIDATE, issue=140)], "issue is this entry's own issue"),
    ([GOOD_CANDIDATE, dict(GOOD_CANDIDATE, why="again")], "candidates[1]: issue 109 is already a candidate"),
    ([dict(GOOD_CANDIDATE, why="")], "why must be one line of 1 to 600 characters"),
    ([dict(GOOD_CANDIDATE, why="   ")], "why must be one line of 1 to 600 characters"),
    ([dict(GOOD_CANDIDATE, why="w" * 601)], "why must be one line of 1 to 600 characters"),
    ([dict(GOOD_CANDIDATE, why="two\nlines")], "why must be one line of 1 to 600 characters"),
    ([dict(GOOD_CANDIDATE, why="a b")], "why must be one line of 1 to 600 characters"),
    ([dict(GOOD_CANDIDATE, why=5)], "why must be one line of 1 to 600 characters"),
])
def test_bad_candidates(entry, candidates, text):
    e = entry("140")
    write_json(e / "cause.json", {"candidates": candidates})
    one(lint3(e), text)


def test_format_3_cause_in_is_optional(entry):
    e = entry("140")
    shutil.rmtree(e / "fixes")
    # Absent: the cause is in SymPy, so a confirmed entry needs a fix.
    one(lint3(e), "fixes/: a confirmed entry whose cause_in is 'sympy' needs at least one .diff")
    assert lint3(e, "cause") == []
    write_json(e / "cause.json", {"cause_in": "mpmath", "candidates": []})
    assert lint3(e) == []
    write_json(e / "cause.json", {"cause_in": "", "candidates": []})
    assert "cause.json: cause_in must be a non-empty string" in lint3(e)
    for cause in ({"cause_in": "mpmath"}, {"cause_in": "mpmath", "candidates": [], "same_cause_as": []}, {}):
        write_json(e / "cause.json", cause)
        assert lint3(e)[0].startswith("cause.json: keys must be exactly candidates, and optionally cause_in")


def test_format_3_command_line(entry):
    r = run_lint(FIXTURES / "140", "--format", "3")
    assert (r.returncode, r.stdout) == (0, "")
    r = run_lint(FIXTURES / "140", "--format", "2")
    assert r.returncode == 1 and "keys must be exactly cause_in, same_cause_as" in r.stdout
    assert run_lint(FIXTURES / "140", "--format", "4").returncode == 2
