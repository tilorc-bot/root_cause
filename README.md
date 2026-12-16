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

    entries/<issue>/      one folder per triaged issue, named by its number
    runs.jsonl            one line per run that wrote an entry
    measurements.jsonl    the log of check results
    state.json            how far the re-run and cross-check jobs have got
    tools/                the tools below (Python 3.11+, standard library only;
                          the site renders reports with `markdown` when installed)
    tests/                tests of the tools (pytest)

An entry is never edited. An issue that is triaged again gets a new entry in
the same folder, written by a new run. The two tables only ever get new lines
at the end.

## Entry folder (format version 3)

| File | Written by | Content |
|---|---|---|
| `triage.json` | triage step | `{"verdict": ..., "reason": ...}`: one of the eight verdicts below, and why |
| `repro.py` | triage step | the checks (see "Script contract") |
| `report.md` | cause step | the cause, in prose |
| `cause.json` | cause step | `{"cause_in": ..., "candidates": [{"issue": <int>, "why": <str>}, ...]}` |
| `fixes/*.diff` | fix step | one file per fix |
| `links.json` | links step | `{"links": [item, ...]}`: what each candidate, and any other issue the step tested, turned out to be |
| `links/<N>.py` | links step | the checks written from issue N's own examples, one script per linked issue N |

`cause_in` is `"sympy"`, or the name of the package the cause is in.
`candidates` lists the issues that look like the same bug or the same cause,
each with one or two sentences on why. The list may be empty. A candidate is
a lead, found before any fix exists, not a judgement.

Each item of `links.json` has three required keys:

