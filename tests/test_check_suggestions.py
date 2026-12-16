import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import TOOLS

from check_suggestions import check_lines, load, main, named_issues


def record(**changes):
    """A valid agreed duplicate record, with changes; a change to None removes the key."""
    r = {"id": 1, "action": "duplicate", "close": [2, 3], "keep": 4, "status": "agreed",
         "summary": "Both report the same bug.", "before_closing": "Relink the pull request.",
         "found": {"by": "model-a", "date": "2026-12-16", "suggested": {"close": [2, 3], "keep": 4},
                   "reason": "r", "evidence": "e", "doubts": ""},
         "checked": {"by": "model-b", "date": "2026-12-16", "verdict": "agree", "note": "n", "keep_open": [],
                     "already_known": False}}
    for key, value in changes.items():
        if value is None:
            r.pop(key)
        else:
            r[key] = value
    return r


def nested(r, part, **changes):
    r = copy.deepcopy(r)
    for key, value in changes.items():
        if value is None:
            r[part].pop(key)
        else:
            r[part][key] = value
    return r


def problems(*records):
    return [message for _, message in check_lines([json.dumps(r) for r in records])[1]]


def test_a_valid_file():
    fixed = record(id=2, action="fixed", close=[5], keep=None, before_closing=None,
                   found=dict(record()["found"], suggested={"close": [5]}))
    unchecked = record(id=3, close=[6], status="unchecked", checked=None)
    disputed = record(id=4, close=[2], status="disputed",
                      checked=dict(record()["checked"], verdict="disagree", keep_open=[{"issue": 2, "why": "w"}]))
    records, found = check_lines([json.dumps(r) for r in (record(), fixed, unchecked, disputed)])
    assert found == [] and [r["id"] for r in records] == [1, 2, 3, 4]


@pytest.mark.parametrize("bad, message", [
    (record(id=0), "id must be a positive integer"),
    (record(id=True), "id must be a positive integer"),
    (record(action="wontfix"), "action must be one of duplicate, fixed, not-a-bug"),
    (record(close=[]), "close must be a non-empty list of distinct positive integers"),
    (record(close=[2, 2]), "close must be a non-empty list of distinct positive integers"),
    (record(close=["2"]), "close must be a non-empty list of distinct positive integers"),
    (record(keep=None), "a duplicate needs keep"),
    (record(keep=3), "keep is also in close"),
    (record(keep="4"), "keep must be a positive integer"),
    (record(action="fixed"), "keep is only for a duplicate"),
    (record(status="maybe"), "status must be one of agreed, disputed, unchecked"),
    (record(summary=" "), "summary must be a non-empty string"),
    (record(before_closing=""), "before_closing must be a non-empty string"),
    (record(colour="red"), "unknown key 'colour'"),
    (record(found=None), "missing key 'found'"),
    (record(found="x"), "found must be an object"),
    (nested(record(), "found", date="16 December"), "found: date must be YYYY-MM-DD"),
    (nested(record(), "found", date="2026-02-30"), "found: date must be YYYY-MM-DD"),
    (nested(record(), "found", reason=None), "found: missing key 'reason'"),
    (nested(record(), "found", evidence=""), "found: evidence must be a non-empty string"),
    (nested(record(), "found", doubts=None), "found: missing key 'doubts'"),
    (nested(record(), "found", suggested={"close": [2], "keep": 2}), "found: suggested: keep is also in close"),
    (nested(record(), "found", suggested={"keep": 4}), "found: suggested: missing key 'close'"),
    (nested(record(), "found", extra=1), "found: unknown key 'extra'"),
    (record(checked=None), "status agreed needs checked"),
    (record(status="unchecked"), "an unchecked record has no checked"),
    (nested(record(), "checked", verdict="yes"), "checked: verdict must be one of agree, agree-in-part, disagree"),
    (nested(record(), "checked", verdict="disagree"), "an agreed record cannot have the verdict disagree"),
    (nested(record(status="disputed"), "checked", verdict="agree"), "a disputed record cannot have the verdict agree"),
    (nested(record(), "checked", already_known="no"), "checked: already_known must be true or false"),
    (nested(record(), "checked", note=None), "checked: missing key 'note'"),
    (nested(record(), "checked", date="today"), "checked: date must be YYYY-MM-DD"),
    (nested(record(), "checked", keep_open=[{"issue": 9}]),
     'checked: keep_open must be a list of {"issue": <positive integer>, "why": <text>}'),
    (nested(record(), "checked", keep_open=[{"issue": 9, "why": "a"}, {"issue": 9, "why": "b"}]),
     "checked: keep_open names an issue twice"),
    (nested(record(), "checked", verdict="agree-in-part", keep_open=[{"issue": 3, "why": "w"}]),
     "an agreed record closes an issue the second model kept open: [3]"),
])
def test_each_rule_of_a_record(bad, message):
    assert message in problems(bad)


def test_the_rules_across_records():
    # Ids are unique.
    assert problems(record(), record(close=[7], keep=8)) == ["id 1 is also on line 1"]
    # Among agreed records an issue is in at most one close list; disputed and unchecked records may repeat one.
    assert problems(record(), record(id=2, close=[3, 9], keep=8)) == [
        "issue 3 is also in the close list of agreed record 1"]
    assert problems(record(), record(id=2, status="unchecked", checked=None)) == []
    # A line that is not JSON, an empty line, and a line that is not an object.
    found = check_lines(["{", "", "[1]", json.dumps(record())])
    assert [n for n, _ in found[1]] == [1, 2, 3] and [r["id"] for r in found[0]] == [1]


def test_a_record_with_a_problem_is_left_out(tmp_path):
    path = tmp_path / "suggestions.jsonl"
    path.write_text(json.dumps(record(action="x")) + "\n" + json.dumps(record(id=2)) + "\n")
    records, found = load(path)
    assert [r["id"] for r in records] == [2] and {n for n, _ in found} == {1}
    assert load(tmp_path / "none.jsonl") == ([], [])


def test_named_issues():
    r = nested(record(), "checked", keep_open=[{"issue": 11, "why": "w"}])
    r["found"]["suggested"] = {"close": [2, 10], "keep": 12}
    assert named_issues(r) == {2, 3, 4, 10, 11, 12}
    assert named_issues({"close": ["x", 5], "found": "?"}) == {5}


def test_command_line(tmp_path, capsys):
    path = tmp_path / "suggestions.jsonl"
    assert main([str(tmp_path / "missing.jsonl")]) == 0
    path.write_text(json.dumps(record()) + "\n")
    assert main([str(path)]) == 0 and "1 records, no problems" in capsys.readouterr().out
    path.write_text(json.dumps(record(keep=None)) + "\n")
    assert main([str(path)]) == 1 and f"{path}:1: a duplicate needs keep" in capsys.readouterr().out
    assert subprocess.run([sys.executable, str(TOOLS / "check_suggestions.py"), "--help"],
                          capture_output=True).returncode == 0


def test_the_repository_file_is_valid():
    path = Path(TOOLS).parent / "suggestions.jsonl"
    assert load(path)[1] == []
