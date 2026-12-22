# Site conventions

How the catalogue's static site is built and the rules a change to it must keep.
Read this before changing `tools/build_site.py` or anything in `tools/site/`.

## Purpose and reader

The reader is a SymPy maintainer looking at the issue tracker. The site
shows one thing first, on its front page (`index.html`): **the open issues,
or groups of issues, that could probably be closed**, with the reason. They
are the agreed records of `suggestions.jsonl` (see the repository's README):

- One model (Codex) read across the whole catalogue, ran the issues'
  examples and proposed the records; a second, different model (Claude Opus)
  checked each one independently by rerunning the examples. A record is
  shown as a suggestion only where the second agrees (`status: agreed`).
- The page is plain HTML: a short account of how the list is made and how
  far to trust it, a count, then the suggestions. It has no marks, tabs,
  filters or search, and needs no JavaScript.

Everything else on the site is supporting evidence. The list of all
analysed issues (`issues.html`) answers three questions about them:

1. **Which issues are duplicates?** An issue that could be closed as a
   duplicate of another carries the duplicate mark, and the list opens on
   those issues.
2. **Which issues may need no fix?** Bugs that no longer reproduce on
   SymPy master, and reports judged not to be bugs (usage error, works as
   intended, could not reproduce). Reports that need a maintainer's decision
   are shown too: they still need that decision.
3. **Which bugs have a fix that works?** For each fix, how many of the
   issue's failing tests it makes pass, and which other issues' tests it
   also makes pass.

Where the text comes from:

- **Codex** or **Claude Code** (AI coding agents; the run line's `engine`,
  absent for Codex) writes each analysis: assessments and their reasons,
  reports, root causes, the links between issues with their parts, tests
  and fixes.
- **Two models** write the suggestions (`suggestions.jsonl`): the first
  model's reason, evidence and doubts, the second model's note and the issues
  it kept open, and each record's summary and note before closing. Their
  scripts and logs are in `suggestions/<date>/`.
- **Scripts** run the tests and record the measurements, and
  `build_site.py` writes everything else on the pages: the sentences, the
  counts, the marks and the apply command.
- **GitHub** supplies titles, states, labels, comment counts and linked pull
  requests (the tracker data).

Nothing is reviewed by a person. Every page says so in its footer
("Unofficial. Written by an AI model and checked by scripts; not reviewed
by a person."; on the front page "Suggested and checked by AI models"), and
the two lists also in their header. The site is not
part of the SymPy project.

It names and links only public things: SymPy's tracker, issues, pull
requests and commits, the public repository, and the links that a report
contains. It never names private infrastructure (machines, accounts, local
paths, work that is not public). Links are followed only when the reader
clicks them; the pages themselves load nothing from elsewhere (see Safety).

## Files

- `tools/build_site.py` builds every page. It has two classes:
  - `Catalogue` reads the data and derives everything: rows, marks, links,
    sentences that are shared between the pages and the list.
  - `Site` writes the pages.

  The pages it writes:
  - `index.html`: the front page, the suggestions (`Site.front_page`, from
    `Catalogue.front`). Its head has a few lines of script (`REDIRECT`): an
    old address of the list, `index.html?q=...` or `index.html#<digits>`,
    goes on to `issues.html` with the same query and fragment. Without
    JavaScript the front page is shown.
  - `issues.html`: "All analysed issues", the issues list (`issues_list`;
    until December 2026 the front page). Its header links to the summary
    page.
  - `fixes.html`: the fixes list. Its search text is in `fixes-diffs.json`.
  - `<issue>.html`: one page per analysed issue.
  - `fix-<issue>-<name>.html`: one page per fix.
  - `shared-causes.html`: "Duplicates and related issues", reached from
    `issues.html`.
  - `about.html`, with a section on how the suggestions are made.
  - Short stubs for old addresses: `closable.html` and `now-passing.html`
    point to a search on `issues.html`, `cross-fixes.html` to the summary
    page.

  The navigation on every page: Suggestions (`index.html`), All analysed
  issues, Fixes, About, Repository. A link that expects the list goes to
  `issues.html`, never to `index.html` or `./`.

  It also copies `app.js` and `style.css` into the output.
- `tools/site/app.js`: the list pages' JavaScript, plain and without
  dependencies.
  - Query parsing and filtering, specified per list (`ISSUES`, `FIXES`):
    `parseQuery`, `serialize`, `matches`, `filterRows`, `toggle`, `same`.
  - Row rendering: `rowHTML`, `fixRowHTML`, `namedOnlyHTML` for the pane
    of an issue without an analysis.
  - `start(cfg)`, the list UI, configured by `issuesList()` or
    `fixesList()`.

  The pure functions are exported for the node tests.
- `tools/site/style.css`: one stylesheet, with GitHub's light and dark
  colours as CSS variables. These variables are changed in one place:
  - `--mark-gone`: the X;
  - `--mark-link`: the duplicate and related marks.
- `tools/diffs.py` parses fixes. It splits a fix into its description and
  the patch, reads the changed files and lines, finds the modules, and
  renders the patch file by file for the fix pages.
  - A fix's paths are the old and the new path of every file (both, for a
    renamed file).
  - Its modules are the SymPy subpackages of those paths under `sympy/`
    (`sympy` for a file directly in it), leaving out files in a `tests`
    folder. An issue's modules (`module:` on the issues list) are those of
    all its fixes: they come from the patches, not from the tracker.
  - A test file (`touches:tests`) is a file in a `tests` folder or named
    `test_*`.
- `tools/check_suggestions.py [FILE]` checks `suggestions.jsonl` (each
  line, ids unique, `keep` not in `close`, `close`, `keep` and `keep_open`
  consistent with what the first model suggested, an issue in at most one
  `close` list among agreed records and never in one while it is the `keep`
  of another, calendar dates, no unpaired surrogates in the texts); CI runs
  it. `build_site.py` reads the file with its `load`, which leaves out a
  record with a problem of its own, so the site still builds. It also leaves
  out a record that names a pull request where it means an issue (in
  `close`, `keep`, `found.suggested` or `keep_open`), which only the tracker
  data can tell, and prints which record and field to stderr.
- `suggestions/<date>/`: the scripts and logs the two models wrote. They are
  published as evidence and linked from the front page; nothing here runs
  them (`pytest.ini` limits pytest to `tests/`).
- `tools/fetch_issues.py OUT` fetches the tracker data from the GitHub
  GraphQL API, about 100 numbers per request. It covers the issues with an
  analysis, the issues their `cause.json` names, the numbers their
  reasons cite, and every issue `suggestions.jsonl` names (to close, to
  keep, first suggested, or kept open). For each it records title, state,
  when it was closed and why (the tracker's state reason: `completed`,
  `not_planned`, `duplicate`), opening date, labels (the
  first 30), comment count, the pull requests that close the issue (the
  first 30, open or closed), and whether the number is an issue or a pull
  request. It also records `"fetched"` (UTC), but only when the
  API returned data. Any token that can read public data works:
  `GITHUB_TOKEN=... python tools/fetch_issues.py OUT`.
- `long_reports.txt` (repository root): SymPy issues that collect many
  separate defects, one number per line, `#` comments allowed. It is used
  only to leave matches against these reports out of the default view. It
  is kept by hand.
- Workflows:
  - `.github/workflows/site.yml` fetches the tracker data, builds the site
    and deploys it to GitHub Pages. It runs:
    - on a push to `main`;
    - by hand;
    - when called at the end of `rerun.yml` and `cross-check.yml` (their
      pushes do not start other workflows);
    - every six hours (`23 */6 * * *`), so that issue states stay fresh.

    It uses one concurrency group, so an older build never deploys after a
    newer one. If the fetch fails, the site still builds without tracker
    data, and the footer says the data could not be fetched.
  - `.github/workflows/tests.yml` runs pytest (Python 3.11 and 3.13) and the
    node tests on every push and pull request.

### Building and looking at the site locally

Build from the real catalogue, in a scratch folder (never in the clone you
push from):

```
git archive origin/main | tar -x -C SCRATCH/cat      # the data of main
cp -r tools SCRATCH/cat/                              # this branch's code
cd SCRATCH/cat
GITHUB_TOKEN=$(gh auth token) python3 tools/fetch_issues.py SCRATCH/issues.json
uv run --with markdown python tools/build_site.py --out SCRATCH/site --titles SCRATCH/issues.json
```

Put the real `suggestions.jsonl` in `SCRATCH/cat` before fetching (it is
part of the data of main). The tracker data is optional: without it the site
shows numbers only, and the front page says that the states could not be
fetched and counts every issue as open.
`build_site.py` needs the `markdown` package for reports; without it, a
report is shown as preformatted text. The tests:

```
uv run --with markdown --with pytest python -m pytest -q --basetemp SCRATCH/pytest
docker run --rm -v $PWD:/src:ro -w /src mcr.microsoft.com/playwright:v1.64.0-noble node --test tests/app.test.js
```

The host has no node, hence the container for the node tests.

To look at the site, drive the Chromium that Playwright has installed on the
host (`~/.cache/ms-playwright/chromium-1248/chrome-linux-arm64/chrome`) from
Python, with Playwright from `uv` (`uv run --with playwright python -I
look.py SCRATCH/site SCRATCH/shots`; version 1.66 works with that
Chromium). The script serves the site itself and opens pages at the widths
to check:

```
import functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory="SCRATCH/site")
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
chrome = Path.home() / ".cache/ms-playwright/chromium-1248/chrome-linux-arm64/chrome"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=str(chrome))
    page = browser.new_page(viewport={"width": 1300, "height": 900}, color_scheme="light")
    page.on("pageerror", lambda err: print("page error", err))
    page.on("response", lambda r: r.status >= 400 and print(r.status, r.url))
    page.goto(base + "issues.html")
    page.screenshot(path="SCRATCH/shots/default-1300.png")
    # java_script_enabled=False on new_page for the tables without JavaScript
```

Click `[data-view=compact]` for the compact view, and a `.row-title` to open
the pane (from 1001 px). See Testing for what to check.

## Where the numbers come from

Nothing is stored for the site. Every number and mark is derived at build
time from:

- `suggestions.jsonl`, for the front page, with the tracker data;

- the entries: `entries/<issue>/`, with `triage.json`, `repro.py`,
  `report.md`, `cause.json` and `fixes/*.diff`, and `run.json`, which
  names the issue's current run (the default analysis; see `current_runs`
  in `tools/tables.py`); the folders of `analyses/` are only linked;
