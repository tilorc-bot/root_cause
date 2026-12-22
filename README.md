# root_cause

**The site: https://tilorc-bot.github.io/root_cause/**

A catalogue of triaged [SymPy](https://github.com/sympy/sympy) issues. Each
triaged issue gets a verdict. For a confirmed bug the entry also holds a
script of checks that shows the bug, a report on its cause, and fixes. Two
tables record who wrote each entry and which checks pass on which SymPy
commit, with and without each fix.

**Entries are written by an AI model and checked by scripts. No person
reviews them.** Read a report as a model's account, and a check result as a
measurement.

## Layout

    entries/<issue>/      one folder per triaged issue, named by its number: the
                          issue's default entry, a copy of one of its analyses
    analyses/<issue>/<run id>/
                          every analysis: the entry each run wrote, as it wrote it
    runs.jsonl            one line per run that wrote an entry
    measurements.jsonl    the log of check results
    state.json            how far the re-run and cross-check jobs have got
    suggestions.jsonl     issues that could probably be closed (see "Suggestions")
    suggestions/<date>/   the scripts and logs the suggestions were made with
    tools/                the tools below (Python 3.11+, standard library only;
                          the site renders reports with `markdown` when installed)
    tests/                tests of the tools (pytest)

An issue can have several analyses, side by side: each run that writes an
entry keeps it in `analyses/<issue>/<run id>/`, which is never changed or
deleted afterwards. `entries/<issue>/` is the issue's default entry, the one
the site and the jobs below read: a byte-for-byte copy of one of its
analyses, the one its `run.json` names (the issue's current run). Publishing
a new analysis makes it the default unless the publisher is told otherwise;
`tools/set_default.py` makes another analysis the default. An entry's files
are never edited, with one exception: `run.json` was added to every entry
folder on 21 December 2026, when `analyses/` was filled in from the
repository's history (see `tools/backfill_analyses.py`). The two tables
only ever get new lines at the end.

## Entry folder (format version 3)

| File | Written by | Content |
|---|---|---|
| `triage.json` | triage step | `{"verdict": ..., "reason": ...}`: one of the eight verdicts below, and why |
| `repro.py` | triage step | the checks (see "Script contract") |
| `report.md` | cause step | the cause, in prose |
| `cause.json` | cause step | `{"candidates": [{"issue": <int>, "why": <str>}, ...]}`, optionally with `"cause_in"` |
| `fixes/*.diff` | fix step | one file per fix |
| `run.json` | the publisher | the line of the run that wrote the entry, as in `runs.jsonl` (same keys and values) |

`candidates` lists the issues that look like the same bug or the same
cause, each with `why`: what makes the author think so, on one line of at
most 600 characters. The list may be empty. `issue` is a positive integer,
not this entry's own issue, and no issue is listed twice. No other keys are
allowed. A candidate is a lead, found before any fix exists, not a
judgement and not a measurement.

`cause_in` is optional: the name of the package the cause is in, or
`"sympy"`; when it is absent the cause is in SymPy.

### Earlier formats

An entry's files (other than `run.json`) are never edited, so every format
stays valid. An entry's format is the `format` of the run that wrote it, and
each analysis is checked in its own run's format. Analyses of different
formats live side by side without migration: nothing rewrites an old
entry, and a tool that reads across analyses normalises them when it reads
them (as the site's `claims_of` reads `same_cause_as` and `candidates`
alike). A converter is needed only if a future format cannot be read that
way. Formats 1 and 2 differ from format 3
only in `cause.json`, which is
`{"cause_in": ..., "same_cause_as": [{"issue": <int>, "kind": <str>, "part": <str>}, ...]}`
with `cause_in` required.

`same_cause_as` lists the other issues the model says share this cause,
each with its `kind` and the part of that issue in words. It is the model's
opinion, not a measurement. `kind` is one of:

- `duplicate`: the two linked parts are the same bug: the same kind of
  input goes wrong in the same way. It is a statement about the two parts
  only: one item of a longer report, or one of several failures in an
  issue, can be a `duplicate`. How much of each issue the link covers is
  said by `own_part` and `part`.
- `same-cause`: the same code goes wrong for the same reason, but what is
  reported differs: another symptom, another kind of input, or a wider or
  narrower problem.

An item may also have two optional keys, added to format 2 on 16 December
2026 so that a reader can find the part in a long issue: `quote`, the first
words of the part copied from the issue (one line, at most 200 characters),
and `comment`, the id of the issue comment the part is in. A third optional
key, `own_part`, added later the same day, says which part of this entry's
issue the link is about (one line, at most 200 characters): `the whole
issue`, a named part, or text beginning `not reported in this issue:` for a
failure the model found itself; a reader takes `kind: duplicate` together
with `own_part: the whole issue` to mean that the issue could be closed as a
duplicate. No other keys are allowed. Format 2 entries published before
these dates lack them, and stay valid.

Format 1 (every entry published before format 2) is the same as format 2
except that the items of `same_cause_as` have no `kind`, `quote`, `comment`
or `own_part`: exactly `issue` and `part`.

A fix is a patch that `git apply` accepts, optionally beginning with a
description. It changes text files inside the SymPy tree only. Its name is
`[a-z0-9][a-z0-9-]*.diff`. When there is more than one fix, one of them is
`combined.diff`: all of them together, resolved against each other.

`run.json` is allowed in an entry of any format and at every step, and is
required only in the catalogue: the `run.json` of `analyses/<issue>/<run
id>/` is the line with that id, and the `run.json` of `entries/<issue>/` is
the line of the run whose analysis it is a copy of. The model that writes
the entry neither writes nor sees it.

The folder holds nothing else. Which files are present depends on the
verdict:

| Verdict | Meaning | Files |
|---|---|---|
| `not-a-bug-report` | a feature request, question, documentation issue or discussion | `triage.json` |
| `confirmed` | reproduces on master, and the expected behaviour is justified | all; `fixes/` may be missing when `cause_in` names another package |
| `already-fixed` | fails on the version reported but passes on master | `triage.json`, `repro.py` |
| `cannot-reproduce` | runs correctly in a clean environment, or the report does not give enough to try | `triage.json` |
| `user-error` | Python or SymPy was misused | `triage.json` |
| `expected-behaviour` | the result is correct, or is a documented limitation | `triage.json` |
| `missing-feature` | the complaint is that something is not implemented | `triage.json` |
| `unclear` | the right behaviour is not defined anywhere; a maintainer has to decide | `triage.json` |

## Suggestions

`suggestions.jsonl` lists open SymPy issues, or groups of issues, that could
probably be closed, with the reason; the site's front page shows them. They
come from a separate reading step, not from the entries directly: one model
(Codex) reads across the whole catalogue, runs the issues' examples and
proposes records; a second, different model (Claude Opus) checks each record
independently by rerunning the examples. That process adds the records here
with a pull request, and the scripts and logs both models wrote go to
`suggestions/<date>/` (model-written evidence: published, never run by any tool
or workflow here). No person reviews them.

One JSON object per line:

| Field | Content |
|---|---|
| `id` | a positive integer, unique |
| `action` | `duplicate`, `fixed` or `not-a-bug` |
| `close` | the issues suggested for closing |
| `keep` | for `duplicate` only, and required there: the issue to keep open, not in `close` |
| `status` | `agreed` (both models agree on these closures), `disputed` (the first suggested it, the second did not agree) or `unchecked` (no second check yet) |
| `summary` | one to three sentences for the list |
| `before_closing` | optional: what a maintainer should do or know first |
| `found` | the first model's record: `by`, `date`, `suggested` (what it first proposed: `close`, and `keep`), `reason`, `evidence`, `doubts` |
| `checked` | the second model's check, absent when unchecked: `by`, `date`, `verdict` (`agree`, `agree-in-part`, `disagree`), `note`, `keep_open` (a list of `{"issue", "why"}`), `already_known` (true when the tracker already says so) |

Where the second model agrees only in part, `close` and `keep` hold what both
agree on and `found.suggested` what the first model proposed: `close` and
`keep_open` together are exactly the issues the first model proposed to
close, and `keep` may differ from the one it proposed. Otherwise `close` and
`keep` are what the first model proposed, and `keep_open` names only issues
it proposed to close. An issue is in at most one `close` list among agreed
records, and is not the `keep` of one agreed record and in the `close` of
another. Dates are calendar dates (`YYYY-MM-DD`).
`python tools/check_suggestions.py` checks the file (CI runs it). The site
also leaves out a record that names a pull request as an issue (the tracker
data tells which numbers are pull requests).

## Script contract

A check is one comparison with a label. `repro.py` prints exactly one line
per check on stdout, and nothing else:

    OK [name]
    BUG [name] kind: detail

`kind` is `wrong-result`, `exception` or `timeout`; `detail` is the rest of
the line and is not empty. A detail longer than 500 characters is kept as its
first 497 characters and `...` (it is not a contract violation). The exit status is 0 when every line is OK and 1
when at least one is BUG; anything else means the script is broken. A name
has 1 to 60 characters, no `]`, `/` or newline, and is unique in the script.
There is at least one check.

Two conventions for names let the site group and tag checks. A check that
belongs to one example or claim of the issue may begin with it, followed by
a colon, as in `example 4: pole inside erf`; every check of that example
uses the same words before the colon, and the site groups checks by them.
A control, a check that the author expects to pass and that shows where the
problem stops, begins with the word `control` and a comma, after the example
if there is one: `control, integral split at the pole` or `example 4:
control, split at the pole`. A colon is used only after an example, since
the part of a name before its first colon is read as the example.

Elsewhere a check is named `<issue>/<name>`, such as `31760/Gaussian`, and a
fix `<issue>/<file>`, such as `31760/combined.diff`.

## runs.jsonl

One JSON object per line:

| Field | Content |
|---|---|
| `id` | `<issue>-<YYYYMMDD>-<HHMMSS>`, the issue and the start time |
| `issue` | the issue whose entry the run wrote |
| `format` | the entry format version: `1` (items of `same_cause_as` without `kind`), `2` (with `kind`) or `3` (`candidates`) |
| `steps` | an object with keys among `triage`, `cause`, `fix`, each `{"model", "effort", "prompt", "seconds", "tokens"}`; `seconds` is a number or null, `tokens` an object of counts or null |
| `engine` | optional: the tool the model ran in, `codex` (Codex CLI) or `claude` (Claude Code); absent means `codex` |
| `codex` | version of the tool the model ran in, whatever the engine: for a Codex run the Codex CLI's version, for a Claude run Claude Code's (`claude --version`) |
| `image`, `python` | the container image digest and Python version, or null |
| `pipeline_commit`, `cache_commit` | commit of the code that ran the model and of the issue-tracker copy it could read, or null |
| `sympy_commit` | the SymPy commit the run worked on |
| `date` | `YYYY-MM-DD` |

The run that wrote the current `entries/<issue>/` is the one its `run.json`
names, which need not be the last line for the issue (before `run.json`, it
was the last line). Every line has its folder `analyses/<issue>/<id>/`. The field
`engine` was added on 21 December 2026 without a new format version: lines
before it have no `engine` and are Codex runs.

## measurements.jsonl

One JSON object per line: `commit` (the SymPy commit measured), `date`, `job`
(`check` when the entry was published, `rerun` on a later SymPy, or
`cross-check` with another entry's fix), `check`, `run` (the run that wrote
the check's entry), `result` (`ok` or `bug`) and, for `bug`, `kind` and
`detail`. A line measured with a fix applied also has `with_fix` (the fix's
name) and `fix_run` (the run that wrote the fix's entry): for a `check`
line its own run, for a `cross-check` line another run.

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

    python tools/lint.py entries/31760 [--stage triage|cause|fix|final] [--format 1|2|3] [--sympy PATH]

Static checks of one entry folder (`entries/<issue>/`, or an analysis
folder, named by its run id): file names, JSON fields, verdicts, which
files the verdict needs, the fix files, and that a `run.json`, when there is
one, is a JSON object of this issue (and of this run, in an analysis folder). It never runs `repro.py`. `--stage`
requires only the files written up to that step. `--format` is the entry
format (for a published entry, its run's format); without it, lint takes
the environment variable `ENTRY_FORMAT` when it is set (it must be 1, 2 or
3), otherwise the newest format, 3. `verify.py` has the same default. With `--sympy`,
also checks that each fix applies to that SymPy checkout (without changing
it).

    python tools/run_checks.py entries/31760/repro.py --sympy PATH [--fix DIFF ...] [--timeout 120] [--json]

Runs the script against the SymPy tree at `PATH` (a git checkout or a plain
source tree), in an empty folder, killed after the timeout. With `--fix` it
applies the diffs to a throwaway copy of the tree and runs against that.
Prints each check, and the status: `ran`, `broken`, `hard-timeout` or
`fix-does-not-apply`. Exit status 0 when all checks are OK, 1 with a BUG, 2
otherwise.

    python tools/verify.py entries/31760 --sympy PATH --run RUN_ID [--format 1|2|3] [--commit SHA] [--date YYYY-MM-DD] [--job check] [--out FILE]

The whole check of one entry: lint; run the script, which must keep the
contract; `confirmed` needs a BUG and `already-fixed` none; each fix must
apply and the script must still run with it. When the folder has a
`run.json`, it must name `RUN_ID`. Prints the problems, or the
measurement lines for the entry. It does not change `measurements.jsonl`.

    python tools/tables.py validate
    python tools/tables.py append runs|measurements FILE

Checks both tables and their links to `entries/` and `analyses/`, or
appends lines (for measurements, only those the rules above select).
`validate` checks the whole catalogue: every run has its analysis folder
and every analysis folder its run; each analysis folder's `run.json` is its
run's line, and the folder passes `lint.py` in that run's format; each
`entries/<issue>/` has a `run.json` naming a run of the issue and is
identical, byte for byte, to that run's analysis folder, `run.json`
included; no entry or analysis folder is, or holds, a symbolic link. CI
runs it on every pull request and every push to main.

    python tools/set_default.py ISSUE RUN_ID

Makes another analysis the issue's default: replaces `entries/<issue>/`
with a copy of `analyses/<issue>/<run id>/`. Nothing else changes.

**Known gaps**, when a default is switched to an analysis other than the
latest: if the switch happens while a cross-check is running, some pairs of
issues can be recorded as cross-checked without having been, and are then
never checked. Switching back to an analysis with many fixes can take more
time than one cross-check run has, which holds up the cross-checks after
it. The re-run notices a new default, but one made while a re-run is
running waits until SymPy master moves or the catalogue changes again. And
an issue's page does not say which analysis of another issue a fix in its
test results came from.

    python tools/backfill_analyses.py [--check]

Fills in `analyses/` from the repository's history: for each line of
`runs.jsonl`, the commit on main that appended it (each publication was one
squash-merged pull request that appended the line and added or replaced
`entries/<issue>/`), and the entry as that commit left it (or, for a run
published with its analysis folder, that folder), with `run.json` added; it
also adds `run.json` to an `entries/<issue>/` without one. It reports a run
it cannot recover instead of writing anything for it. With `--check` it
writes nothing and compares every analysis folder with what it recovers.

    python tools/check_pr.py --base origin/main

What CI runs for a pull request that adds analyses or changes default
entries. A pull request that adds an analysis adds its run's line in
`runs.jsonl` and its analysis folder (with `run.json`), and usually makes it
the default by copying it to `entries/<issue>/`; the measurement lines may
come with it or be appended later. One that only makes an existing analysis
the default (`set_default.py`) adds no line. No pull request may change or
delete anything in an existing analysis folder, nor add to one, and it may
add only the analysis folders of the runs it adds. For each added analysis,
SymPy is checked out at its run's `sympy_commit` and `verify.py` checks the
analysis, which must pass. When the pull request also adds `check` lines
for that run, the results must match them. A new default that is a copy of
an analysis already in the catalogue is not measured again.

## After publishing

A publisher outside this repository adds each analysis with a pull request
(its analysis folder, its line in `runs.jsonl` and, normally, the same
folder as the new default entry), merged when CI is green, and then
appends the entry's `check` lines to `measurements.jsonl`. Three workflows
then work over the whole catalogue. They use no model and no secret.

- **rerun** (daily): when SymPy master has moved since the last re-run, or
  an analysis was added or made the default, runs every `repro.py` on
  master and appends the results that changed (job `rerun`). A script that no longer completes records every
  check it had as `bug`, with kind `timeout` or `exception`.
- **cross-check** (when entries are added, and daily): tries each entry's
  fixes on every other entry's checks on master and appends a line where a
  fix changes a check's result (job `cross-check`, with `with_fix` and
  `fix_run`). A time-out can come from a busy machine rather than the code,
  so it is not taken for a result: a script that times out runs again
  alone and that result counts (in both jobs); a check that times out with
  a fix but not without it runs again alone after the other fixes, and is
  not recorded if it times out again (nor shown by the site as an effect
  of the fix); and a check whose baseline times out although the log says
  it does not is left out of that job. `state.json` lists the runs already
  cross-checked against each other, so a job that stops at its time
  budget, or is cancelled, is continued by the next.
- **site**: builds the site below and deploys it to GitHub Pages, on every
  push to main, at the end of the two jobs above, and every six hours, so
  that the issues' states, titles and labels (fetched at each build) stay
  fresh; the footer says when they were fetched.

Both jobs first check that SymPy imports from the tree they measure, and
stop without writing anything when it does not. An entry with a script is
re-run and cross-checked only once its own publication lines are in the log.

The scripts and fixes are untrusted code: they run in a job whose token can
only read and is never in their environment. A separate job takes the
measured lines as data and appends them. The two jobs that write to
`measurements.jsonl` never run at the same time.

Every writer of `measurements.jsonl`, the publisher included, appends with
`tools/commit_log.py`: pull (fast-forward only), select the lines to append
against the file as it then is, commit, push; when the push is rejected,
reset to the remote and start again. It never merges or rebases.

The site is derived from the entries and the two tables when it is built.
Its pages use the words a SymPy maintainer uses on the tracker (issue,
test, fix, assessment, analysed); the catalogue's own terms are explained
on its About page.

- **The front page**: the suggestions above that both models agreed on and
  whose issues are still open (by the tracker data fetched at build time),
  under Duplicates, No longer goes wrong and Not a bug; then those the second
  model did not agree with, and the suggested issues now closed. Plain HTML,
  no script needed. Old addresses of the list (`index.html?q=...`,
  `index.html#N`) go on to `issues.html`.
- **All analysed issues** (`issues.html`), like SymPy's issue tracker: every entry and
  every issue an entry names, two lines per issue (or one, in the compact
  view). It opens on the **likely duplicates**: issues that could be closed
  as a duplicate because a `duplicate` link covers the whole issue (the
  issue's own analysis gives `own_part` "the whole issue", or another
  analysis names it with the part "the whole issue") and the tests do not
  contradict it (every test of one of the two issues passing on master while
  a test of the other fails), those confirmed by a fix first, then newest,
  each with a line saying its link. Matches against reports that list many
  separate defects (`long_reports.txt`) are left out of that view, with a
  control to show them. With no such issue the list
  opens on all issues (the "All issues" tab, `show:issues`, newest first).
  Left of each title, in fixed slots: the open/closed state, a mark for a
  bug that still reproduces on master (a check) or no longer does (an X),
  the duplicate mark (two squares) and the related mark (two chain links).
  A `duplicate` link that covers only a part of the issue, does not say
  how much (every analysis before `own_part`), or is contradicted by the
  tests, counts as related. A mark is outlined for an analysis's judgement and
  filled when a fix of one issue makes the other's failing tests pass (all
  of them, or all of one example); for a contradicted link that measures
  the fix, not the judgement. Columns
  give the number of linked issues, the tests the fix makes pass, linked
  pull requests and comments. Feature requests and questions are hidden
  unless asked for. Search qualifiers (the "?" button lists them) include
  `type:`, `duplicate:`, `related:`, `longreport:`, `claim:`, `samefix:`,
  `shares:`, `links:`, `cites:`, `fix:`, `tests:`, `fails:`, `module:` (the
  modules the fixes change), `label:`,
  `has:pr`, `no:pr`, `state:`, `show:issues`, `show:all` and `sort:`; the
  old names (`verdict:`, `area:`, `symptom:`, `status:`, `names:`,
  `is:all`) still work. The query is kept in the address. On a wide screen
  (1001 px and wider) selecting a row shows the issue beside the list; on a
  narrower one it opens the issue's page. Without JavaScript it is a plain
  table of the likely duplicates, then of all issues.
- **The fixes list** (`fixes.html`), built like the issues list: every fix,
  with its first line, files, size, how many of its own issue's failing
  tests it makes pass, and a filled chip when it also makes another issue's
  failing tests pass. Search covers the issue number and title, the fix's
  name, first line and paths, and, once fetched from `fixes-diffs.json`,
  the description and the patch's added and removed lines; qualifiers `file:`,
  `module:`, `issue:`, `passes:`, `also:`, `touches:`, `combined:`,
  `overlap:` and `sort:`.
- **One page per fix** (`fix-<issue>-<name>.html`): its description, what
  it does to its own issue's tests and to other issues', how to apply it,
  and the patch file by file with line numbers.
- **One page per issue**: its duplicates and related issues, one plain
  sentence each (what the analysis that made the link judged, naming the
  tool that made it, what was measured, and whether the analyses discussed
  and ruled out a link that a fix confirms); the assessment,
  tests, report, root cause, fixes, test results over time, and at the
  bottom, collapsed, how the default analysis was produced (by which tool
  and model), with a list of the issue's other analyses (date, model,
  reasoning level, tool), each linking to its folder in `analyses/` on
  GitHub; the other analyses are not shown on the site.
- **Duplicates and related issues**: the issues that could be closed as
  duplicates; every match between parts of two issues, with how much of
  each issue it covers; the duplicate claims that the tests contradict;
  same or related root causes (the analyses' judgement), same fix (measured), and
  issues listed in more than one analysis. Links are never chained into
  groups, since a listed issue may report several unrelated bugs.
- **About**: what the site is and how the analyses are made.

The rules a change to the site must keep (words, marks, links, safety,
tests) are in [tools/site/CONVENTIONS.md](tools/site/CONVENTIONS.md).

Tests named after their example (`example 4: pole inside erf`) are grouped
per example, and a fix that makes all failing tests of one example of another
issue pass counts as a same fix for that example.

The one-line cause is the start of the report's first paragraph; the module
is the SymPy subpackages the entry's fixes change (not counting tests). The
page's code is `tools/site/app.js` (tested with `node --test
tests/app.test.js`) and `tools/site/style.css`.

The tools:

    python tools/rerun.py --sympy PATH [--entries N ...] [--jobs J] [--write]

Runs the scripts on the SymPy checkout at PATH and prints the baseline lines
(job `rerun`); with `--write`, appends those the rules select.

    python tools/cross_check.py --sympy PATH --out DIR [--jobs J] [--budget-minutes 240]

Cross-checks the runs not yet in `state.json`, one at a time, and writes the
lines of each to `DIR/<NNN>-<run>.jsonl`. It changes nothing in the
catalogue.

    python tools/commit_log.py FILE --message TEXT [--rerun-commit SHA] [--cross-checked RUN_ID]

Appends the lines of FILE that the rules select, updates `state.json`,
commits and pushes to main, as described above.

    python tools/build_site.py --out DIR [--titles FILE]
    python tools/fetch_issues.py FILE
    python tools/check_suggestions.py [FILE]

Builds the site; `--titles` is the tracker data that `fetch_issues.py`
(formerly `fetch_titles.py`, which still works) gets from the GitHub API
(with `GITHUB_TOKEN`) for the entries, the issues they name and the issues
in `suggestions.jsonl`: title, state (and when and why it was closed),
opening date, labels, comment count and linked pull requests. The site builds
without it, showing numbers only. `check_suggestions.py` checks
`suggestions.jsonl` (see "Suggestions").

## Running the tools

To get a SymPy to run against:

    git clone https://github.com/sympy/sympy.git
    pip install mpmath

To run the tests: `python -m pytest`.
