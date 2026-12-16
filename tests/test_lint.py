import json
import shutil
import subprocess
import sys

import pytest
from conftest import FIXTURES, TOOLS

from lint import diff_problems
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
    run = subprocess.run([sys.executable, "-I", str(alone / "lint.py"), str(entry("140"))],
                         capture_output=True, text=True, cwd=alone)
    assert (run.returncode, run.stdout, run.stderr) == (0, "", "")


def test_format_2_entry():
    assert lint_entry(FIXTURES / "130", entry_format=2) == []
    assert lint_entry(FIXTURES / "130", entry_format=1) == [
        f"cause.json: same_cause_as[{i}]: must be an object with exactly the keys issue, part (entry format 1)"
        for i in (0, 1)]


def test_empty_same_cause_as_is_valid_in_both_formats(entry):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": []})
    assert lint_entry(e, entry_format=1) == lint_entry(e, entry_format=2) == []


def test_format_1_entry_fails_as_format_2():
    assert lint(FIXTURES / "102") == []
    problems = lint_entry(FIXTURES / "102", entry_format=2)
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
    one(lint_entry(e, entry_format=2), text)


@pytest.mark.parametrize("kind", ["duplicate", "same-cause"])
def test_format_2_kinds(entry, kind):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [{"issue": 5, "kind": kind, "part": "p"}]})
    assert lint_entry(e, entry_format=2) == []


def test_format_1_item_with_kind_fails(entry):
    e = entry("102")
    item = {"issue": 5, "kind": "duplicate", "part": "p"}
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [item]})
    one(lint(e), "exactly the keys issue, part (entry format 1)")


def test_format_command_line(entry):
    e = entry("102")
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e), "--format", "2"], capture_output=True,
                         text=True)
    assert run.returncode == 1 and KEYS_2 in run.stdout
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e), "--format", "4"], capture_output=True,
                         text=True)
    assert run.returncode == 2
    e130 = entry("130")
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e130), "--format", "2"],
                         capture_output=True, text=True)
    assert (run.returncode, run.stdout) == (0, "")
    # The default is format 3.
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e130)], capture_output=True, text=True)
    assert run.returncode == 1 and "keys must be exactly cause_in, candidates" in run.stdout
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(entry("140"))], capture_output=True, text=True)
    assert (run.returncode, run.stdout) == (0, "")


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
    assert lint_entry(e, entry_format=2) == []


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
    one(lint_entry(e, entry_format=2), text)


def test_optional_keys_need_the_required_ones(entry):
    e = entry("130")
    item = {"issue": 5, "part": "p", "quote": "q", "comment": 1}  # no kind
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [item]})
    one(lint_entry(e, entry_format=2), KEYS_2)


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
        assert lint_entry(e, entry_format=2) == []


@pytest.mark.parametrize("own_part", ["", "  ", "o" * 201, "two\nlines", "ends with a newline\n", "a\r\nb", "a b",
                                      5, None, True, ["the whole issue"], {"part": "x"}])
def test_bad_own_part(entry, own_part):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, own_part=own_part)]})
    one(lint_entry(e, entry_format=2), "own_part must be one line of 1 to 200 characters")


def test_own_part_needs_the_required_keys_and_other_names_fail(entry):
    e = entry("130")
    write_json(e / "cause.json", {"cause_in": "sympy",
                                  "same_cause_as": [{"issue": 5, "part": "p", "own_part": "the whole issue"}]})
    one(lint_entry(e, entry_format=2), KEYS_2)
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict(GOOD_ITEM, ownpart="the whole issue")]})
    one(lint_entry(e, entry_format=2), KEYS_2)


@pytest.mark.parametrize("extra", [{"own_part": "the whole issue"}, {"own_part": "x", "quote": "q", "comment": 1}])
def test_format_1_with_own_part_fails(entry, extra):
    e = entry("102")
    write_json(e / "cause.json", {"cause_in": "sympy", "same_cause_as": [dict({"issue": 5, "part": "p"}, **extra)]})
    one(lint(e), "must be an object with exactly the keys issue, part (entry format 1)")


# Format 3: candidates in cause.json, links.json and links/.

def lint3(entry_dir, stage="final", **kwargs):
    return lint_entry(entry_dir, stage, entry_format=3, **kwargs)


def links_of(e):
    return json.loads((e / "links.json").read_text())["links"]


def write_links(e, items):
    write_json(e / "links.json", {"links": items})