- the two append-only tables:
  - `runs.jsonl`: one line per analysis; the current one of an issue is
    the one its `entries/<issue>/run.json` names;
  - `measurements.jsonl`: one line per test result, with commit, date, job
    (`check`, `rerun`, `cross-check`), check, run, and the `with_fix` and
    `fix_run` of a fix applied, result, kind and detail;
- `state.json`;
- the fetched tracker data.

### The front page

`Catalogue.front` sorts the records by the issues' states now. An issue
counts as closed only when the tracker data says so (without the data,
every issue counts as open, and the page says so; when the data lacks some
of the issues the records name, the page names them and says they are
counted as open).

- **Duplicates**, **No longer goes wrong**, **Not a bug** (by `action`), in
  this order: the agreed records with at least one issue of `close` still
  open, in file order. A closed issue of `close` is no longer suggested; the
  rest of its group is shown, with "Already closed: #N (closed as ...)".
- The count above them: the open issues of `close` in those records, and
  the number of records ("18 issues in 10 suggestions"). The issue to keep
  is not counted.
- **Needs another look** (only when there is one): a duplicate group, agreed
  or unchecked, whose `keep` issue is closed. Its other issues are not
  suggested against it.
- **Not yet checked by a second model** (only when there is one): unchecked
  records with an open issue in `close`. Their cards say what is suggested
  ("Suggested closing as fixed.").
