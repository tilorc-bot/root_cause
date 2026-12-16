#!/usr/bin/env python3
"""Check suggestions.jsonl, the issues that could probably be closed.

    python check_suggestions.py [FILE]

FILE defaults to suggestions.jsonl at the repository root; a missing file
means no suggestions yet and passes. Each line is one JSON object (a record):

  id              a positive integer, unique in the file
  action          "duplicate", "fixed" or "not-a-bug"
  close           the issues suggested for closing: a non-empty list of distinct
                  positive integers
  keep            for "duplicate" only, and required there: the issue to keep
                  open, not in `close`
  status          "agreed" (both models agree on these closures), "disputed"
                  (the first model suggested it, the second did not agree) or
                  "unchecked" (no second check yet)
  summary         one to three sentences for the list
  before_closing  optional: what a maintainer should do or know first
  found           by the first model: {"by", "date", "suggested": {"close",
                  "keep" (optional)}, "reason", "evidence", "doubts"}
  checked         by the second model, absent when unchecked: {"by", "date",
                  "verdict" ("agree", "agree-in-part" or "disagree"), "note",
                  "keep_open": [{"issue", "why"}, ...], "already_known" (true or
                  false)}

An agreed record has the verdict "agree" or "agree-in-part", a disputed one
"disagree", and no issue the second model kept open is in an agreed record's
`close`. The issues in `keep_open` are among those the first model suggested
closing (`found.suggested.close`). Where the verdict is "agree-in-part",
`close` and `keep_open` together are exactly those issues, and `keep` may
differ from the one first suggested; otherwise `close` and `keep` are what
the first model suggested (`found.suggested.keep` defaults to `keep`, and is
only for a duplicate). Among agreed records an issue is in at most one `close`
list, and the issue to keep of one is in no `close` list of another. Dates are
calendar dates, YYYY-MM-DD; texts contain no unpaired surrogate. No other keys
are allowed. Prints the problems; exit status 1 when there are any.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACTIONS = ("duplicate", "fixed", "not-a-bug")
STATUSES = ("agreed", "disputed", "unchecked")
VERDICTS = ("agree", "agree-in-part", "disagree")
KEYS = {"id", "action", "close", "keep", "status", "summary", "before_closing", "found", "checked"}
FOUND_KEYS = {"by", "date", "suggested", "reason", "evidence", "doubts"}
CHECKED_KEYS = {"by", "date", "verdict", "note", "keep_open", "already_known"}
# A surrogate left in a decoded string (JSON accepts the escape "\ud800" alone); it cannot be written as UTF-8.
SURROGATE = re.compile("[\ud800-\udfff]")


def number(value):
    """A positive integer (not a bool)."""
    return type(value) is int and value > 0


def text(value, empty=False):
    return isinstance(value, str) and (empty or bool(value.strip()))


def date(value):
    """A calendar date, YYYY-MM-DD (not a week date such as 2026-W01-1, which Python 3.11 also reads)."""
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        return datetime.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def issue_list(value):
    return isinstance(value, list) and bool(value) and all(map(number, value)) and len(set(value)) == len(value)


def strings(value):
    """Every string in a decoded JSON value, keys included."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from strings(item)


def exact_keys(obj, required, optional, where):
    out = [f"{where}missing key {k!r}" for k in sorted(required - set(obj))]
    out += [f"{where}unknown key {k!r}" for k in sorted(set(obj) - required - optional)]
    return out


