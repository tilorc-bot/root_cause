#!/usr/bin/env python3
"""Static checks on one catalogue entry folder.

    python lint.py ENTRY_DIR [--stage triage|cause|fix|links|final] [--format 1|2|3] [--base-format 1|2|3]
                   [--sympy PATH]

Prints one problem per line; exit status 0 when the entry is clean, 1 when
not. Never runs repro.py. With --sympy PATH, each fix is also checked with
`git -C PATH apply --check`, which does not change PATH.

Stages, for the checks run after each step of a triage:
  triage  triage.json (and repro.py for confirmed or already-fixed); later
          files are not allowed yet
  cause   also report.md and cause.json (confirmed only)
  fix     also fixes/ (confirmed only)
  links   also links.json and links/ (confirmed only; format 3 only)
  final   the published entry (the default; the same rules as links in
          format 3, as fix in formats 1 and 2)

Entry formats (--format, default 3). Format 3: cause.json has "cause_in"
and "candidates", a list of {"issue", "why"}; the links step writes
links.json, {"links": [item, ...]}, and links/<N>.py, one script of checks
for each linked issue N (see the README). Formats 1 and 2: cause.json has
"cause_in" and "same_cause_as", and there are no links. Format 1 items of
same_cause_as have exactly "issue" and "part"; format 2 items have "issue",
"kind" and "part", where kind is "duplicate" (the same bug reported again)
or "same-cause" (the same code goes wrong for the same reason, but what is
reported differs), and may also have "quote" (the first words of the part,
copied from the issue: one line of at most 200 characters), "comment" (the
id of the issue comment the part is in) and "own_part" (which part of this
entry's issue the link is about: one line of at most 200 characters).

--base-format is for an entry whose links were added by a later run (a run
with base_run): --format is then 3, the format of the links, and
--base-format the format of the run that wrote the rest of the entry; the
candidates of a format 1 or 2 entry are the issues in its same_cause_as.
It defaults to --format.

This file is self-contained (standard library only) so that it can be
copied alone into another directory.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

VERDICTS = (
    "not-a-bug-report",
    "confirmed",
    "already-fixed",
    "cannot-reproduce",
    "user-error",
    "expected-behaviour",
    "missing-feature",
    "unclear",
)
STAGES = ("triage", "cause", "fix", "links", "final")
FORMATS = (1, 2, 3)
SAME_CAUSE_KEYS = {1: ("issue", "part"), 2: ("issue", "kind", "part")}
# Optional keys, added to format 2 on 2026-12-16 (quote and comment, then own_part).
SAME_CAUSE_OPTIONAL = {1: (), 2: ("quote", "comment", "own_part")}
QUOTE_MAX = 200  # for quote and own_part
SAME_CAUSE_KINDS = ("duplicate", "same-cause")
CANDIDATE_KEYS = ("issue", "why")
RELATIONS = ("duplicate", "same-cause", "same-fix-only", "already-fixed", "unrelated", "not-checked")
TESTED = RELATIONS[:4]  # the relations that need a script in links/
LINK_KEYS = ("issue", "relation", "why")
LINK_OPTIONAL = ("part", "own_part", "quote", "comment", "checks")
ENTRY_FILES = ("triage.json", "repro.py", "report.md", "cause.json", "fixes", "links.json", "links")
FOLDERS = ("fixes", "links")
FIX_NAME = re.compile(r"[a-z0-9][a-z0-9-]*\.diff\Z")
LINK_SCRIPT = re.compile(r"([1-9][0-9]*)\.py\Z")
PREFIX = re.compile(r"[^\]/\n:]{1,60}\Z")  # the words before the colon in a check's name
HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
GIT_HEADERS = (
    "index ", "old mode ", "new mode ", "deleted file mode ", "new file mode ",
    "similarity index ", "dissimilarity index ",
    "rename from ", "rename to ", "copy from ", "copy to ",
)


def lint(entry_dir, stage="final", sympy=None, entry_format=3, base_format=None):
    """Return the list of problems with the entry folder (empty when clean), in entry format `entry_format`.

    With `base_format` (for links added by a later run), the files other than links.json and links/ are in
    that format, and `entry_format` must be 3."""
    entry = Path(entry_dir)
    if not entry.is_dir():
        return [f"{entry}: not a directory"]
    base_format = entry_format if base_format is None else base_format
    if base_format != entry_format and entry_format != 3:
        return [f"base format {base_format} needs entry format 3 (links added by a later run)"]
    if stage == "links" and entry_format != 3:
        return [f"stage 'links' needs entry format 3, not {entry_format}"]
    problems = []
    issue = None
    if re.fullmatch(r"[1-9][0-9]*", entry.name):
        issue = int(entry.name)
    else:
        problems.append(f"folder name {entry.name!r} is not an issue number")

    present = {p.name for p in entry.iterdir()}
    for name in sorted(present - set(ENTRY_FILES)):
        problems.append(f"{name}: unexpected file")
    for name in ENTRY_FILES:
        path = entry / name
        if name in present and (path.is_dir() != (name in FOLDERS) or path.is_symlink()):
            kind = "a directory" if name in FOLDERS else "a regular file"
            problems.append(f"{name}: must be {kind}")
            present.discard(name)

    verdict = None
    if "triage.json" in present:
        data = load_object(entry / "triage.json", ("verdict", "reason"), problems)
        if data is not None:
            verdict = data["verdict"]
            if verdict not in VERDICTS:
                problems.append(f"triage.json: verdict {verdict!r} is not one of {', '.join(VERDICTS)}")
                verdict = None
            if not nonempty_str(data["reason"]):
                problems.append("triage.json: reason must be a non-empty string")

    if "repro.py" in present:
        try:
            compile((entry / "repro.py").read_bytes(), "repro.py", "exec")
        except (SyntaxError, ValueError) as e:
            problems.append(f"repro.py: does not compile: {e}")

    if "report.md" in present:
        try:
            if not (entry / "report.md").read_text(encoding="utf-8").strip():
                problems.append("report.md: is empty")
        except UnicodeDecodeError:
            problems.append("report.md: is not UTF-8")

    cause_in = candidates = None
    if "cause.json" in present:
        listed = "candidates" if base_format >= 3 else "same_cause_as"
        data = load_object(entry / "cause.json", ("cause_in", listed), problems)
        if data is not None:
            cause_in = data["cause_in"]
            if not nonempty_str(cause_in):
                problems.append("cause.json: cause_in must be a non-empty string")
                cause_in = None
            if base_format >= 3:
                found = candidate_problems(data["candidates"], issue)
            else:
                found = same_cause_problems(data["same_cause_as"], issue, base_format)
            problems += found
            if not found:
                candidates = [item["issue"] for item in data[listed]]

    fixes = []
    if "fixes" in present:
        for path in sorted((entry / "fixes").iterdir()):
            rel = f"fixes/{path.name}"
            if not FIX_NAME.match(path.name):
                problems.append(f"{rel}: a fix must be named like 'name.diff' (lower-case letters, digits, '-')")
            elif not path.is_file() or path.is_symlink():
                problems.append(f"{rel}: must be a regular file")
            else:
                fixes.append(path)
                problems += [f"{rel}: {p}" for p in diff_problems(path.read_bytes())]
        if len(fixes) > 1 and "combined.diff" not in {p.name for p in fixes}:
            problems.append("fixes/: more than one fix, so one must be combined.diff (all fixes together)")
        if sympy is not None:
            for path in fixes:
                r = subprocess.run(["git", "-C", str(sympy), "apply", "--check", str(path.resolve())],
                                   capture_output=True, text=True)
                if r.returncode:
                    detail = " ".join(r.stderr.split())
                    problems.append(f"fixes/{path.name}: does not apply to {sympy}: {detail}")
    if not fixes:
        present.discard("fixes")

    scripts = {}  # linked issue -> links/<N>.py
    if "links" in present:
        for path in sorted((entry / "links").iterdir()):
            rel = f"links/{path.name}"
            m = LINK_SCRIPT.match(path.name)
            if not m:
                problems.append(f"{rel}: a file in links/ must be named '<issue number>.py'")
            elif not path.is_file() or path.is_symlink():
                problems.append(f"{rel}: must be a regular file")
            else:
                scripts[int(m.group(1))] = path
                try:
                    compile(path.read_bytes(), rel, "exec")
                except (SyntaxError, ValueError) as e:
                    problems.append(f"{rel}: does not compile: {e}")
        if not scripts:
            present.discard("links")
    if "links.json" in present:
        data = load_object(entry / "links.json", ("links",), problems)
        if data is not None:
            problems += links_problems(data["links"], issue, candidates, scripts)

    if stage in ("cause", "fix", "links") and verdict not in (None, "confirmed"):
        problems.append(f"stage {stage!r} applies only to confirmed entries, not {verdict!r}")
    if verdict is not None:
        required, allowed = expected_files(verdict, stage, cause_in, entry_format)
        for name in ENTRY_FILES:
            if name in required and name not in present:
                if name == "fixes":
                    problems.append("fixes/: a confirmed entry whose cause_in is 'sympy' needs at least one .diff")
                else:
                    problems.append(f"{name}: missing (required for verdict {verdict!r} at stage {stage!r})")
            elif name in present and name not in allowed:
                problems.append(f"{name}: not allowed for verdict {verdict!r} at stage {stage!r}")
    elif "triage.json" not in present:
        problems.append("triage.json: missing")
    return problems


def expected_files(verdict, stage, cause_in, entry_format=3):
    """Return (required, allowed) sets of entry file names. links/ is checked against links.json instead."""
    if verdict == "already-fixed":
        return {"triage.json", "repro.py"}, {"triage.json", "repro.py"}
    if verdict != "confirmed":
        return {"triage.json"}, {"triage.json"}
    required = {"triage.json", "repro.py"}
    if stage != "triage":
        required |= {"report.md", "cause.json"}
    allowed = set(required)
    if stage in ("fix", "links", "final"):
        allowed.add("fixes")
        if cause_in is None or cause_in == "sympy":
            required.add("fixes")
    if stage in ("links", "final") and entry_format == 3:
        required.add("links.json")
        allowed |= {"links.json", "links"}
    return required, allowed


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def load_object(path, keys, problems):
    """Parse a JSON object with exactly the given keys; record problems, return it or None."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        problems.append(f"{path.name}: not valid JSON: {e}")
        return None
    if not isinstance(data, dict):
        problems.append(f"{path.name}: must be a JSON object")
        return None
    if set(data) != set(keys):
        problems.append(f"{path.name}: keys must be exactly {', '.join(keys)}; found {', '.join(data) or 'none'}")
        return None
    return data