- **Suggested by the first model, not agreed by the second**: each disputed
  record with an open issue in `close`, with its summary as the reason; and
  each open issue of `keep_open` in an agreed record (agreed in part), with
  its `why`, except the record's `keep`: that is the issue the second model
  chose to keep instead, not a disagreement.
- **Now closed on the tracker**: every issue in a record's `close` or
  `found.suggested.close` that is closed now, in one row, with the tracker's
  reason and date ("closed as a duplicate on 2026-12-16") and each distinct
  suggestion made for it (action, issue to keep and whether the second model
  agreed), in file order. It does not say that an issue was closed after it
  was suggested: the first model reads a copy of the tracker that can be
  hours old, so some were closed before.

Each suggestion shows the issue to keep (duplicates) and those to close,
where the second model chose a different issue to keep "The first model had
suggested keeping #N instead.", the summary, the note before closing (set
apart), and a collapsed `<details>`
with the first model's reason, evidence and doubts (and what it first
suggested, when that differs), the second model's note, the issues it kept
open, both models with their dates, a link to `suggestions/<date>/` on
GitHub (the scripts and logs "the first model wrote" when there is no
check), and links to the analyses of the issues that have one.

### Results

The log records each test's first result and every later change, not every
run. "Latest" means last in file order.

- **On SymPy master now**: the latest line without a fix of each test of the
  issue's current run. A test "fails now" when that line is a failure.
- **A fix's effect**: for each test, run, fix and fix run, the latest
  with-fix line whose run and fix run are both current. A line of kind
  `timeout` is never an effect, since it may be the load. The effect is
  compared with the last line without a fix before it: a failure where that
  passed is a test the fix "makes fail".
- **The history table** on an issue page ("Test results over time") shows
  every line of the issue's tests, of earlier runs and time-outs too.

### Two different baselines

A fix's score against its own issue and its effect on another issue are
measured against different tests, so the two numbers can differ for one fix.

