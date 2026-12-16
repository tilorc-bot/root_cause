# Site conventions

How the catalogue's static site is built and the rules a change to it must keep.
Read this before changing `tools/build_site.py` or anything in `tools/site/`.

## Purpose and reader

The reader is a SymPy maintainer looking at the issue tracker. The site
answers three questions about the analysed issues:

1. **Which issues are duplicates?** An issue that could be closed as a
   duplicate of another carries the duplicate mark, and the list opens on
   those issues.
2. **Which issues need no more work?** Bugs that no longer reproduce on
   SymPy master, reports judged not to be bugs (usage error, works as
   intended, could not reproduce), and those that need a maintainer's
   decision.
3. **Which bugs have a fix that works?** For each fix, how many of the
   issue's failing tests it makes pass, and which other issues' tests it
   also makes pass.

Everything on the site is written by an AI model (Codex) and checked by
scripts; nothing is reviewed by a person. Every page says so in its header
or footer. The site is not part of the SymPy project, and it never mentions
anything outside the public repository.

## Files

- `tools/build_site.py` builds every page. It has two classes:
  - `Catalogue` reads the data and derives everything: rows, marks, links,
    sentences that are shared between the pages and the list.
  - `Site` writes the pages.

  The pages it writes:
  - `index.html`: the issues list.
  - `fixes.html`: the fixes list. Its search text is in `fixes-diffs.json`.
  - `<issue>.html`: one page per analysed issue.
  - `fix-<issue>-<name>.html`: one page per fix.
  - `shared-causes.html`: "Duplicates and related issues".
  - `about.html`.
  - Short stubs for old addresses (`closable.html`, `now-passing.html`,
    `issues.html`, `cross-fixes.html`) that point to the list.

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
- `tools/fetch_issues.py OUT` fetches the tracker data from the GitHub
  GraphQL API, about 100 numbers per request. It covers the issues with an
  analysis, the issues their `cause.json` names, and the numbers their
  reasons cite. For each it records title, state, opening date, labels,
  comment count, linked pull requests, and whether the number is an issue
  or a pull request. It also records `"fetched"` (UTC), but only when the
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

```
# Tracker data (optional; without it the site shows numbers only):
GITHUB_TOKEN=$(gh auth token) python3 tools/fetch_issues.py /tmp/issues.json --root .
python3 tools/build_site.py --root . --out /tmp/site --titles /tmp/issues.json
python3 -m http.server 8000 -d /tmp/site   # then open http://localhost:8000/
```

`build_site.py` needs the `markdown` package for reports. Without it, a
report is shown as preformatted text. The host has no node, so run node and
the browser in containers:

```
docker run --rm -v $PWD:/src:ro -w /src mcr.microsoft.com/playwright:v1.64.0-noble node --test tests/app.test.js
docker run --rm -v /tmp/site:/site:ro -v $PWD/shots:/out mcr.microsoft.com/playwright/python:v1.48.0-noble \
  bash -c 'pip install -q --break-system-packages playwright==1.48.0 && python3 your_script.py'
```

A browser script serves `/site` with `python3 -m http.server` inside the
container and drives Chromium with Playwright. It takes screenshots, and it
collects `pageerror` events and responses with status 404.

## Where the numbers come from

Nothing is stored for the site. Every number and mark is derived at build
time from:

- the entries: `entries/<issue>/`, with `triage.json`, `repro.py`,
  `report.md`, `cause.json` and `fixes/*.diff`;
- the two append-only tables:
  - `runs.jsonl`: one line per analysis; the latest per issue is current;
  - `measurements.jsonl`: one line per test result, with commit, date, job
    (`check`, `rerun`, `cross-check`), check, run, and the `with_fix` and
    `fix_run` of a fix applied, result, kind and detail;
- `state.json`;
- the fetched tracker data.

The latest baseline line of each test of the current run says whether it
fails on SymPy master now. With-fix lines between current runs say what a
fix does. A with-fix line of kind `timeout` is never shown as a fix's
effect, since it may be the load.

## Words

Reader-facing text uses SymPy's and the tracker's words, never the
pipeline's. The internal words and what the reader sees instead:

| Internal word | Reader-facing |
|---|---|
| entry, entries | analysis, the issue's page, analysed issue |
| verdict | assessment |
| triaged | analysed |
| provenance | how this was produced |
| same_cause_as | duplicates and related issues |
| cross-check | with another issue's fix |
| check, checks | test, tests |
| named by, named back | the analysis of issue N lists this issue; linked back |
| the model | Codex |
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

Codex's own texts are not checked, since they are shown as written: the
report, a fix's description, the patch, and the apply command.
`test_no_internal_words_for_readers` (in `tests/test_build_site.py`) checks
every page, and the node test of a row checks the list.