- `issue`: the other issue (not this entry's own);
- `relation`: one of the six below;
- `why`: one or two sentences, which a maintainer can check, on what was
  tried and what it showed.

Four optional keys describe the link: `part`, the part of the other issue
the item is about, in that issue's own terms (a non-empty string);
`own_part`, the part of this issue (one line, at most 200 characters:
exactly `the whole issue` when the link covers everything this issue
reports, a named part, or text beginning `not reported in this issue:` for a
failure found while testing); `quote`, the first words of the part copied
from the other issue (one line, at most 200 characters); and `comment`, the
id of the issue comment the part is in. `own_part` is not allowed for
`already-fixed`. The fifth optional key, `checks`, is described below. No
other keys are allowed.

| Relation | Meaning | What verification requires of the item's checks |
|---|---|---|
| `duplicate` | the two parts are the same bug: the same kind of input goes wrong in the same way | at least one fails on SymPy master |
| `same-cause` | the same code goes wrong for the same reason, but what is reported differs: another symptom, another kind of input, or a wider or narrower problem | at least one fails on master |
| `same-fix-only` | a fix for this issue also corrects the other one, but the causes differ | at least one fails on master and passes with one of this entry's fixes |
| `already-fixed` | the other issue's examples no longer fail on master | every one passes on master |
| `unrelated` | a candidate that testing ruled out | nothing |
| `not-checked` | a candidate that was not tested; `why` gives the reason | nothing |

Every candidate has at least one item; an item may also name an issue that
is not a candidate, and one issue may have several items. `duplicate` with
`own_part` `the whole issue` means that this issue could be closed as a
duplicate of the other.

`links/<N>.py` keeps the same script contract as `repro.py`. It is required
when an item for N is `duplicate`, `same-cause`, `same-fix-only` or
`already-fixed`, allowed when the items for N are `unrelated`, and not
allowed when every item for N is `not-checked`. `links/` holds nothing
else.

Which checks belong to which item: when issue N has one item that needs a
script, every check of `links/<N>.py` is that item's. When it has more than
one, each of those items has `checks`, a list of example names: a check
belongs to the item whose `checks` holds the words before the first colon
of the check's name (`example 4` for `example 4: pole inside erf`). An
`unrelated` item of such an issue may have `checks` too; otherwise `checks`
is not allowed. No example name is in two items of one issue, each one
names at least one check, and every check of the script other than a
control belongs to exactly one item. A control is a check named `control,
...`, or `example 4: control, ...` inside an example: it is expected to
pass, and it never counts for or against a relation; an item that needs a
script needs at least one check that is not a control.

A check that prints `BUG` on master, of any kind and so also `timeout`,
fails there; with a fix, only `OK` passes. When the results contradict a
relation, verification fails and names the item and its checks.

### Links added later

The links step can also run on its own, for an entry that is already
published in format 1, 2 or 3. That run writes only `links.json` and
`links/` and changes no other file of the entry. For a format 1 or 2
entry, the candidates are the issues in its `same_cause_as`. A later such
run replaces the links files of the one before. Its run line has
`base_run` (see "runs.jsonl").

### Earlier formats

Entries are never edited, so every format stays valid. An entry's format is
the `format` of the run that wrote it.

Format 2 has no `links.json` or `links/`, and its `cause.json` is
`{"cause_in": ..., "same_cause_as": [{"issue": <int>, "kind": <str>, "part": <str>}, ...]}`.
`same_cause_as` lists the other issues the model says share this cause,
each with its `kind` and the part of that issue in words. It is the model's
opinion, not a measurement. `kind` is `duplicate` or `same-cause`, with the
meanings of the relations above. A `duplicate` is a statement about the two
parts only: one item of a longer report, or one of several failures in an
issue, can be a `duplicate`. An item may also have three optional keys,
added on 16 December 2026: `quote` and `comment`, as in `links.json`, and
`own_part`, which says which part of this entry's issue the link is about
(one line, at most 200 characters: `the whole issue`, a named part, or text
beginning `not reported in this issue:` for a failure the model found
itself). No other keys are allowed. Format 2 entries published before that
date lack them, and stay valid.

Format 1 (every entry published before format 2) is the same as format 2
except that the items of `same_cause_as` have no `kind`, `quote`, `comment`
or `own_part`: exactly `issue` and `part`.

A fix is a patch that `git apply` accepts, optionally beginning with a
description. It changes text files inside the SymPy tree only. Its name is
`[a-z0-9][a-z0-9-]*.diff`. When there is more than one fix, one of them is
`combined.diff`: all of them together, resolved against each other.

The folder holds nothing else. Which files are present depends on the
verdict:

| Verdict | Meaning | Files |
|---|---|---|
| `not-a-bug-report` | a feature request, question, documentation issue or discussion | `triage.json` |
| `confirmed` | reproduces on master, and the expected behaviour is justified | all; `fixes/` may be missing when `cause_in` is not `"sympy"`, `links/` when no item needs a script |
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
the line and is not empty. A detail longer than 500 characters is kept as its
first 497 characters and `...` (it is not a contract violation). The exit status is 0 when every line is OK and 1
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
| `format` | the entry format version: `1` (items of `same_cause_as` without `kind`), `2` (with `kind`) or `3` (candidates and links) |
| `base_run` | only in the line of a run that added links to a published entry: the `id` of the run that wrote the rest of the entry |
| `steps` | an object with keys among `triage`, `cause`, `fix` and, in format 3, `links`, each `{"model", "effort", "prompt", "seconds", "tokens"}`; `seconds` is a number or null, `tokens` an object of counts or null; a run with `base_run` has only `links` |
| `codex` | version of the Codex CLI the model ran in |
| `image`, `python` | the container image digest and Python version, or null |
| `pipeline_commit`, `cache_commit` | commit of the code that ran the model and of the issue-tracker copy it could read, or null |
| `sympy_commit` | the SymPy commit the run worked on |
| `date` | `YYYY-MM-DD` |

Only `base_run` is optional. A run with `base_run` has `format` 3, and its
`base_run` is an earlier line for the same issue without `base_run`.

The entry's current run, which wrote the current `entries/<issue>/` except
for links added later, is the last line for that issue without `base_run`.
The current links were written by the last line whose `base_run` is the
current run, or, when there is none, by the current run itself if it is
format 3. A run whose `base_run` is no longer the current run (the issue
was analysed again) is stale: its links are no longer part of the entry.

## measurements.jsonl

One JSON object per line: `commit` (the SymPy commit measured), `date`, `job`
(`check` when the entry was published, `rerun` on a later SymPy, or
`cross-check` with another entry's fix), `check`, `run` (the run that wrote
the check), `result` (`ok` or `bug`) and, for `bug`, `kind` and `detail`. A
line measured with a fix applied also has `with_fix` (the fix's name) and
`fix_run` (the run that wrote the fix's entry).

A check of `repro.py` is named `<issue>/<name>`, and its `run` is the run
that wrote the entry. A check of `links/<N>.py` is named
`<issue>/links/<N>/<name>`, such as `31760/links/30319/example 4: pole
inside erf`, and its `run` is the run that wrote the links: the entry's own
run in format 3, or the run with `base_run`. Such a check is measured only
with its own entry's fixes, whose `fix_run` is the run that wrote them.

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

    python tools/lint.py entries/31760 [--stage triage|cause|fix|links|final] [--format 1|2|3]
                         [--base-format 1|2|3] [--sympy PATH]

Static checks of one entry folder: file names, JSON fields, verdicts, which
files the verdict needs, the fix files, the items of `links.json` and which
scripts in `links/` they need. It never runs a script. `--stage` requires
only the files written up to that step (`links` is format 3 only; `final`
is the published entry). `--format` is the entry format (default 3; for a
published entry, its run's format). For links added later, `--format` is 3
and `--base-format` the format of the base run, in which the other files
are checked. With `--sympy`, also checks that each fix applies to that
SymPy checkout (without changing it).

    python tools/run_checks.py entries/31760/repro.py --sympy PATH [--fix DIFF ...] [--timeout 120] [--json]

Runs the script against the SymPy tree at `PATH` (a git checkout or a plain
source tree), in an empty folder, killed after the timeout. With `--fix` it
applies the diffs to a throwaway copy of the tree and runs against that.
Prints each check, and the status: `ran`, `broken`, `hard-timeout` or
`fix-does-not-apply`. Exit status 0 when all checks are OK, 1 with a BUG, 2
otherwise.

    python tools/verify.py entries/31760 --sympy PATH --run RUN_ID [--format 1|2|3]
                           [--base-run RUN_ID --base-format 1|2|3] [--commit SHA] [--date YYYY-MM-DD]
                           [--job check] [--out FILE]

The whole check of one entry: lint; run the script, which must keep the
contract; `confirmed` needs a BUG and `already-fixed` none; each fix must
apply and the script must still run with it. In format 3, every script in
`links/` is run the same way, on the clean tree and with each fix, and each
item of `links.json` must be borne out by its checks (the relation table
above). For links added later, `--run` is the run that added them and
`--base-run` and `--base-format` name the run that wrote the rest; only the
scripts in `links/` are run then. Prints the problems, or the measurement
lines for the entry. It does not change `measurements.jsonl`.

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
adds `check` lines for that run, the results must match them. A pull request
that adds links to a published entry adds `links.json` and `links/` and a
run line with `base_run`, and no other run for that issue; `base_run` must
be the entry's current run, and no other file of the entry may change. Only
the scripts in `links/` are run then, at the `sympy_commit` of the run that
added them.

## After publishing

A publisher outside this repository adds each entry with a pull request
(the folder and its line in `runs.jsonl`), merged when CI is green, and then
appends the entry's `check` lines to `measurements.jsonl`. Three workflows
then work over the whole catalogue. They use no model and no secret.

- **rerun** (daily): when SymPy master has moved since the last re-run, or
  an entry or links were added, runs every `repro.py` and every script in
  the entries' current `links/` on master and appends the results that
  changed (job `rerun`), each for the run that wrote the script. A script
  that no longer completes records every check it had as `bug`, with kind
  `timeout` or `exception`.
- **cross-check** (when entries are added, and daily): tries each entry's
  fixes on every other entry's checks of `repro.py` (never on the checks of
  `links/`) on master and appends a line where a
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
re-run and cross-checked only once its own publication lines are in the log;
the scripts in `links/` are re-run once the publication lines of the run
that wrote them are.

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

- **The list** (the front page), like SymPy's issue tracker: every entry and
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
  tests, counts as related. A mark is outlined for Codex's judgement and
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
  sentence each (what Codex judged, what was measured, and whether Codex
  discussed and ruled out a link that a fix confirms); the assessment,
  tests, report, root cause, fixes, test results over time, and at the
  bottom, collapsed, how the analysis was produced.
- **Duplicates and related issues**: the issues that could be closed as
  duplicates; every match between parts of two issues, with how much of
  each issue it covers; the duplicate claims that the tests contradict;
  same or related root causes (Codex's judgement), same fix (measured), and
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

Runs the scripts (`repro.py` and those in `links/`) on the SymPy checkout at
PATH and prints the baseline lines (job `rerun`); with `--write`, appends
those the rules select.

    python tools/cross_check.py --sympy PATH --out DIR [--jobs J] [--budget-minutes 240]

Cross-checks the runs not yet in `state.json`, one at a time, and writes the
lines of each to `DIR/<NNN>-<run>.jsonl`. It changes nothing in the
catalogue.

    python tools/commit_log.py FILE --message TEXT [--rerun-commit SHA] [--cross-checked RUN_ID]

Appends the lines of FILE that the rules select, updates `state.json`,
commits and pushes to main, as described above.

    python tools/build_site.py --out DIR [--titles FILE]
    python tools/fetch_issues.py FILE

Builds the site; `--titles` is the tracker data that `fetch_issues.py`
(formerly `fetch_titles.py`, which still works) gets from the GitHub API
(with `GITHUB_TOKEN`) for the entries and the issues they name: title,
state, opening date, labels, comment count and linked pull requests. The
site builds without it, showing numbers only.

## Running the tools

To get a SymPy to run against:

    git clone https://github.com/sympy/sympy.git
    pip install mpmath

To run the tests: `python -m pytest`.