- **Its own issue** ("tests fixed", `fix:`, the fix rows' `passes:`): the
  tests that failed in their **first** result, even if some pass on master
  now. The score is the best single fix's count ("3/3"), preferring
  `combined.diff` on a tie. The states differ:
  - no fix file: "no fix" (`fix:none`);
  - fixes, but no test that failed at first (no results yet, or none
    failed): "results pending";
  - measured: all pass (`passes`), some (`partial`), or none (`nothing`).
- **Another issue** (the same-fix rule, the marks, `samefix:`, the chips on
  the fixes list): only that issue's tests that fail on master **now**. For
  the marks and `samefix:`, of each issue's fixes the single fix that covers
  most is used: one that covers all of them first, then the one that
  completes most examples, then the one that makes most tests pass. The
  fixes list and the fix pages show each fix's own effect.

### What is counted

- **Rows** are the analysed issues and the issues their links name. A number
  that is only cited, or only measured, makes no row.
- **Linked issues** (the first count, `links:`, sort `links`) are the
  distinct issues linked with this one, by an analysis in either direction
  or by a measured fix. Links are never chained.
- One analysis may link another issue with both kinds and several parts;
  all are kept, per kind.
- On the summary page: "Matches between parts of two issues" and "Same or
  related root cause" count unordered pairs of issues; the matches table has
  one row per direction and part; "Issues that could be closed as
  duplicates" counts distinct issues.

## Words

Reader-facing text uses SymPy's and the tracker's words, never the
pipeline's. The internal words and what the reader sees instead:

| Internal word | Reader-facing |
|---|---|
| entry, entries | analysis, the issue's page, analysed issue |
| verdict | assessment |
| triaged | analysed |
| provenance | how this was produced |
| same_cause_as, candidates | duplicates and related issues |
| cross-check | with another issue's fix |
| check, checks | test, tests |
| named by, named back | the analysis of issue N lists this issue; linked back |
| the model | Codex, or Claude Code (see Sentences) |
| confirmed | confirmed bug |
| already-fixed | already fixed |
| cannot-reproduce | could not reproduce |
| user-error | usage error |
| expected-behaviour | works as intended |
| unclear | needs a maintainer's decision |
| missing-feature | feature request |
| not-a-bug-report | not a bug report (query value: `question`) |
| wrong-result | wrong result |
| exception | raises an exception |
| timeout | hangs |

The query values are the reader-facing words in hyphenated form:
`confirmed-bug`, `already-fixed`, `could-not-reproduce`, `usage-error`,
`works-as-intended`, `needs-decision`, `feature-request`, `question`, and
`fails:wrong|exception|hang`. The stored values still work as aliases.

These words must not appear in reader-facing text: entry, entries, verdict,
triaged, provenance, same_cause_as, cross-check, wrong-result,
not-a-bug-report, missing-feature, expected-behaviour, named by, named back,
the model. They may appear only on the About page and in the collapsed "How
this was produced" section at the bottom of an issue page.

The analyses' own texts are not checked, since they are shown as written: the
report, a fix's description, the patch, and the apply command. So are the
texts of the suggestion records on the front page (the summary, the note
before closing, and everything in the collapsed details).
`test_no_internal_words_for_readers` (in `tests/test_build_site.py`) checks
every page, and the node test of a row checks the list.

`INTERNAL_WORDS` in `build_site.py` also keeps a report's opening line out of
the one-line preview when that line uses these words.

## Sentences

- Say who did what. "Codex judged" or "(Claude Code's judgement)" marks
  something the model said. "Measured" means a script ran the tests. Never
  write "this entry says".
- Name the tool that made the analysis spoken of. Where a sentence is about
  one issue's analysis, it names the tool of that issue's default analysis
  (its run line's `engine`, absent for Codex; `Catalogue.tool`): the
  assessment ("Confirmed bug, Claude Code judged: ..."), a fix's page
  ("written by Claude Code, not reviewed by a person"), "How this was
  produced", the tests note ("controls that Claude Code added itself") and
  "None: Claude Code linked no other issue to this one".
- A link is a claim of the analysis that makes it, which may be another
  issue's, made by another tool: on A's page, A's link to B names A's tool
  ("Likely duplicate (Codex's judgement, ...)"), and B's link to A names B's
  ("The analysis of issue B lists this issue ... (Claude Code's
  judgement)"). The rows carry the tool for `app.js` (`tool`, and the fifth
  item of each `named_by` link). A sentence or tooltip on both directions
  names both tools when they differ: "Codex's and Claude Code's judgement",
  "Codex and Claude Code judged a duplicate", and for a measured link that
  neither analysis made "Neither Codex, analysing this issue, nor Claude
  Code, analysing issue N, linked the two: ..." ("measured, neither analysis
  linked them" in a tooltip); with one tool, "Codex did not link the two".
- Where a sentence is about analyses in general or about several at once,
  it names no tool: "the analyses' judgement" (the summary page and its
  tables, "The analysis of" as a column heading), "the judgement of an
  analysis" (the marks' legend), "linked by an analysis or by a fix", "Did
  the analyses also link them?", "Analyses on this site" (the front page).
  The About page names every tool that made an analysis in the catalogue,
  or speaks of "the agent that made the analysis". The front page names the
  two models of each suggestion from `suggestions.jsonl`.
- State a link from the analysis that made it. If issue A's analysis lists
  issue B, then:
  - on A's page, the sentence speaks of A's judgement about B;
  - on B's page, it reads "The analysis of issue A lists this issue as ...".

  When both issues appear in one sentence, name both ("While analysing
  issue 109, Codex found a failure that issue 109 does not report (...); it
  matches part of this issue: ...").
- Who builds which sentence:
  - `Catalogue` builds the sentences that appear in more than one place:
    the incoming duplicate sentence (issue pages, and the pane of an issue
    without an analysis), and the row's duplicate line (`dup_line`), which
    is also the "Duplicate link" column of the table without JavaScript.
  - `Site` builds the rest of an issue page's sentences: outgoing links,
    same-cause links, measurements, and the contrast added to a
    contradicted link.
  - `app.js` inserts the HTML built in Python without changing its wording.
    It builds only two sentences itself, both on the pane of an issue
    without an analysis: the same-cause sentence, and a fallback duplicate
    sentence for data without the built one.
- A duplicate sentence says how much of each issue the link covers, so the
  wording differs by extent: the whole issue, a part of it, a failure that
  the issue does not report (a side finding), or an extent not recorded.
- A duplicate link that the tests contradict keeps that sentence and adds
  the contrast: "..., but every test written for issue N passes on SymPy
  master, so the two are not the same bug as it stands; they may share a
  cause." (or "..., but every test written for this issue passes on SymPy
  master while issue N still fails; ...").
- Plain sentences and plain words: no internal terms, and no history of how
  a number came about.

## The marks

Each row of the issues list has a strip of four fixed slots left of the
title, all 18 px, in the same order on every row. An absent mark leaves its
slot empty, so the marks line up like columns. Rows of the fixes list have
an empty strip.

1. **State**: open (green circle with a dot), closed (purple circle with a
   check), or unknown.
2. **Reproduces**:
   - a check: at least one of the issue's tests fails on SymPy master now;
   - an X (`--mark-gone`, the text colour, never red): every test passes
     now.

   Shown only for an issue with tests and results.
3. **Duplicate**: two overlapping squares.
4. **Related**: two chain links.

Slots 3 and 4 are **outlined** for an analysis's judgement, or for a fix that
covers only part. They are **filled** (the glyph on a solid square) when a
fix covers the other issue or a whole example of it (the same-fix rule
below), for at least one of the links of that kind. Both use
`--mark-link`.

A mark's tooltip names at most three linked issues, strongest first (a fix
that covers, then in part, then judgement alone), then "and N more".

### The duplicate mark

The duplicate mark means "this issue could be closed as a duplicate". A row
gets it when a `duplicate` link covers the whole issue and the tests do not
contradict that link. Every other duplicate link counts for the related
mark. When one link covers the whole issue and another is partial, the row
carries both marks.

How much of the issue a link covers (its extent):

- **A link written by the issue's own analysis** gives `own_part`, which is
  read defensively (it may be absent):
  - `"the whole issue"` (compared case-insensitively after trimming): the
    whole issue.
  - Text beginning `not reported in this issue:`: a failure the issue does
    not report (a side finding).
  - Any other text: a named part of this issue.
  - Absent: the extent is unknown. This holds for every analysis written
    before `own_part` existed.
- **A link written by another issue's analysis** covers the whole of this
  issue when its `part` is "the whole issue" (also "whole issue" or "the
  entire issue"); otherwise a part of it.

`duplicate:` searches the extents: `whole` (the mark), `part` (a named part,
a side finding, or a part named by another analysis), `unknown` and
`contradicted`. One row can have several.

**Contradicted by the tests.** A duplicate link between two analysed issues
is contradicted when one has a test that fails on master now and every test
of the other passes. Only the tests decide: an issue without tests
contradicts nothing, and whether an issue is open or closed changes
nothing. Then:

- every duplicate link between the two, in both directions, has the extent
  `contradicted`, and none of them gives the duplicate mark;
- other links of the row can still give either mark;
- the analysis's claim itself stays: `claim:duplicate` still finds the row (so a
  row can match both `claim:duplicate` and `duplicate:no`);
- the sentences add the contrast (see Sentences), and the summary page
  lists the link under "Duplicate claims contradicted by the tests", as "a
  likely duplicate" when it names the whole of the other issue and as
  "matching part" when it names a part;
- when a fix is measured across the two, the related mark is still filled,
  but the tooltip names the fix separately ("Codex judged a duplicate, but
  at least one test of this issue fails on SymPy master while every test of
  issue N passes; separately, measured: ..."). It never says that a fix
  confirms the judgement.

### The related mark

The related mark is shown for:

- a `same-cause` link (or an item with no kind, in entry format 1, or a
  candidate, in entry format 3: see below);
- a duplicate link that does not cover the whole issue, or is
  contradicted;
- a fix measured across two issues that no analysis links: filled when it
  covers ("one fix covers both"), outlined when it covers only part.

For such a measured link, the issue page says what the analyses' reports
said about the other issue: it discussed and ruled it out, mentioned it without
linking it, or did not mention it.

An entry in format 3 has `candidates` in `cause.json` instead of
`same_cause_as` (`claims_of` in `build_site.py`, also read by
`fetch_issues.py`). Each candidate is read as an item with no kind whose
part is the candidate's `why`: a related link, the analysis's judgement, never a
duplicate and never a claim about the whole issue. A format 3 `cause.json`
may lack `cause_in`, which then means the cause is in SymPy.

### Filled: the same-fix rule

A fix of issue A **covers** issue B when, measured against B's tests that
fail on master now:

- it makes all of them pass; or
- it makes all failing tests of at least one of B's examples pass.

Tests are grouped by example: the part of the name before the first colon
("example 4: pole"). A test that passes on master now is not a target.
Either direction counts. Completing one example counts even when other
tests of B still fail. A fix that makes only some of them pass is "in
part": the mark stays outlined and the tooltip says "in part" for that
link.

`samefix:no` means that the issue's current run has been compared with the
others (it is listed in `state.json`) and no shared fix was found. A row
never compared matches none of `samefix:yes`, `part` or `no`.

### Controls

A test named `control, <name>` (or `control: <name>`, or `control <name>`)
is a control: an input that should work, added by the analysis to show where the
problem stops. `example 4: control, <name>` is a control inside an example.

- A leading `control` marker is matched first. So `control: control, x` is a
  control of no example, and a control is never grouped as an example
  called "control".
- An example whose failing tests are all controls does not count as a
  complete example for the same-fix rule.
- A failing control counts with its example.

When an issue names any test as a control, the Tests table:

- tags controls "control", whatever their result;
- tags a test that is not a control and passed in its first result
  "claimed in the issue, did not fail", or "did not fail when first
  analysed" if it fails now. The number of such tests is given above the
  table (none at zero);
- labels a test that is not a control, failed at first and passes now
  "passes now".

When no test is named as a control, the table shows results only, without
these tags.

Above any Tests table with a passing test is the sentence that passing
tests are usually controls. None of this changes the "tests fixed" counts,
which count failing tests only.

### Long reports

A row is left out of the default view when **all** of its whole-issue
duplicate links are with issues in `long_reports.txt`. The control reads
"also show matches against reports that list many separate defects (N)".

## Links

### On the front page

Each issue is shown as its state (the open or closed icon, from the tracker
data; none without it), then `#N` and its title as one link to
`https://github.com/sympy/sympy/issues/N` (`Site.issue_line`). An issue
without tracker data is `#N` alone. Inside sentences, an issue is a `#N`
link. The record texts are escaped and their citations linked
(`Catalogue.prose`, see Citations). Links to the analyses (`N.html`) are in
the collapsed details only.

### Another issue

The rule: another issue's number or name links to
`https://github.com/sympy/sympy/issues/N`, with the issue's title where one
is shown. When the catalogue has an analysis of N, a small "(analysis)" link
to `N.html` follows, and "(closed)" follows the number of a closed issue.

Where the page leaves part of that out:

- **No "(analysis)" link**: the row's duplicate line, the chips on the
  fixes list, and citations in prose (see below). "linked from" and "cites"
  on a row's second line do have it.
- **No "(closed)"**: the measured sentences ("Same fix (measured): ..."),
  "linked from" and "cites". It is shown in the analyses' judgements (the
  duplicates and related section and the pane) and in the row's duplicate
  line.
- **Inside the pane**, on a wide screen (1001 px and wider), a plain click
  (no Ctrl, Cmd or Shift) on a link to `N.html` of a row in the list
  selects that row instead of leaving the list. If the query hides it, the
  query first adds `show:all`, then becomes `show:all`, then the home view.
  Everywhere else, including "linked from" on a row, such a link opens the
  page.

### The row's own number

It comes first on the title line as `#N`, with an external-link glyph
(accessible name "open issue N on GitHub"), linking to the SymPy issue
(`numHTML` in `app.js`, `num_html` in `build_site.py` for the tables without
JavaScript). The title opens the pane, or the issue's page on a narrow
screen (see The pane).

### Fixes

A fix links to its page (`fix-<issue>-<name>.html`), also from the summary
page's measured table. In the history table of an issue page the fix's name
is plain text.

### Other analyses

The collapsed "How this was produced" section at the bottom of an issue
page describes the issue's default analysis (the run that
`entries/<issue>/run.json` names) and says which tool ran it, from the run
line's `engine` (absent: Codex): "Codex, OpenAI's coding agent," or "Claude
Code, Anthropic's coding agent,", and the tool's version as "Codex version"
or "Claude Code version" (the run line's `codex`, which holds the version
of either tool). When the issue has other analyses, the section ends with
"Other analyses of this issue", newest first: each one's date, linking to
its folder `analyses/<issue>/<run id>` on GitHub
(`https://github.com/tilorc-bot/root_cause/tree/main/analyses/...`, built
from the issue number and the URL-encoded run id), then its model and
reasoning level (per step when they differ) and the tool in parentheses.
They are equals of the default, not older versions of it: nothing marks one
as superseded, and the test results table labels lines of another run
"(another analysis)". Other analyses are not read or shown otherwise: their
links, tests and fixes count for nothing on the site. An issue analysed once
has no list.

