#!/usr/bin/env python3
"""Static checks on one catalogue entry folder.

    python lint.py ENTRY_DIR [--stage triage|cause|fix|final] [--format 1|2|3] [--sympy PATH]

Prints one problem per line; exit status 0 when the entry is clean, 1 when
not. Never runs repro.py. With --sympy PATH, each fix is also checked with
`git -C PATH apply --check`, which does not change PATH.

Stages, for the checks run after each step of a triage:
  triage  triage.json (and repro.py for confirmed or already-fixed); later
          files are not allowed yet
  cause   also report.md and cause.json (confirmed only)
  fix     also fixes/ (confirmed only)
  final   the published entry (the default; the same rules as fix)

Entry formats (--format; default: the environment variable ENTRY_FORMAT when
it is set, otherwise the newest, 3): they differ only in cause.json. In
format 3 it is {"candidates": [...]} with an optional "cause_in" (absent
means the cause is in SymPy); each candidate has exactly "issue" (a positive
integer, not this entry's own, each issue at most once) and "why" (one line
of 1 to 600 characters). Formats 1 and 2 have "cause_in" and
"same_cause_as". Format 1 items of same_cause_as have exactly "issue" and
"part"; format 2 items have "issue", "kind" and "part", where kind is "duplicate"
(the same bug reported again) or "same-cause" (the same code goes wrong for
the same reason, but what is reported differs), and may also have "quote"
(the first words of the part, copied from the issue: one line of at most
200 characters), "comment" (the id of the issue comment the part is in) and
"own_part" (which part of this entry's issue the link is about: one line of
at most 200 characters).

The folder is named by the issue number, or, for a folder of analyses/, by
the run id (<issue>-<YYYYMMDD>-<HHMMSS>). run.json, which the publisher adds
(the line of the run that wrote the entry), is allowed at every stage and in
every format, and is not required here: it must be a JSON object of this
issue, and in an analysis folder its id must be the folder's name. Whether it
equals the line in runs.jsonl is checked by tables.py validate.

This file is self-contained (standard library only) so that it can be
copied alone into another directory.
"""

import argparse
import json
import os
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
STAGES = ("triage", "cause", "fix", "final")
FORMATS = (1, 2, 3)
SAME_CAUSE_KEYS = {1: ("issue", "part"), 2: ("issue", "kind", "part")}
# Optional keys, added to format 2 on 2026-12-16 (quote and comment, then own_part).
SAME_CAUSE_OPTIONAL = {1: (), 2: ("quote", "comment", "own_part")}
QUOTE_MAX = 200  # for quote and own_part
SAME_CAUSE_KINDS = ("duplicate", "same-cause")
CANDIDATE_KEYS = ("issue", "why")
WHY_MAX = 600  # for a candidate's why
ENTRY_FILES = ("triage.json", "repro.py", "report.md", "cause.json", "fixes")
RUN_FILE = "run.json"  # the run line, added by the publisher; allowed at every stage, in every format
FIX_NAME = re.compile(r"[a-z0-9][a-z0-9-]*\.diff\Z")
HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
GIT_HEADERS = (
    "index ", "old mode ", "new mode ", "deleted file mode ", "new file mode ",
    "similarity index ", "dissimilarity index ",
    "rename from ", "rename to ", "copy from ", "copy to ",
)


def lint(entry_dir, stage="final", sympy=None, entry_format=2):
    """Return the list of problems with the entry folder (empty when clean), in entry format `entry_format`."""
    entry = Path(entry_dir)
    if not entry.is_dir():
        return [f"{entry}: not a directory"]
    problems = []
    issue = None
    m = re.fullmatch(r"([1-9][0-9]*)(-[0-9]{8}-[0-9]{6})?", entry.name)
    if m:
        issue = int(m.group(1))
    else:
        problems.append(f"folder name {entry.name!r} is not an issue number (or a run id, for an analysis folder)")

    present = {p.name for p in entry.iterdir()}
    if RUN_FILE in present:
        present.discard(RUN_FILE)
        problems += run_file_problems(entry / RUN_FILE, issue, entry.name if m and m.group(2) else None)
    for name in sorted(present - set(ENTRY_FILES)):
        problems.append(f"{name}: unexpected file")
    for name in ENTRY_FILES:
        path = entry / name
        if name in present and (path.is_dir() != (name == "fixes") or path.is_symlink()):
            kind = "a directory" if name == "fixes" else "a regular file"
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

    cause_in = None
    if "cause.json" in present:
        if entry_format >= 3:
            data = load_object(entry / "cause.json", ("candidates",), problems, optional=("cause_in",))
        else:
            data = load_object(entry / "cause.json", ("cause_in", "same_cause_as"), problems)
        if data is not None:
            cause_in = data.get("cause_in", "sympy")  # format 3: absent means the cause is in SymPy
            if not nonempty_str(cause_in):
                problems.append("cause.json: cause_in must be a non-empty string")
                cause_in = None
            if entry_format >= 3:
                problems += candidate_problems(data["candidates"], issue)
            else:
                problems += same_cause_problems(data["same_cause_as"], issue, entry_format)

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

    if stage in ("cause", "fix") and verdict not in (None, "confirmed"):
        problems.append(f"stage {stage!r} applies only to confirmed entries, not {verdict!r}")
    if verdict is not None:
        required, allowed = expected_files(verdict, stage, cause_in)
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