def test_format_3_entry_is_clean_and_its_stages():
    assert lint3(FIXTURES / "140") == lint3(FIXTURES / "140", "links") == []
    assert lint3(FIXTURES / "140", "fix") == [
        "links.json: not allowed for verdict 'confirmed' at stage 'fix'",
        "links: not allowed for verdict 'confirmed' at stage 'fix'"]
    # In format 2 the links files are not allowed, and cause.json has same_cause_as.
    problems = lint_entry(FIXTURES / "140", entry_format=2)
    assert "cause.json: keys must be exactly cause_in, same_cause_as; found cause_in, candidates" in problems
    assert "links.json: not allowed for verdict 'confirmed' at stage 'final'" in problems
    one(lint_entry(FIXTURES / "130", "links", entry_format=2), "stage 'links' needs entry format 3")


def test_format_3_needs_links_json_at_the_end(entry):
    e = entry("140")
    (e / "links.json").unlink()
    shutil.rmtree(e / "links")
    one(lint3(e), "links.json: missing (required for verdict 'confirmed' at stage 'final')")
    assert lint3(e, "fix") == []
    write_links(e, [])
    assert lint3(e) == [f"links.json: candidate {n} (in cause.json) has no item" for n in (120, 109, 99999)]
    write_json(e / "cause.json", {"cause_in": "sympy", "candidates": []})
    assert lint3(e) == []  # no candidates, no links: an empty list
    e = entry("101")
    write_links(e, [])
    one(lint3(e), "links.json: not allowed for verdict 'not-a-bug-report'")
    assert "stage 'links' applies only to confirmed entries, not 'not-a-bug-report'" in lint3(e, "links")


@pytest.mark.parametrize("cause, text", [
    ({"cause_in": "sympy", "same_cause_as": []}, "keys must be exactly cause_in, candidates"),
    ({"cause_in": "sympy", "candidates": {}}, "candidates must be a list"),
    ({"cause_in": "sympy", "candidates": [{"issue": 120}]}, "exactly the keys issue, why"),
    ({"cause_in": "sympy", "candidates": [{"issue": 120, "why": "w", "part": "p"}]}, "exactly the keys issue, why"),
    ({"cause_in": "sympy", "candidates": [{"issue": 120, "why": " "}]}, "why must be a non-empty string"),
    ({"cause_in": "sympy", "candidates": [{"issue": "120", "why": "w"}]}, "issue must be a positive integer"),
    ({"cause_in": "sympy", "candidates": [{"issue": 140, "why": "w"}]}, "own issue"),
])
def test_candidates(entry, cause, text):
    e = entry("140")
    write_json(e / "cause.json", cause)
    one(lint3(e), text)


def test_a_candidate_without_an_item(entry):
    e = entry("140")
    write_links(e, [item for item in links_of(e) if item["issue"] != 99999])
    assert lint3(e) == ["links.json: candidate 99999 (in cause.json) has no item"]
    # An item may name an issue that is not a candidate (103 here).
    assert any(item["issue"] == 103 for item in links_of(entry("140", "141")))


@pytest.mark.parametrize("relation", ["duplicate", "same-cause", "same-fix-only", "already-fixed", "unrelated",
                                      "not-checked"])
def test_each_relation_needs_only_issue_relation_and_why(entry, relation):
    e = entry("140")
    write_json(e / "cause.json", {"cause_in": "sympy", "candidates": [{"issue": 120, "why": "w"}]})
    write_links(e, [{"issue": 120, "relation": relation, "why": "w"}])
    for path in (e / "links").iterdir():
        if path.name != "120.py":
            path.unlink()
    if relation == "not-checked":
        one(lint3(e), "links/120.py: not allowed when every item for issue 120 is not-checked")
        (e / "links" / "120.py").unlink()
    assert lint3(e) == []
    if relation in ("duplicate", "same-cause", "same-fix-only", "already-fixed"):
        (e / "links" / "120.py").unlink()
        one(lint3(e), f"links/120.py: missing (required for relation {relation!r})")
    elif relation == "unrelated":
        (e / "links" / "120.py").unlink()
        assert lint3(e) == []  # a script is allowed, not required


GOOD_LINK = {"issue": 120, "relation": "duplicate", "why": "w"}


@pytest.mark.parametrize("extra", [
    {"part": "add(1, 1)"},
    {"own_part": "the whole issue"},
    {"own_part": "not reported in this issue: add(2, 2)"},
    {"part": "p", "own_part": "o" * 200, "quote": "q" * 200, "comment": 5},
])
def test_optional_keys_of_a_link(entry, extra):
    e = entry("140")
    write_links(e, [dict(GOOD_LINK, **extra)] + links_of(e)[1:])
    assert lint3(e) == []