### Citations

A citation is an explicit reference to an issue or a pull request: `#N`,
`issue N`, `PR #N` or `pull request N` (plurals too). It links to `/pull/N`
for a pull request, else to `/issues/N` (GitHub redirects). The tracker data
decides whether a number is an issue or a pull request; otherwise the words
decide, and a bare `#N` stays neutral.

A number is cited only if:

- it has at most seven digits, and is between 1 and the largest number the
  catalogue knows (from the entries, the issues they name and the tracker
  data);
- it is not the issue's own number (where there is one, see below);
- it is not in a reference to another repository (`owner/repo#N`, a
  Markdown link or a URL to anywhere but `github.com/sympy/sympy`).

How each kind of text is read:

- **Rendered prose** (reports, fix descriptions, the parts of links): no
  citation inside code (a code element, a block or `backquoted` text) or
  inside an existing link. Prose gets no "(analysis)" links. The parts of
  links have no own number, so a part may cite either issue of its link. A
  report shown as preformatted text (without the `markdown` package) gets no
  citation links.
- **Reasons** are matched as raw text, backquotes included. On the issue
  page a cited issue with an analysis gets an "(analysis)" link.
- **A row's "cites ..."** follows the start of its reason, and only on a row
  without a test script. A row with tests has no such text, but its
  citations still count for `cites:` and the free-text search.