def same_cause_problems(value, issue, entry_format=2):
    if not isinstance(value, list):
        return ["cause.json: same_cause_as must be a list"]
    keys, optional = SAME_CAUSE_KEYS[entry_format], SAME_CAUSE_OPTIONAL[entry_format]
    if optional:
        expected = f"the keys {', '.join(keys)}, and optionally {', '.join(optional)}"
    else:
        expected = f"exactly the keys {', '.join(keys)}"
    problems = []
    for i, item in enumerate(value):
        where = f"cause.json: same_cause_as[{i}]"
        if not isinstance(item, dict) or not set(keys) <= set(item) <= set(keys + optional):
            problems.append(f"{where}: must be an object with {expected} (entry format {entry_format})")
            continue
        for key in ("quote", "own_part"):
            text = item.get(key, "x")
            if not nonempty_str(text) or len(text) > QUOTE_MAX or text.splitlines() != [text]:
                problems.append(f"{where}: {key} must be one line of 1 to {QUOTE_MAX} characters")
        if "comment" in item and (type(item["comment"]) is not int or item["comment"] <= 0):
            problems.append(f"{where}: comment must be a positive integer (a comment id)")
        if entry_format >= 2 and item["kind"] not in SAME_CAUSE_KINDS:
            problems.append(f"{where}: kind must be one of {', '.join(SAME_CAUSE_KINDS)}")
        other = item["issue"]
        if type(other) is not int or other <= 0:
            problems.append(f"{where}: issue must be a positive integer")
        elif other == issue:
            problems.append(f"{where}: issue is this entry's own issue")
        if not nonempty_str(item["part"]):
            problems.append(f"{where}: part must be a non-empty string")
    return problems