@pytest.mark.parametrize("item, text", [
    ({"issue": 120, "relation": "duplicate"}, "must be an object with the keys issue, relation, why"),
    (dict(GOOD_LINK, kind="duplicate"), "must be an object with the keys issue, relation, why"),
    (dict(GOOD_LINK, relation="related"), "relation must be one of duplicate, same-cause, same-fix-only"),
    (dict(GOOD_LINK, why=""), "why must be a non-empty string"),
    (dict(GOOD_LINK, issue=140), "own issue"),
    (dict(GOOD_LINK, issue=0), "issue must be a positive integer"),
    (dict(GOOD_LINK, part=""), "part must be a non-empty string"),
    (dict(GOOD_LINK, own_part="two\nlines"), "own_part must be one line of 1 to 200 characters"),
    (dict(GOOD_LINK, own_part="o" * 201), "own_part must be one line of 1 to 200 characters"),
    (dict(GOOD_LINK, quote=""), "quote must be one line of 1 to 200 characters"),
    (dict(GOOD_LINK, comment="5"), "comment must be a positive integer"),
    (dict(GOOD_LINK, relation="already-fixed", own_part="the whole issue"),
     "own_part is not allowed for relation 'already-fixed'"),
])
def test_bad_link_items(entry, item, text):
    e = entry("140")
    write_links(e, [item] + links_of(e)[1:])
    problems = lint3(e)
    assert any(text in p for p in problems), problems
    assert all(p.startswith("links.json: links[0]") or "120" in p for p in problems), problems


def test_files_in_links(entry):
    e = entry("140")
    (e / "links" / "notes.txt").write_text("x")
    (e / "links" / "0120.py").write_text("x")
    (e / "links" / "5.py").write_text("print('OK [x]')\n")
    (e / "links" / "103.py").write_text("print(\n")
    problems = lint3(e)
    assert problems == [
        "links/0120.py: a file in links/ must be named '<issue number>.py'",
        problems[1],
        "links/notes.txt: a file in links/ must be named '<issue number>.py'",
        "links/5.py: no item for issue 5 in links.json",
    ] and problems[1].startswith("links/103.py: does not compile")
    e = entry("140", "142")
    shutil.rmtree(e / "links")
    (e / "links").write_text("x")
    assert "links: must be a directory" in lint3(e)


def test_several_items_for_one_issue_need_checks(entry):
    e = entry("140")
    items = links_of(e)
    assert [i.get("checks") for i in items if i["issue"] == 109] == [["example 1"], ["example 2"]]
    for bad, text in [
        ({1: {"checks": None}}, "links[1]: checks is required: issue 109 has more than one item"),
        ({1: {"checks": ["example 2"]}}, "links[2]: checks 'example 2' is also in links[1]"),
        ({1: {"checks": []}}, "checks must be a non-empty list of distinct example names"),
        ({1: {"checks": ["a", "a"]}}, "checks must be a non-empty list of distinct example names"),
        ({1: {"checks": ["a: b"]}}, "checks must be a non-empty list of distinct example names"),
        ({1: {"checks": [" a"]}}, "checks must be a non-empty list of distinct example names"),
        ({1: {"checks": "example 1"}}, "checks must be a non-empty list of distinct example names"),
        ({0: {"checks": ["x"]}}, "links[0]: checks is only for an issue with more than one item that needs a script"),
    ]:
        changed = [dict(item) for item in items]
        for i, change in bad.items():
            changed[i].update(change)
            if change.get("checks", 1) is None:
                del changed[i]["checks"]
        write_links(e, changed)
        one(lint3(e), text)
    # An unrelated item of an issue with several tested items may own checks; a not-checked one may not.
    write_links(e, items + [{"issue": 109, "relation": "unrelated", "why": "w", "checks": ["example 3"]}])
    assert lint3(e) == []
    write_links(e, items + [{"issue": 109, "relation": "not-checked", "why": "w", "checks": ["example 3"]}])
    one(lint3(e), "checks is not allowed for relation 'not-checked'")


def test_links_added_to_a_format_1_entry(entry):
    """A links-only run: the rest of the entry is linted in its base format, its candidates are same_cause_as."""
    e = entry("102")
    shutil.copytree(FIXTURES / "links-102", e, dirs_exist_ok=True)
    assert lint3(e, base_format=1) == lint3(e, "links", base_format=1) == []
    assert "links.json: not allowed for verdict 'confirmed' at stage 'final'" in lint_entry(e, entry_format=1)
    assert lint_entry(e, entry_format=2, base_format=1) == [
        "base format 1 needs entry format 3 (links added by a later run)"]
    write_links(e, links_of(e)[:1])
    assert lint3(e, base_format=1) == ["links/120.py: no item for issue 120 in links.json",
                                       "links.json: candidate 120 (in cause.json) has no item"]
    run = subprocess.run([sys.executable, str(TOOLS / "lint.py"), str(e), "--base-format", "1"],
                         capture_output=True, text=True)
    assert run.returncode == 1 and "candidate 120" in run.stdout