### Quoted parts

A link item may carry `quote` (the first words of the part, one line, at
most 200 characters) and `comment` (a comment id). The part is then
followed by the quote in quotation marks, or by the words "this part" if
there is no quote. That text links straight to the passage:

- `#issuecomment-<id>`;
- `#:~:text=<the first 8 words, percent-encoded with quote(..., safe=""),
  "-" as %2D>`;
- or both (`#issuecomment-<id>:~:text=...`).

The URL is built only from the integer and the encoded quote. Without
either key, the part is shown alone. Where only "the whole issue" is said
(an incoming sentence that covers the whole issue, the "that issue's part"
column of the matches table), the quote is not shown.

## Safety

- Escape all model-written text: reasons, reports, parts, quotes, own
  parts, fix descriptions, test names and details, and every text of a
  suggestion record. Escape all tracker-written text too: titles and labels.
  A tracker state reason is shown only when it is one of the known values
  (`CLOSED_AS`), and a date only when it has the form of one.
- Some fields of the embedded rows are HTML built in Python, with the data
  in them escaped there; `app.js` inserts them as they are: `dup_line`, and
  in each item of `named_by` the part, the own part and the sentence. Every
  other field is text, and `app.js` escapes it (`escapeHTML`, `highlight`).
  The pane of an analysed issue is the issue's own page, fetched from the
  site.
- Reports are rendered from Markdown with:
  - raw HTML shown as text;
  - unsafe links dropped (`SAFE_URL`: `http`, `https` and `mailto` only);
  - images replaced by their alt text;
  - headings starting at `h3`.
- Build URLs only from parsed integers, fixed bases and encoded text.
- Accept a label colour only as six hex digits (`label_color`,
  `labelStyle`). Otherwise the label has no colour.
- Data embedded in a page (`<script type="application/json">`) is written
  with `json_for_html`, which escapes `<`, `>` and `&`.
- The only script on the front page is `REDIRECT`, a fixed string; the
  evidence folders under `suggestions/` are linked by their date, which
  `check_suggestions.py` requires to be a calendar date `YYYY-MM-DD` (not a
  week date such as `2026-W01-1`).
- The pages request nothing but the site's own files: no fonts, images or
  icons from elsewhere. The icons are the inline SVGs in `build_site.py`
  and `app.js`. The favicon is an inline `data:` SVG.