def record_problems(r):
    """The problems of one record on its own."""
    if not isinstance(r, dict):
        return ["not a JSON object"]
    out = exact_keys(r, KEYS - {"keep", "before_closing", "checked"}, {"keep", "before_closing", "checked"}, "")
    if any(SURROGATE.search(s) for s in strings(r)):
        out.append("a text contains an unpaired surrogate (an escape \\ud800 to \\udfff), which is not valid UTF-8")
    if "id" in r and not number(r["id"]):
        out.append("id must be a positive integer")
    if "action" in r and r["action"] not in ACTIONS:
        out.append(f"action must be one of {', '.join(ACTIONS)}")
    if "close" in r and not issue_list(r["close"]):
        out.append("close must be a non-empty list of distinct positive integers")
    if r.get("action") == "duplicate":
        if "keep" not in r:
            out.append("a duplicate needs keep")
        elif not number(r["keep"]):
            out.append("keep must be a positive integer")
        elif isinstance(r.get("close"), list) and r["keep"] in r["close"]:
            out.append("keep is also in close")
    elif "keep" in r:
        out.append("keep is only for a duplicate")
    if "status" in r and r["status"] not in STATUSES:
        out.append(f"status must be one of {', '.join(STATUSES)}")
    if "summary" in r and not text(r["summary"]):
        out.append("summary must be a non-empty string")
    if "before_closing" in r and not text(r["before_closing"]):
        out.append("before_closing must be a non-empty string")
    if "found" in r:
        out += found_problems(r["found"])
    if r.get("status") == "unchecked":
        if "checked" in r:
            out.append("an unchecked record has no checked")
    elif "checked" not in r:
        if r.get("status") in STATUSES:
            out.append(f"status {r['status']} needs checked")
    else:
        out += checked_problems(r["checked"], r)
    return out + proposal_problems(r)


def found_problems(found):
    if not isinstance(found, dict):
        return ["found must be an object"]
    out = exact_keys(found, FOUND_KEYS, set(), "found: ")
    for key in ("by", "reason", "evidence"):
        if key in found and not text(found[key]):
            out.append(f"found: {key} must be a non-empty string")
    if "doubts" in found and not text(found["doubts"], empty=True):
        out.append("found: doubts must be a string")
    if "date" in found and not date(found["date"]):
        out.append("found: date must be YYYY-MM-DD")
    suggested = found.get("suggested")
    if "suggested" in found:
        if not isinstance(suggested, dict):
            out.append("found: suggested must be an object")
        else:
            out += exact_keys(suggested, {"close"}, {"keep"}, "found: suggested: ")
            if "close" in suggested and not issue_list(suggested["close"]):
                out.append("found: suggested: close must be a non-empty list of distinct positive integers")
            if "keep" in suggested:
                if not number(suggested["keep"]):
                    out.append("found: suggested: keep must be a positive integer")
                elif isinstance(suggested.get("close"), list) and suggested["keep"] in suggested["close"]:
                    out.append("found: suggested: keep is also in close")
    return out


def checked_problems(checked, r):
    if not isinstance(checked, dict):
        return ["checked must be an object"]
    out = exact_keys(checked, CHECKED_KEYS, set(), "checked: ")
    if "by" in checked and not text(checked["by"]):
        out.append("checked: by must be a non-empty string")
    if "note" in checked and not text(checked["note"]):
        out.append("checked: note must be a non-empty string")
    if "date" in checked and not date(checked["date"]):
        out.append("checked: date must be YYYY-MM-DD")
    if "already_known" in checked and type(checked["already_known"]) is not bool:
        out.append("checked: already_known must be true or false")
    verdict = checked.get("verdict")
    if "verdict" in checked and verdict not in VERDICTS:
        out.append(f"checked: verdict must be one of {', '.join(VERDICTS)}")
    elif r.get("status") == "agreed" and verdict == "disagree":
        out.append("an agreed record cannot have the verdict disagree")
    elif r.get("status") == "disputed" and verdict in ("agree", "agree-in-part"):
        out.append(f"a disputed record cannot have the verdict {verdict}")
    keep_open = checked.get("keep_open")
    if "keep_open" in checked:
        items = keep_open if isinstance(keep_open, list) else None
        if items is None or not all(isinstance(k, dict) and set(k) == {"issue", "why"} and number(k["issue"])
                                    and text(k["why"]) for k in items):
            out.append('checked: keep_open must be a list of {"issue": <positive integer>, "why": <text>}')
        elif len({k["issue"] for k in items}) != len(items):
            out.append("checked: keep_open names an issue twice")
        elif r.get("status") == "agreed" and issue_list(r.get("close")):
            both = sorted({k["issue"] for k in items} & set(r["close"]))
            if both:
                out.append(f"an agreed record closes an issue the second model kept open: {both}")
    return out