def one_line(text):
    return nonempty_str(text) and len(text) <= QUOTE_MAX and text.splitlines() == [text]


def candidate_problems(value, issue):
    if not isinstance(value, list):
        return ["cause.json: candidates must be a list"]
    problems = []
    for i, item in enumerate(value):
        where = f"cause.json: candidates[{i}]"
        if not isinstance(item, dict) or set(item) != set(CANDIDATE_KEYS):
            problems.append(f"{where}: must be an object with exactly the keys {', '.join(CANDIDATE_KEYS)}")
            continue
        problems += [f"{where}: {p}" for p in other_issue_problems(item["issue"], issue)]
        if not nonempty_str(item["why"]):
            problems.append(f"{where}: why must be a non-empty string")
    return problems


def other_issue_problems(other, issue):
    if type(other) is not int or other <= 0:
        return ["issue must be a positive integer"]
    if other == issue:
        return ["issue is this entry's own issue"]
    return []


def links_problems(value, issue, candidates, scripts):
    """Problems with the items of links.json, given the candidates of cause.json (None when unknown) and the
    scripts in links/ (linked issue -> path)."""
    if not isinstance(value, list):
        return ["links.json: links must be a list"]
    problems = []
    by_issue = {}  # linked issue -> [(index, item)]
    for i, item in enumerate(value):
        where = f"links.json: links[{i}]"
        if not isinstance(item, dict) or not set(LINK_KEYS) <= set(item) <= set(LINK_KEYS + LINK_OPTIONAL):
            problems.append(f"{where}: must be an object with the keys {', '.join(LINK_KEYS)}, and optionally "
                            f"{', '.join(LINK_OPTIONAL)}")
            continue
        found = [f"{where}: {p}" for p in other_issue_problems(item["issue"], issue)]
        relation = item["relation"]
        if relation not in RELATIONS:
            found.append(f"{where}: relation must be one of {', '.join(RELATIONS)}")
        if not nonempty_str(item["why"]):
            found.append(f"{where}: why must be a non-empty string")
        if "part" in item and not nonempty_str(item["part"]):
            found.append(f"{where}: part must be a non-empty string")
        for key in ("quote", "own_part"):
            if key in item and not one_line(item[key]):
                found.append(f"{where}: {key} must be one line of 1 to {QUOTE_MAX} characters")
        if "comment" in item and (type(item["comment"]) is not int or item["comment"] <= 0):
            found.append(f"{where}: comment must be a positive integer (a comment id)")
        if relation == "already-fixed" and "own_part" in item:
            found.append(f"{where}: own_part is not allowed for relation 'already-fixed'")
        if "checks" in item:
            checks = item["checks"]
            if (not isinstance(checks, list) or not checks or len(set(map(str, checks))) != len(checks)
                    or not all(isinstance(c, str) and PREFIX.match(c) and c == c.strip() for c in checks)):
                found.append(f"{where}: checks must be a non-empty list of distinct example names (the words "
                             "before the colon in the names of the checks, without ':', ']' or '/')")
                item = dict(item, checks=[])  # present, but nothing to compare
        problems += found
        if not other_issue_problems(item["issue"], issue) and relation in RELATIONS:
            by_issue.setdefault(item["issue"], []).append((i, item))
    for other, items in sorted(by_issue.items()):
        tested = [(i, item) for i, item in items if item["relation"] in TESTED]
        if tested and other not in scripts:
            problems.append(f"links/{other}.py: missing (required for relation {tested[0][1]['relation']!r})")
        if other in scripts and all(item["relation"] == "not-checked" for _, item in items):
            problems.append(f"links/{other}.py: not allowed when every item for issue {other} is not-checked")
        if len(tested) > 1:
            for i, item in tested:
                if "checks" not in item:
                    problems.append(f"links.json: links[{i}]: checks is required: issue {other} has more than one "
                                    "item that needs a script")
            seen = {}
            for i, item in items:
                if item["relation"] == "not-checked" and "checks" in item:
                    problems.append(f"links.json: links[{i}]: checks is not allowed for relation 'not-checked'")
                for name in item.get("checks", []):
                    if name in seen:
                        problems.append(f"links.json: links[{i}]: checks {name!r} is also in links[{seen[name]}]")
                    seen.setdefault(name, i)
        else:
            for i, item in items:
                if "checks" in item:
                    problems.append(f"links.json: links[{i}]: checks is only for an issue with more than one item "
                                    "that needs a script")
    named = {item.get("issue") for item in value if isinstance(item, dict) and type(item.get("issue")) is int}
    for other in sorted(set(scripts) - named):
        problems.append(f"links/{other}.py: no item for issue {other} in links.json")
    for other in candidates or []:
        if other not in named:
            problems.append(f"links.json: candidate {other} (in cause.json) has no item")
    return problems