def run_file_problems(path, issue, run_id):
    """run.json, which the publisher adds to an entry folder: the run line (a JSON object) of the run that
    wrote the entry, of this issue and, in an analysis folder (named by the run id), of that run."""
    if path.is_symlink() or not path.is_file():
        return [f"{RUN_FILE}: must be a regular file"]
    try:
        run = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, ValueError):
        return [f"{RUN_FILE}: is not valid JSON"]
    if not isinstance(run, dict):
        return [f"{RUN_FILE}: must be a JSON object"]
    problems = []
    if issue is not None and (type(run.get("issue")) is not int or run["issue"] != issue):
        problems.append(f"{RUN_FILE}: its issue must be {issue}")
    if run_id is not None and run.get("id") != run_id:
        problems.append(f"{RUN_FILE}: its id must be {run_id}, the folder's name")
    return problems


def expected_files(verdict, stage, cause_in):
    """Return (required, allowed) sets of entry file names."""
    if verdict == "already-fixed":
        return {"triage.json", "repro.py"}, {"triage.json", "repro.py"}
    if verdict != "confirmed":
        return {"triage.json"}, {"triage.json"}
    required = {"triage.json", "repro.py"}
    if stage != "triage":
        required |= {"report.md", "cause.json"}
    allowed = set(required)
    if stage in ("fix", "final"):
        allowed.add("fixes")
        if cause_in is None or cause_in == "sympy":
            required.add("fixes")
    return required, allowed


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def load_object(path, keys, problems, optional=()):
    """Parse a JSON object with exactly the given keys (and any of the optional ones); record problems, return
    it or None."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        problems.append(f"{path.name}: not valid JSON: {e}")
        return None
    if not isinstance(data, dict):
        problems.append(f"{path.name}: must be a JSON object")
        return None
    if not set(keys) <= set(data) <= set(keys) | set(optional):
        also = f", and optionally {', '.join(optional)}" if optional else ""
        problems.append(f"{path.name}: keys must be exactly {', '.join(keys)}{also}; found {', '.join(data) or 'none'}")
        return None
    return data


def candidate_problems(value, issue):
    """Problems with the candidates of a format 3 cause.json."""
    if not isinstance(value, list):
        return ["cause.json: candidates must be a list"]
    problems, seen = [], set()
    for i, item in enumerate(value):
        where = f"cause.json: candidates[{i}]"
        if not isinstance(item, dict) or set(item) != set(CANDIDATE_KEYS):
            problems.append(f"{where}: must be an object with exactly the keys {', '.join(CANDIDATE_KEYS)}")
            continue
        other, why = item["issue"], item["why"]
        if type(other) is not int or other <= 0:
            problems.append(f"{where}: issue must be a positive integer")
        elif other == issue:
            problems.append(f"{where}: issue is this entry's own issue")
        elif other in seen:
            problems.append(f"{where}: issue {other} is already a candidate")
        else:
            seen.add(other)
        if not nonempty_str(why) or len(why) > WHY_MAX or why.splitlines() != [why]:
            problems.append(f"{where}: why must be one line of 1 to {WHY_MAX} characters")
    return problems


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


def default_format(environ=None):
    """The default of --format: the environment variable ENTRY_FORMAT when it is set (one of FORMATS),
    otherwise the newest format. ValueError for any other value."""
    value = (os.environ if environ is None else environ).get("ENTRY_FORMAT")
    if value is None:
        return FORMATS[-1]
    if value.strip() not in {str(f) for f in FORMATS}:
        raise ValueError(f"ENTRY_FORMAT must be one of {', '.join(map(str, FORMATS))}, not {value!r}")
    return int(value)


def format_option(parser):
    """Add --format to parser, with default_format() as its default (a parser error when ENTRY_FORMAT is invalid)."""
    try:
        default = default_format()
    except ValueError as e:
        parser.error(str(e))
    parser.add_argument("--format", type=int, choices=FORMATS, default=default, dest="entry_format",
                        help="entry format version, from the run line of the entry (default: ENTRY_FORMAT "
                             f"from the environment when set, otherwise {FORMATS[-1]}; now {default})")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("entry_dir", metavar="ENTRY_DIR",
                        help="the entry folder, named by issue number (or by run id, in analyses/)")
    parser.add_argument("--stage", choices=STAGES, default="final",
                        help="which step's files to require (default: final)")
    format_option(parser)
    parser.add_argument("--sympy", metavar="PATH",
                        help="a SymPy checkout: also check that each fix applies to it (it is not changed)")
    args = parser.parse_args(argv)
    problems = lint(args.entry_dir, args.stage, args.sympy, args.entry_format)
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