def proposal_problems(r):
    """How `close`, `keep` and `keep_open` follow from what the first model suggested; checked only when those
    fields are well formed (their own problems are reported elsewhere)."""
    found = r.get("found") if isinstance(r.get("found"), dict) else {}
    suggested = found.get("suggested") if isinstance(found.get("suggested"), dict) else {}
    checked = r.get("checked") if isinstance(r.get("checked"), dict) else {}
    keep_open = checked.get("keep_open", [])
    if not (issue_list(r.get("close")) and issue_list(suggested.get("close")) and isinstance(keep_open, list)
            and all(isinstance(k, dict) and number(k.get("issue")) for k in keep_open)):
        return []
    out = []
    if "keep" in suggested and r.get("action") != "duplicate":
        out.append("found: suggested: keep is only for a duplicate")
    first, close, kept = set(suggested["close"]), set(r["close"]), {k["issue"] for k in keep_open}
    if kept - first:
        out.append(f"checked: keep_open names issues the first model did not suggest closing: {sorted(kept - first)}")
    if checked.get("verdict") == "agree-in-part":
        if close - first:
            out.append(f"close names issues the first model did not suggest closing: {sorted(close - first)}")
        if first - close - kept:
            out.append("agreed in part, but these issues the first model suggested closing are neither in close "
                       f"nor in keep_open: {sorted(first - close - kept)}")
        return out
    if close != first:
        out.append(f"close must be what the first model suggested, {sorted(first)}, unless the verdict is "
                   "agree-in-part")
    if suggested.get("keep", r.get("keep")) != r.get("keep"):
        out.append(f"keep must be the issue the first model suggested keeping, {suggested['keep']}, unless the "
                   "verdict is agree-in-part")
    return out


def check_lines(lines):
    """(records, problems): the records of the lines that parse and have no problem of their own, and every
    problem as (line number, message), the rules across records included."""
    records, problems, ids, closed_by, kept_by = [], [], {}, {}, {}
    for n, line in enumerate(lines, 1):
        if not line.strip():
            problems.append((n, "empty line"))
            continue
        try:
            r = json.loads(line)
        except ValueError as err:
            problems.append((n, f"not JSON: {err}"))
            continue
        own = record_problems(r)
        problems += [(n, p) for p in own]
        if own:
            continue
        if r["id"] in ids:
            problems.append((n, f"id {r['id']} is also on line {ids[r['id']]}"))
            continue
        ids[r["id"]] = n
        if r["status"] == "agreed":
            clash = [f"issue {i} is also in the close list of agreed record {closed_by[i]}"
                     for i in r["close"] if i in closed_by]
            clash += [f"issue {i} is the issue to keep of agreed record {kept_by[i]}"
                      for i in r["close"] if i in kept_by]
            if r.get("keep") in closed_by:
                clash.append(f"the issue to keep, {r['keep']}, is in the close list of agreed record "
                             f"{closed_by[r['keep']]}")
            problems += [(n, p) for p in clash]
            if clash:
                continue
            closed_by.update({i: r["id"] for i in r["close"]})
            if "keep" in r:
                kept_by[r["keep"]] = r["id"]
        records.append(r)
    return records, problems


def load(path):
    """(records, problems) of a suggestions file; a missing file has neither."""
    path = Path(path)
    if not path.is_file():
        return [], []
    return check_lines(path.read_text(encoding="utf-8").splitlines())


def named_issues(r):
    """Every issue a record names as one to close or keep, defensively (for fetching the tracker data)."""
    found = r.get("found") if isinstance(r.get("found"), dict) else {}
    suggested = found.get("suggested") if isinstance(found.get("suggested"), dict) else {}
    checked = r.get("checked") if isinstance(r.get("checked"), dict) else {}
    keep_open = checked.get("keep_open") if isinstance(checked.get("keep_open"), list) else []
    out = set()
    for value in (r.get("close"), [r.get("keep")], suggested.get("close"), [suggested.get("keep")],
                  [k.get("issue") for k in keep_open if isinstance(k, dict)]):
        out |= {n for n in (value if isinstance(value, list) else []) if number(n)}
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", default=str(ROOT / "suggestions.jsonl"), metavar="FILE")
    args = parser.parse_args(argv)
    if not Path(args.file).is_file():
        print(f"{args.file}: no such file, so no suggestions")
        return 0
    records, problems = load(args.file)
    for n, message in problems:
        print(f"{args.file}:{n}: {message}")
    if not problems:
        print(f"{args.file}: {len(records)} records, no problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