- The apply command on a fix page is
  `git checkout <commit> && curl -L <raw URL> | git apply`, so the patch is
  applied only when the checkout worked (without a recorded commit, only
  `curl -L <raw URL> | git apply`). The raw URL is the file in the public
  repository.
- Fix file names and commit ids go into page names, URLs and that command
  as they are. They are safe because they were checked when the analysis
  was added: a fix is named like `name.diff` (lower-case letters, digits,
  `-`; `tools/lint.py`), and a commit id is 40 hex digits
  (`tools/tables.py`). `build_site.py` does not check them again.
- Links in the page go to the site, SymPy's tracker and commits, the public
  repository, and the links a report contains. Following them is the
  reader's choice; the pages load nothing from elsewhere (above).

## The lists

### Issues list

- **Default view.** An empty address opens the "Likely duplicates" tab
  (`duplicate:yes longreport:no sort:confirmed`): rows with the duplicate
  mark, those confirmed by a fix first, then newest.
  - When no row has the mark (feature requests and questions not counted),
    the list shows all issues (`show:issues`) and says why.
  - When marked rows exist but are all matches against long reports, the
    view stays and offers to show them.
- **The duplicate line.** A row's second line states its whole-issue links
  whenever the query asks for the mark (`duplicate:` with `yes`,
  `confirmed` or `whole`, in any query). It has at most two clauses:
  - the outgoing one: "likely duplicate of issue N, part" or "of issues A,
    B and C";
  - the incoming one: "the analysis of issue N lists this issue as a likely
    duplicate", or "the analyses of issues A, B, C, D and N more list ...".

  The cap of four numbers applies to each clause separately. The numbers
  link to SymPy only; the pane has the analyses. Several parts from one
  analysis count as one issue (singular when there is one issue), and a
  part is named only when there is exactly one; otherwise the parts are left
  to the pane. On a row without an analysis, the line is followed by "not
  analysed yet" and nothing else. In the other views such a row reads "not
  analysed yet · linked from A, B, ...".
- **Tabs**:
  - All issues (`show:issues`);
  - Likely duplicates;
  - Open;
  - Closed;
  - Same or related root cause (`related:yes`);
  - Same fix (`samefix:yes`).

  Each tab shows its count, and the link tabs show their glyph.
- **Views menu**: reproduces on SymPy master, fix passes, no longer
  reproduces, judged not a bug, needs a maintainer's decision.
- **Qualifiers.** The "?" help lists every one with an explanation:
  - Assessment and marks: `type:`, `duplicate:` (`yes`, `confirmed`,
    `whole`, `part`, `unknown`, `contradicted`, `no`), `related:` (`yes`,
    `confirmed`, `no`), `longreport:`, `claim:` (the stronger kind written,
    `duplicate`, `same-cause`, `none`), `samefix:` (`yes`, `part`, `no`),
    `shares:` (`measured`, `both`, `names`, `named-by`, `named`, `none`).
  - Links: `links:N`, `cites:N`.
  - Tests and fixes: `fix:`, `tests:`, `fails:`, `module:` (from the fixes'
    paths, see Files).
  - Tracker data: `label:`, `state:`, `has:pr`, `no:pr`.
  - Visibility: `show:issues` and `show:all` (also feature requests and
    questions).
  - Order: `sort:` (`opened`, `comments`, `analysed`, `links`, `failing`,
    `confirmed`).
  - Rules: a comma means or, different qualifiers combine with and, and a
    leading `-` excludes. The same qualifier given twice also means or. A
    value in double quotes may contain spaces or commas.
  - Aliases: `verdict:`→`type:`, `area:`→`module:`, `symptom:`→`fails:`,
    `status:`→`tests:`, `names:`→`links:`, `is:`→`show:`; sorts `newest`,
    `shared`, `duplicates`, `triaged`.
- **Free text** searches the number, title, the whole reason, the one-line
  root cause (not the rest of the report), test names, and the numbers of
  linked and cited issues.
- **Feature requests and questions** are hidden unless asked for, by
  `show:all` or by a `type:` that names them. The control counts what the
  current view would add. Unchecked, it is hidden when that is zero;
  checked, it stays.
- **Roomy** shows two lines per row, the title wrapping. **Compact** shows
  the title line only (the second line is hidden): the number first and
  never clipped, then the title, cut with an ellipsis, then the chips,
  which take at most two fifths of the line and are clipped beyond it. So
  the title is truncated first, and a long set of labels never squeezes it.
  The choice is kept in the browser (`localStorage`) and applies to both
  lists.