def diff_problems(data):
    """Problems with a fix file: it must be a unified diff (optionally after a
    free-text description) that changes only text files inside the SymPy tree."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return ["is not UTF-8 text"]
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    problems = []
    files = 0
    old = new = 0  # lines still expected in the current hunk
    state = "preamble"  # preamble, header, minus (after ---), plus (after +++), hunk
    for n, line in enumerate(lines, 1):
        if state == "hunk":
            if line.startswith("\\"):
                continue
            tag = line[:1]
            if tag in (" ", "") and old and new:
                old, new = old - 1, new - 1
            elif tag == "-" and old:
                old -= 1
            elif tag == "+" and new:
                new -= 1
            else:
                problems.append(f"line {n}: does not fit the hunk's line counts")
                return problems
            if not old and not new:
                state = "plus"  # another hunk or another file may follow
            continue
        if line.startswith("diff --git "):
            if state == "minus":
                problems.append(f"line {n}: '---' line without '+++' line")
            if not line.startswith("diff --git a/"):
                problems.append(f"line {n}: paths must start with a/ and b/ (git diff format)")
            state = "header"
            files += 1
        elif state == "preamble" and not line.startswith("--- "):
            continue
        elif state == "plus" and line.startswith("\\"):
            continue  # "\ No newline at end of file" after a hunk's last line
        elif line.startswith("--- ") and state in ("preamble", "header", "plus"):
            problems += path_problems(n, line[4:], "a/")
            if state != "header":
                files += 1
            state = "minus"
        elif line.startswith("+++ ") and state == "minus":
            problems += path_problems(n, line[4:], "b/")
            state = "plus"
        elif line.startswith("@@") and state == "plus":
            m = HUNK.match(line)
            if not m:
                problems.append(f"line {n}: malformed hunk header")
                return problems
            old = 1 if m.group(1) is None else int(m.group(1))
            new = 1 if m.group(2) is None else int(m.group(2))
            state = "hunk" if old or new else "plus"
        elif state == "header" and line.startswith(GIT_HEADERS):
            if line.startswith(("rename ", "copy ")):
                problems += path_problems(n, line.split(" ", 2)[2], "")
            if line.endswith(" 120000") or line.endswith(" 160000"):
                problems.append(f"line {n}: symbolic links and submodules are not allowed")
        elif line.startswith(("Binary files ", "GIT binary patch")):
            problems.append(f"line {n}: binary changes are not allowed")
        else:
            problems.append(f"line {n}: not part of a unified diff: {line[:60]!r}")
    if state == "hunk":
        problems.append("ends inside a hunk")
    elif state == "minus":
        problems.append("ends after a '---' line")
    if not files:
        problems.append("contains no diff")
    return problems


def path_problems(n, raw, prefix):
    path = raw.split("\t")[0]
    if path == "/dev/null" and prefix:
        return []
    if not path.startswith(prefix):
        return [f"line {n}: path {path!r} must start with {prefix!r}"]
    parts = path[len(prefix):].split("/")
    if path.startswith('"') or any(p in ("", ".", "..", ".git") for p in parts):
        return [f"line {n}: path {path!r} is not a plain relative path inside the SymPy tree"]
    return []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("entry_dir", metavar="ENTRY_DIR", help="the entry folder, named by issue number")
    parser.add_argument("--stage", choices=STAGES, default="final",
                        help="which step's files to require (default: final)")
    parser.add_argument("--format", type=int, choices=FORMATS, default=3, dest="entry_format",
                        help="entry format version, from the run line of the entry (default: 3)")
    parser.add_argument("--base-format", type=int, choices=FORMATS, dest="base_format",
                        help="for links added by a later run: the format of the run that wrote the rest "
                             "(default: --format)")
    parser.add_argument("--sympy", metavar="PATH",
                        help="a SymPy checkout: also check that each fix applies to it (it is not changed)")
    args = parser.parse_args(argv)
    problems = lint(args.entry_dir, args.stage, args.sympy, args.entry_format, args.base_format)
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
