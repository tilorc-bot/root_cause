# root_cause

A catalogue of triaged [SymPy](https://github.com/sympy/sympy) issues. Each
triaged issue gets a verdict. For a confirmed bug the entry also holds a
script of checks that shows the bug, a report on its cause, and fixes. Two
tables record who wrote each entry and which checks pass on which SymPy
commit, with and without each fix.

**Entries are written by an AI model and checked by scripts. No person
reviews them.** Read a report as a model's account, and a check result as a
measurement.

## Layout

    entries/<issue>/      one folder per triaged issue, named by its number
    runs.jsonl            one line per run that wrote an entry
    measurements.jsonl    the log of check results
    tools/                the checks below (Python 3.11+, standard library only)
    tests/                tests of the tools (pytest)

An entry is never edited. An issue that is triaged again gets a new entry in
the same folder, written by a new run. The two tables only ever get new lines
at the end.

## Entry folder (format version 1)

| File | Written by | Content |
|---|---|---|
| `triage.json` | triage step | `{"verdict": ..., "reason": ...}`: one of the eight verdicts below, and why |
| `repro.py` | triage step | the checks (see "Script contract") |
| `report.md` | cause step | the cause, in prose |
| `cause.json` | cause step | `{"cause_in": ..., "same_cause_as": [{"issue": <int>, "part": <str>}, ...]}` |
| `fixes/*.diff` | fix step | one file per fix |

`cause_in` is `"sympy"`, or the name of the package the cause is in.
`same_cause_as` lists the other issues the model says share this cause, each
with the part of that issue in words. It is the model's opinion, not a
measurement.

A fix is a patch that `git apply` accepts, optionally beginning with a
description. It changes text files inside the SymPy tree only. Its name is
`[a-z0-9][a-z0-9-]*.diff`. When there is more than one fix, one of them is
`combined.diff`: all of them together, resolved against each other.

The folder holds nothing else. Which files are present depends on the
verdict:

| Verdict | Meaning | Files |
|---|---|---|
| `not-a-bug-report` | a feature request, question, documentation issue or discussion | `triage.json` |
| `confirmed` | reproduces on master, and the expected behaviour is justified | all; `fixes/` may be missing when `cause_in` is not `"sympy"` |
| `already-fixed` | fails on the version reported but passes on master | `triage.json`, `repro.py` |
| `cannot-reproduce` | runs correctly in a clean environment, or the report does not give enough to try | `triage.json` |
| `user-error` | Python or SymPy was misused | `triage.json` |
| `expected-behaviour` | the result is correct, or is a documented limitation | `triage.json` |
| `missing-feature` | the complaint is that something is not implemented | `triage.json` |
| `unclear` | the right behaviour is not defined anywhere; a maintainer has to decide | `triage.json` |

## Script contract

A check is one comparison with a label. `repro.py` prints exactly one line
per check on stdout, and nothing else:

    OK [name]
    BUG [name] kind: detail

`kind` is `wrong-result`, `exception` or `timeout`; `detail` is the rest of
the line and is not empty. The exit status is 0 when every line is OK and 1
when at least one is BUG; anything else means the script is broken. A name
has 1 to 60 characters, no `]`, `/` or newline, and is unique in the script.
There is at least one check.

Elsewhere a check is named `<issue>/<name>`, such as `31760/Gaussian`, and a
fix `<issue>/<file>`, such as `31760/combined.diff`.

## runs.jsonl

One JSON object per line:

| Field | Content |
|---|---|
| `id` | `<issue>-<YYYYMMDD>-<HHMMSS>`, the issue and the start time |
| `issue` | the issue whose entry the run wrote |
| `format` | `1`, the entry format version |
| `steps` | an object with keys among `triage`, `cause`, `fix`, each `{"model", "effort", "prompt", "seconds", "tokens"}`; `seconds` is a number or null, `tokens` an object of counts or null |
| `codex` | version of the Codex CLI the model ran in |
| `image`, `python` | the container image digest and Python version, or null |
| `pipeline_commit`, `cache_commit` | commit of the code that ran the model and of the issue-tracker copy it could read, or null |
| `sympy_commit` | the SymPy commit the run worked on |
| `date` | `YYYY-MM-DD` |

The run that wrote the current `entries/<issue>/` is the last line for that
issue.

## measurements.jsonl

One JSON object per line: `commit` (the SymPy commit measured), `date`, `job`
(`check` when the entry was published, `rerun` on a later SymPy, or
`cross-check` with another entry's fix), `check`, `run` (the run that wrote
the check's entry), `result` (`ok` or `bug`) and, for `bug`, `kind` and
`detail`. A line measured with a fix applied also has `with_fix` (the fix's
name) and `fix_run` (the run that wrote the fix's entry).

A line is added only when something changed:

- a baseline line (without `with_fix`) when its result and kind differ from
  the last baseline line for the same check and run, or there is none;
- a line with a fix when its result and kind differ from the check's baseline
  on the same commit, and the same line is not already the last one recorded
  for that check, run, fix and fix run.

So the current status of a check is its last baseline line, and a fix line
says what that fix changes.

## Tools

Each tool is a script with `--help`, and a module that can be imported.
`lint.py` and `run_checks.py` are self-contained and work when copied alone.

    python tools/lint.py entries/31760 [--stage triage|cause|fix|final] [--sympy PATH]

Static checks of one entry folder: file names, JSON fields, verdicts, which
files the verdict needs, the fix files. It never runs `repro.py`. `--stage`
requires only the files written up to that step. With `--sympy`, also checks
that each fix applies to that SymPy checkout (without changing it).

    python tools/run_checks.py entries/31760/repro.py --sympy PATH [--fix DIFF ...] [--timeout 120] [--json]

Runs the script against the SymPy tree at `PATH` (a git checkout or a plain
source tree), in an empty folder, killed after the timeout. With `--fix` it
applies the diffs to a throwaway copy of the tree and runs against that.
Prints each check, and the status: `ran`, `broken`, `hard-timeout` or
`fix-does-not-apply`. Exit status 0 when all checks are OK, 1 with a BUG, 2
otherwise.

    python tools/verify.py entries/31760 --sympy PATH --run RUN_ID [--commit SHA] [--date YYYY-MM-DD] [--job check] [--out FILE]

The whole check of one entry: lint; run the script, which must keep the
contract; `confirmed` needs a BUG and `already-fixed` none; each fix must
apply and the script must still run with it. Prints the problems, or the
measurement lines for the entry. It does not change `measurements.jsonl`.

    python tools/tables.py validate
    python tools/tables.py append runs|measurements FILE

Checks both tables and their links to `entries/`, or appends lines (for
measurements, only those the rules above select).

    python tools/check_pr.py --base origin/main

What CI runs for a pull request that adds or replaces entries. Such a pull
request adds the entry folder and its run's line in `runs.jsonl`; the
entry's measurement lines may come with it or be appended later. For each
changed entry, SymPy is checked out at its run's `sympy_commit` and
`verify.py` checks the entry, which must pass. When the pull request also
adds `check` lines for that run, the results must match them.

To get a SymPy to run against:

    git clone https://github.com/sympy/sympy.git
    pip install mpmath

To run the tests: `python -m pytest`.