- **Right-hand columns**: linked issues, tests fixed ("4/4": the issue's fix
  makes 4 of the issue's 4 failing tests pass; green when all pass), linked
  pull requests, and comments. Where they go on a narrow list: see Layout.

### The address, the pane and the keys

- **The address** keeps the query (`?q=...`) and the selected row
  (`#N`). Opening such an address restores both. An old address
  `index.html?q=...` or `index.html#N` goes on to `issues.html` (the front
  page's `REDIRECT`). An address `issues.html#N` without a query, whose row
  the default view hides, switches to `show:issues` (or `show:all`) first.
- **The pane.** On a wide screen (1001 px and wider) a row's title opens
  the issue beside the list:
  - an analysed issue: its page, fetched from the site, with the one-line
    root cause under the title;
  - an issue without an analysis: a pane built from the data
    (`namedOnlyHTML`).

  The pane's bar shows the number, the X with "no longer reproduces on SymPy
  master" when that applies, "Open page" (for an analysed issue) and
  "Close". When a new query hides the selected row, the pane closes.
- **On a narrow screen** (1000 px and less), an analysed issue's title opens
  its page; an issue without an analysis opens the pane over the whole
  screen. An address `#N` of an analysed issue then shows the row's query
  but selects nothing.
- **Keys**: `/` focuses the search, `j` and `k` select the next and the
  previous row, `Esc` leaves the search box, closes an open menu, or else
  closes the pane.

### Fixes list

The fixes list works the same way, with its own four tabs (all, makes all
tests pass, makes tests of another issue pass, shares files with another
issue's fix), qualifiers `file:` (the start of a path), `module:`, `issue:`,
`passes:` (`all`, `some`, `none`, `pending`), `also:`, `touches:`,
`combined:` and `overlap:` (another issue's fix changes a file this one
changes, test files included), and sorts `newest`, `smallest`, `largest`,
`tests` and `others`. Its columns: size, tests fixed, other issues, files.

Free text searches the issue number and title, the fix's name, first line
and paths at once. The whole description and the patch's added and removed
lines come from `fixes-diffs.json`, loaded after the page; when they arrive
the search runs again. While they load, or if they fail to load, a note
says that the search covers less.

### Without JavaScript

`issues.html` shows a table of the likely duplicates (with a column naming
each row's link, the same combined line as the row's second line), then a
table of all issues; both leave out feature requests and questions. When no
row has the mark it says so instead of the first table. Matches against
long reports are left out of that table and listed in a note after it
(with no table when there are only such matches). `fixes.html`
shows all fixes. The issue number is the first column of every table, as
`#N` with its glyph, like on the list.

### Layout

Every page fits a 390 px screen without horizontal scrolling. Both light and
dark themes must work. The widths that change the layout:

- **1001 px and wider**: the pane sits beside the list (the list takes
  about three fifths). Narrower, the pane covers the screen (`@media
  (max-width: 1000px)` in `style.css`, `wide()` in `app.js`).
- **600 px and less** (the window): smaller margins, the legend collapsed,
  menus across the width.
- **The counts** sit right of the row while the list is wide, and move below
  the title, into the title's column, when the list is narrow:
  - at a list width of 600 px or less in both views (a phone, or the list
    beside the pane at about 1100 px or less), with each label under its
    value;
  - at 820 px or less in the compact view, whose counts are wider. With the
    pane open, the list is always that narrow.

  This follows the width of the list, not of the window (`#list` is a CSS
  size container), so the pane counts too.

## Testing

- `tests/test_build_site.py` covers everything `build_site.py` derives and
  writes:
  - rows, marks and their tooltips;
  - the duplicate rule;
  - contradicted links;
  - sentences and links;
  - the tool each sentence names, with a Codex and a Claude Code analysis
    that link each other (`test_other_analyses_and_the_engine`);
  - citations;
  - quoted parts;
  - controls;
  - the summary page;
  - the no-JavaScript tables;
  - escaping and the internal words;
  - the footer;
  - `fetch_issues.py`'s parsing, the state reason, and the issues of
    `suggestions.jsonl`.
- `tests/test_front_page.py` builds the front page from a fixture
  `suggestions.jsonl` with every case: an agreed duplicate group, a group
  partly closed upstream, a group whose issue to keep is closed, fixed,
  not a bug, disputed, unchecked, agreed in part with `keep_open` and a
  different issue to keep, issues now closed (one named by several
  records), a record that names a pull request, missing and partly missing
  tracker data, and hostile text in a summary and a title. It also checks the redirect, that `issues.html` is the list, and
  that no link expecting the list goes to `index.html`.
- `tests/test_check_suggestions.py` covers each rule of the validator, and
  checks the repository's `suggestions.jsonl`.
- `tests/catalogue.py` builds a measured fixture catalogue from
  `tests/fixtures/<issue>/` with a small fake SymPy (`build`). The fixtures
  are:
  - 101: not a bug report;
  - 102: confirmed, with fixes;
  - 103: already fixed;
  - 104–108: the other assessments;
  - 109, 120, 130, 31760: confirmed;
  - 140: confirmed, in entry format 3 (`candidates`, no `cause_in`).
- `small_catalogue(...)` in the test file makes a catalogue from chosen
  fixtures with a hand-written log. Use `entry_format=2` when links have a
  kind. Write `cause.json` only for confirmed entries.
- `tests/app.test.js` (node) covers `app.js`'s pure functions:
  - parsing, filtering, toggling and sorting;
  - tabs and views;
  - row and fix-row HTML;
  - the pane of an issue without an analysis;
  - the reveal rules;
  - the home view.
- `tests/test_diffs.py` covers `diffs.py`.
- Lint with `flake8 --max-line-length 120 tools tests` and run `actionlint`
  on the workflows. Check that every file still parses on Python 3.10.

Before opening a pull request that changes what a page shows, build the
site from the real catalogue (with the real `suggestions.jsonl`) with
fetched tracker data and look at it in headless Chromium:

- the front page at 1300 px and 390 px, in light and dark: its top, and one
  opened details; and that `index.html?q=x#31760` lands on
  `issues.html?q=x#31760`;
- the list's default view (`issues.html`) at 1300 px and 390 px, roomy and
  compact, in light and dark;
- an issue's pane, and the compact view with the pane open at 1001 px;
- an issue page, a fix page and the summary page.

Check that:

- no page error appears;
- no request returns 404;
- `document.documentElement.scrollWidth` is at most the viewport width;
- the marks are distinguishable at 1x.