`INTERNAL_WORDS` in `build_site.py` also keeps a report's opening line out of
the one-line preview when that line uses these words.

## Sentences

- Say who did what. "Codex judged" or "(Codex's judgement)" marks something
  the model said. "Measured" means a script ran the tests. Never write "this
  entry says".
- State a link from the analysis that made it. If issue A's analysis lists
  issue B, then:
  - on A's page, the sentence speaks of A's judgement about B;
  - on B's page, it reads "The analysis of issue A lists this issue as ...".

  When both issues appear in one sentence, name both ("While analysing
  issue 109, Codex found a failure that issue 109 does not report (...); it
  matches part of this issue: ...").
- Sentences that appear in more than one place are built once in
  `Catalogue`. This covers:
  - the incoming duplicate sentence (issue pages, and the pane of an issue
    without an analysis);
  - the row's second line in the duplicates view (`dup_line`), which is
    also the "Duplicate link" column of the table without JavaScript.

  `app.js` inserts that HTML and does not rebuild its wording. It builds
  only the same-cause sentence on the pane of an issue without an analysis,
  and a fallback duplicate sentence for data without the built one.
- A duplicate link that the tests contradict keeps the sentence it would
  have otherwise (direction, part, extent, quote, side finding), and adds
  the contrast: "..., but every test written for issue N passes on SymPy
  master, so the two are not the same bug as it stands; they may share a
  cause." (or "..., but every test written for this issue passes on SymPy
  master while issue N still fails; ..."). `Site.link_sentences` adds it.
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

Slots 3 and 4 are **outlined** for Codex's judgement, or for a fix that
covers only part. They are **filled** (the glyph on a solid square) when a
fix covers the whole issue or a whole example. Both use `--mark-link`.

### The duplicate mark

The duplicate mark means "this issue could be closed as a duplicate". A row
gets it only when a `duplicate` link covers the whole issue:

- **A link written by the issue's own analysis** gives `own_part`, which is
  read defensively (it may be absent):
  - `"the whole issue"` (compared case-insensitively after trimming): the
    link covers the whole issue.
  - Text beginning `not reported in this issue:`: a failure the issue does
    not report.
  - Any other text: a named part of this issue.
  - Absent: the extent is unknown. This holds for every analysis written
    before `own_part` existed.
- **A link written by another issue's analysis** covers the whole of this
  issue when its `part` is "the whole issue" (also "whole issue" or "the
  entire issue").
- **A contradicted link** never counts. A link between two analysed issues
  is contradicted when one has a test that fails on master now and every
  test of the other passes. Its sentences say so (see Sentences), and the
  summary page lists it under "Duplicate claims contradicted by the
  tests", as "a likely duplicate" when it names the whole of the other
  issue and as "matching part" when it names a part.
  - When a fix is measured across the two, the related mark is still
    filled, but the tooltip names the fix separately ("Codex judged a
    duplicate, but at least one test of this issue fails on SymPy master
    while every test of issue N passes; separately, measured: ..."). It
    never says that a fix confirms the judgement.
  - An issue without tests contradicts nothing.
  - A closed issue whose tests still fail is no contradiction. It is shown
    with "(closed)".

Every other duplicate link counts for the related mark, with a sentence
that says which kind it is:

- a part of this issue;
- a failure the issue does not report;
- a part of this issue named by another analysis;
- an extent not recorded;
- contradicted by the tests.

When one direction of a pair covers the whole issue and the other is
partial, the row carries both marks.

### The related mark

The related mark is shown for:

- a `same-cause` link (or an item with no kind, in entry format 1);
- a duplicate link that does not cover the whole issue;
- a measured same fix with an issue that no analysis links ("one fix covers
  both").

### Filled: the same-fix rule

A fix of issue A **covers** issue B when, measured against B's tests that
fail on master now:

- it makes all of them pass; or
- it makes all failing tests of at least one of B's examples pass.

Tests are grouped by example: the part of the name before the first colon
("example 4: pole"). A test that passes on master now is not a target.
Either direction counts. A fix that makes only some of them pass is "in
part": the mark stays outlined and the tooltip says "in part".

### Controls

A test named `control, <name>` (or `control: <name>`, or `control <name>`)
is a control: an input that should work, added by Codex to show where the
problem stops. `example 4: control, <name>` is a control inside an example.

- A leading `control` marker is matched first. So `control: control, x` is a
  control of no example, and a control is never grouped as an example
  called "control".
- An example whose failing tests are all controls does not count as a
  complete example for the same-fix rule.
- A failing control counts with its example.

When an issue names any test as a control, the Tests table:

- tags controls "control";
- tags a test that is not a control and passed from its first result
  "claimed in the issue, did not fail", or "did not fail when first
  analysed" if it fails now. The number of such tests is given above the
  table;
- labels a test that failed and passes now "passes now".

Above any Tests table with a passing test is the sentence that passing
tests are usually controls. None of this changes the "tests fixed" counts,
which count failing tests only.

### Long reports

A row is left out of the default view when **all** of its whole-issue
duplicate links are with issues in `long_reports.txt`. The control reads
"also show matches against reports that list many separate defects (N)".

## Links

- **Another issue** links to `https://github.com/sympy/sympy/issues/N`, with
  the issue's title where one is shown. When the catalogue has an analysis
  of N, a small "(analysis)" link to `N.html` follows. "(closed)" follows
  the number of a closed issue in Codex's judgements (the duplicates and
  related section, the pane) and in the row's duplicate line. It does not
  follow it in the measured sentences, "linked from" or "cites".
  - Inside the issues list's pane on a wide screen, "(analysis)" selects
    that row. If the query hides it, the query first adds `show:all`, or
    switches to `show:all`.
  - The row's duplicate line and the chips on the fixes list have only the
    SymPy link. "linked from" and "cites" on a row's second line have the
    "(analysis)" links.
- **The row's own number** comes first on the title line as `#N`, with an
  external-link glyph (accessible name "open issue N on GitHub"), linking to
  the SymPy issue (`numHTML` in `app.js`, `num_html` in `build_site.py` for
  the tables without JavaScript). The title opens the pane, or the issue's
  page on a narrow screen.
- **Fixes** link to their fix page (`fix-<issue>-<name>.html`), also from the
  summary page's measured table.
- **Citations in prose** are explicit references to issues or pull requests.
  The forms are `#N`, `issue N`, `PR #N` and `pull request N` (plurals too).
  - They are linked in reasons, reports, the parts of links and fix
    descriptions: to `/pull/N` for a pull request, else `/issues/N`
    (GitHub redirects).
  - The tracker data decides whether a number is an issue or a pull request.
    Otherwise the words decide, and a bare `#N` stays neutral.
  - A number is cited only if it is between 1 and the largest issue number
    the catalogue knows, and is not the issue's own number.
  - Never cited: inside code, inside an existing link, or in a reference to
    another repository (`owner/repo#N`, a Markdown link or a URL to anywhere
    but `github.com/sympy/sympy`).
  - Prose gets no "(analysis)" links. Reasons do: a cited issue with an
    analysis gets one.
  - A row without tests shows "cites ..." after its reason. A row with
    tests does not.
- **Quoted parts.** A link item may carry `quote` (the first words of the
  part, one line, at most 200 characters) and `comment` (a comment id). The
  part is then followed by the quote in quotation marks, or by the words
  "this part" if there is no quote. That text links straight to the
  passage:
  - `#issuecomment-<id>`;
  - `#:~:text=<the first 8 words, percent-encoded with quote(..., safe=""),
    "-" as %2D>`;
  - or both (`#issuecomment-<id>:~:text=...`).

  The URL is built only from the integer and the encoded quote. Without
  either key, the part is shown alone.

## Safety

- Escape all model-written text: reasons, reports, parts, quotes, own
  parts, fix descriptions, test names and details. Escape all
  tracker-written text too: titles and labels.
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
- The pages request nothing but the site's own files: no fonts, images or
  icons from elsewhere. The icons are the inline SVGs in `build_site.py`
  and `app.js`. The favicon is an inline `data:` SVG.
- The apply command on a fix page is
  `git checkout <commit> && curl -L <raw URL> | git apply`, so the patch is
  applied only when the checkout worked. The raw URL is the file in the
  public repository.

## The lists

### Issues list

- **Default view.** An empty address opens the "Likely duplicates" tab
  (`duplicate:yes longreport:no sort:confirmed`): rows with the duplicate
  mark, those confirmed by a fix first, then newest.
  - Each row's second line states its whole-issue links, at most two
    clauses: the outgoing one ("likely duplicate of issue N, part" or "of
    issues A, B and C") and the incoming one ("the analysis of issue N
    lists this issue as a likely duplicate", or "the analyses of issues A,
    B, C, D and N more list ..."). The cap of four numbers applies to each
    clause separately. The numbers link to SymPy only; the pane has the
    analyses.
  - Several parts from one analysis count as one issue (singular when there
    is one issue). A part is named only when there is exactly one; otherwise
    the parts are left to the pane.
  - On a row without an analysis, that line is followed by "not analysed
    yet" and nothing else; the full list of sources is in the pane. In the
    other views, such a row reads "not analysed yet · linked from A, B, ...".
  - When no row has the mark, the list shows all issues and says why.
  - When marked rows exist but are all matches against long reports, the
    view stays and offers to show them.
  - An old address `index.html#N` whose row the default view hides
    switches to `show:issues` (or `show:all`) and selects the row.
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
- **Qualifiers** (the "?" help lists them with explanations):
  - Assessment and marks: `type:`, `duplicate:` (`yes`, `confirmed`,
    `whole`, `part`, `unknown`, `contradicted`, `no`), `related:` (`yes`,
    `confirmed`, `no`), `longreport:`, `claim:` (the stronger kind written,
    `duplicate`, `same-cause`, `none`), `samefix:` (`yes`, `part`, `no`),
    `shares:`.
  - Links: `links:N`, `cites:N`.
  - Tests and fixes: `fix:`, `tests:`, `fails:`.
  - Tracker data: `module:`, `label:`, `state:`, `has:pr`, `no:pr`.
  - Visibility: `show:issues` and `show:all` (also feature requests and
    questions).
  - Order: `sort:` (`opened`, `comments`, `analysed`, `links`, `failing`,
    `confirmed`).
  - Rules: a comma means or, different qualifiers combine with and, and a
    leading `-` excludes.
  - Aliases: `verdict:`→`type:`, `area:`→`module:`, `symptom:`→`fails:`,
    `status:`→`tests:`, `names:`→`links:`, `is:`→`show:`; sorts `newest`,
    `shared`, `duplicates`, `triaged`.
- **Free text** searches the number, title, reason, root cause, test names
  and linked and cited numbers. The query is kept in the address.
- **Feature requests and questions** are hidden unless asked for. The
  control counts what the current view would add, and is hidden at zero.
- **Roomy** shows two lines per row, the title wrapping. **Compact** shows
  the title line only (the second line is hidden): the number first and
  never clipped, then the title, cut with an ellipsis, then the chips,
  which take at most two fifths of the line and are clipped beyond it. So
  the title is truncated first, and a long set of labels never squeezes it.
- **The counts** sit right of the row while the list is wide. When the
  list is narrow, they move below the title, into the title's column:
  - at a list width of 600 px or less in both views (a phone, or the list
    beside the pane), with each label under its value;
  - at 820 px or less in the compact view, whose counts are wider. With the
    pane open, the list is always that narrow.

  This follows the width of the list, not of the window (`#list` is a CSS
  size container), so the pane counts too.
- **Right-hand columns**: linked issues, tests fixed ("4/4": Codex's fix
  makes 4 of the issue's 4 failing tests pass; green when all pass), linked
  pull requests, and comments.
- **The pane.** On wide screens, a row's title opens the issue's page
  beside the list. An issue without an analysis gets a pane built from the
  data. The pane's bar shows the number, the X with "no longer reproduces
  on SymPy master" when that applies, "Open page" (for an analysed issue)
  and "Close". The pane sits beside the list from 1001 px; on a narrower
  screen it covers the list.

### Fixes list and no-JavaScript tables

The fixes list works the same way, with qualifiers `file:`, `module:`,
`issue:`, `passes:`, `also:`, `touches:`, `combined:` and `overlap:`, and
sorts `newest`, `smallest`, `largest`, `tests` and `others`.

Without JavaScript, `index.html` shows a table of the likely duplicates
(with a column naming each row's link, the same combined line as the row's
second line), then a table of all issues. `fixes.html` shows all fixes. The
issue number is the first column of every table, as `#N` with its glyph,
like on the list.

### Layout

Every page fits a 390 px screen without horizontal scrolling. Both light and
dark themes must work.

## Testing

- `tests/test_build_site.py` covers everything `build_site.py` derives and
  writes:
  - rows, marks and their tooltips;
  - the duplicate rule;
  - contradicted links;
  - sentences and links;
  - citations;
  - quoted parts;
  - controls;
  - the summary page;
  - the no-JavaScript tables;
  - escaping and the internal words;
  - the footer;
  - `fetch_issues.py`'s parsing.
- `tests/catalogue.py` builds a measured fixture catalogue from
  `tests/fixtures/<issue>/` with a small fake SymPy (`build`). The fixtures
  are:
  - 101: not a bug report;
  - 102: confirmed, with fixes;
  - 103: already fixed;
  - 104–108: the other assessments;
  - 109, 120, 130, 31760: confirmed.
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
site from the real catalogue with fetched tracker data and look at it in
headless Chromium:

- the default view at 1300 px and 390 px, roomy and compact, in light and
  dark;
- an issue's pane;
- an issue page, a fix page and the summary page.

Check that:

- no page error appears;
- no request returns 404;
- `document.documentElement.scrollWidth` is at most the viewport width;
- the marks are distinguishable at 1x.
