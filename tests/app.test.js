// Tests of the list's pure functions in tools/site/app.js: node --test tests/app.test.js
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const app = require("../tools/site/app.js");

function row(n, fields) {
  return Object.assign({
    n, entry: true, tool: "Codex", title: `title ${n}`, state: "open", verdict: "confirmed", reason: "", cause: "", area: [],
    symptom: [], failing: 0, checks: 1, status: "passing", fix: null, fix_score: null, fix_text: "", names: [],
    named_by: [], linked: [], shares: ["none"], claim: null, samefix: null, repro: null, dups: 0, created: null,
    labels: [], comments: null, prs: null, prs_open: 0, date: "2026-12-15",
    time: `20261215-1200${String(n % 100).padStart(2, "0")}`, checknames: [],
  }, fields);
}

const ROWS = [
  row(10, { area: ["integrals", "core"], symptom: ["wrong-result"], failing: 3, checks: 4, status: "failing",
    fix: "passes", fix_score: [3, 3], fix_text: "fix: 3 of 3 failing tests pass", names: [[99, "the zero case", []], [20, "add", []]], linked: [20, 99],
    claim: "duplicate", samefix: "part", repro: "yes", reason: "integrate is wrong", checknames: ["Gaussian"],
    dup: "judged", dup_tip: "Likely duplicate of issue 20 (Codex's judgement; a fix confirms it in part)",
    time: "20261215-090000", comments: 5, prs: 2, labels: [["Wrong Result", "e11d21"]] }),
  row(20, { area: ["core"], symptom: ["exception"], failing: 1, checks: 2, status: "failing", fix: "partial",
    names: [[10, "x", []]], named_by: [[10, "add", "duplicate"]], linked: [10], claim: "duplicate", samefix: "yes",
    repro: "yes", state: "closed", time: "20261215-100000", comments: 1, prs: 0, labels: [["core.subs", "0000ff"]],
    dup: "confirmed", dup_tip: "Likely duplicate of issue 10 (Codex's judgement; a fix confirms it)" }),
  row(30, { verdict: "already-fixed", repro: "no-longer", time: "20261215-110000" }),
  row(40, { verdict: "user-error", checks: null, failing: null, status: null, gist: "passes a list <b>where…",
    cites: [[21634, "pull"], [123, null], [456, "issue"]] }),
  row(50, { verdict: "not-a-bug-report", checks: null, failing: null, status: null, title: "please add a feature" }),
  row(60, { verdict: "missing-feature", checks: null, failing: null, status: null }),
  row(70, { verdict: "unclear", checks: null, failing: null, status: null }),
  row(80, { fix: "none", failing: 2, checks: 2, status: "failing", symptom: ["timeout"], repro: "yes", prs: 1,
    samefix: "no", linked: [], dups: 0 }),
  row(85, { verdict: "already-fixed", repro: "yes", failing: 1, checks: 1, status: "failing", linked: [31761], dups: 1,
    samefix: "yes", rel: "confirmed", rel_tip: "One fix covers this and issue 31761 (measured; Codex did not link them)" }),
  row(99, { entry: false, verdict: null, title: "a list of bugs", named_by: [[10, "the zero case", "same-cause"]],
    linked: [10], claim: "same-cause", checks: null, failing: null, status: null, date: null, time: null,
    rel: "judged", rel_tip: "Same or related root cause as issue 10 (Codex's judgement)" }),
];
const ns = q => app.filterRows(ROWS, q).map(r => r.n);

test("the default view hides feature requests and questions, newest issue first", () => {
  assert.deepEqual(ns(""), [99, 85, 80, 70, 40, 30, 20, 10]);
  assert.deepEqual(ns("show:all"), [99, 85, 80, 70, 60, 50, 40, 30, 20, 10]);
  assert.deepEqual(ns("type:question"), [50]);  // asking for a hidden type shows it
  assert.deepEqual(ns("type:not-a-bug-report"), [50]);  // the old value still works
  assert.deepEqual(ns("feature"), []);
  assert.deepEqual(ns("feature show:all"), [50]);
});

test("each qualifier", () => {
  assert.deepEqual(ns("type:confirmed-bug"), [80, 20, 10]);
  assert.deepEqual(ns("type:usage-error"), [40]);
  assert.deepEqual(ns("type:needs-decision"), [70]);
  assert.deepEqual(ns("claim:duplicate"), [20, 10]);
  assert.deepEqual(ns("claim:same-cause"), [99]);
  assert.deepEqual(ns("claim:none"), [85, 80, 70, 40, 30]);
  assert.deepEqual(ns("samefix:yes"), [85, 20]);
  assert.deepEqual(ns("samefix:part"), [10]);
  assert.deepEqual(ns("samefix:no"), [80]);  // compared and none found; never compared is not "no"
  assert.deepEqual(ns("fix:passes"), [10]);
  assert.deepEqual(ns("fix:none"), [80]);
  assert.deepEqual(ns("module:core"), [20, 10]);
  assert.deepEqual(ns('label:"Wrong Result"'), [10]);
  assert.deepEqual(ns("label:core.subs"), [20]);
  assert.deepEqual(ns("has:pr"), [80, 10]);
  assert.deepEqual(ns("no:pr"), [20]);  // unknown counts (no tracker data) match neither
  assert.deepEqual(ns("fails:hang"), [80]);
  assert.deepEqual(ns("fails:wrong"), [10]);
  assert.deepEqual(ns("fails:exception"), [20]);
  assert.deepEqual(ns("state:closed"), [20]);
  assert.deepEqual(ns("tests:failing"), [85, 80, 20, 10]);
  assert.deepEqual(ns("tests:passing"), [30]);
  assert.deepEqual(ns("links:10"), [99, 20]);
  assert.deepEqual(ns("links:99"), [10]);
  assert.deepEqual(ns("cites:21634"), [40]);
  assert.deepEqual(ns("cites:456"), [40]);
  assert.deepEqual(ns("cites:40"), []);
  assert.deepEqual(ns("21634"), [40]);  // the cited numbers count for free text too
});

test("old qualifier names still work", () => {
  assert.deepEqual(ns("verdict:confirmed"), ns("type:confirmed-bug"));
  assert.deepEqual(ns("verdict:unclear"), [70]);
  assert.deepEqual(ns("area:core"), ns("module:core"));
  assert.deepEqual(ns("symptom:timeout"), [80]);
  assert.deepEqual(ns("symptom:wrong-result"), [10]);
  assert.deepEqual(ns("fails:wrong-result"), [10]);
  assert.deepEqual(ns("status:passing"), [30]);
  assert.deepEqual(ns("names:99"), [10]);
  assert.deepEqual(ns("is:all").length, 10);
  assert.equal(app.serialize(app.parseQuery("verdict:confirmed area:core is:all sort:triaged")),
    "type:confirmed-bug module:core show:all sort:analysed");
});

test("or-lists, exclusion, and qualifiers combined with and", () => {
  assert.deepEqual(ns("type:usage-error,needs-decision"), [70, 40]);
  assert.deepEqual(ns("-type:confirmed-bug"), [99, 85, 70, 40, 30]);
  assert.deepEqual(ns("type:confirmed-bug -module:integrals"), [80, 20]);
  assert.deepEqual(ns("claim:duplicate,same-cause samefix:yes,part"), [20, 10]);
});

test("free text: number, title, reason, test names, linked issues; - excludes", () => {
  assert.deepEqual(ns("99"), [99, 10]);
  assert.deepEqual(ns("31761"), [85]);  // a link that only a fix shows is found too
  assert.deepEqual(ns("-31761 tests:failing"), [80, 20, 10]);
  assert.deepEqual(ns("integrate"), [10]);
  assert.deepEqual(ns("gaussian"), [10]);
  assert.deepEqual(ns("bugs"), [99]);
  assert.deepEqual(ns("type:confirmed-bug -gaussian"), [80, 20]);
  assert.deepEqual(ns('"a list"'), [99]);
});

test("sorts", () => {
  assert.deepEqual(ns("sort:opened type:confirmed-bug"), [80, 20, 10]);
  assert.deepEqual(ns("sort:newest type:confirmed-bug"), [80, 20, 10]);
  assert.deepEqual(ns("sort:comments type:confirmed-bug"), [10, 20, 80]);
  assert.deepEqual(ns("sort:analysed type:confirmed-bug,already-fixed"), [85, 80, 30, 20, 10]);
  // The number of linked issues first; the chips only break ties.
  assert.deepEqual(app.filterRows([row(1, { dups: 3, samefix: "yes", claim: "duplicate" }), row(2, { dups: 16 }),
    row(3, { dups: 3 })], "sort:links").map(r => r.n), [2, 1, 3]);
  assert.deepEqual(ns("sort:failing tests:failing"), [10, 80, 85, 20]);
});

test("parsing, warnings and serializing", () => {
  const st = app.parseQuery('type:confirmed-bug,needs-decision -module:core label:"Wrong Result" "two words" -foo show:all sort:links');
  assert.deepEqual(st.filters.type, { inc: ["confirmed-bug", "needs-decision"], exc: [] });
  assert.deepEqual(st.filters.module, { inc: [], exc: ["core"] });
  assert.deepEqual(st.filters.label, { inc: ["wrong result"], exc: [] });
  assert.deepEqual(st.text, [{ neg: false, s: "two words" }, { neg: true, s: "foo" }]);
  assert.equal(app.serialize(st),
    'type:confirmed-bug,needs-decision -module:core label:"wrong result" show:all sort:links "two words" -foo');
  assert.deepEqual(app.parseQuery("type:bogus sort:size show:x").warnings,
    ['Unknown value "bogus" for type:', 'Unknown sort "size"', 'Unknown value "x" for show:']);
});

test("the assessment menu counts the hidden types too", () => {
  const st = app.parseQuery("");
  assert.equal(ROWS.filter(r => app.matches(r, st, "type") && r.verdict === "missing-feature").length, 1);
  assert.equal(ROWS.filter(r => app.matches(r, st, "module") && r.verdict === "missing-feature").length, 0);
});

test("toggling a value, the tabs and the views", () => {
  assert.equal(app.toggle("", "type", "confirmed-bug"), "type:confirmed-bug");
  assert.equal(app.toggle("type:confirmed-bug", "type", "confirmed-bug"), "");
  assert.equal(app.toggle("", "label", "Wrong Result"), 'label:"wrong result"');
  assert.equal(app.toggle("foo", "show", "all"), "show:all foo");
  assert.equal(app.toggle("", "sort", "comments"), "sort:comments");
  const counts = app.TABS.map(([label, q]) => [label, app.filterRows(ROWS, q).length]);
  // The link tabs follow the marks: the related tab includes a link found only by a fix (85), and "Same fix" is the
  // filled state only (not 10's partial one).
  assert.deepEqual(counts, [["All issues", 8], ["Likely duplicates", 2], ["Open", 7], ["Closed", 1], ["Same or related root cause", 2],
    ["Same fix", 2]]);
  assert.deepEqual(app.TABS.map(t => t[1]), ["show:issues", "duplicate:yes longreport:no sort:confirmed", "state:open",
    "state:closed", "related:yes", "samefix:yes"]);
  assert.deepEqual(ns("related:yes"), [99, 85]);
  assert.deepEqual(ns("related:confirmed"), [85]);
  assert.deepEqual(ns("duplicate:confirmed"), [20]);
  assert.deepEqual(ns("duplicate:yes related:no"), [20, 10]);
  assert.deepEqual(ns("claim:same-cause"), [99]);  // the old qualifier keeps its meaning
  assert.deepEqual(ns("samefix:part"), [10]);
  // The reproduces view takes both tested assessments.
  assert.deepEqual(app.filterRows(ROWS, app.VIEWS[0][1]).map(r => r.n), [85, 80, 20, 10]);
  assert.equal(app.VIEWS.length, 5);
});

test("highlighting and titles", () => {
  assert.equal(app.highlight("0 < x < 1", ["lt"]), "0 &lt; x &lt; 1");
  assert.equal(app.highlight("0 < xy & y", ["xy"]), "0 &lt; <mark>xy</mark> &amp; y");
  assert.equal(app.titleHTML("`subs()` breaks <b>", []), "<code>subs()</code> breaks &lt;b&gt;");
  assert.equal(app.titleHTML("`int` x", ["int"]), "<code><mark>int</mark></code> x");
  assert.equal(app.titleHTML("a `b", []), "a `b");
});

test("relative dates", () => {
  const now = new Date("2026-12-15T12:00:00Z");
  assert.equal(app.relativeDate("2026-12-15T11:30:00Z", now), "30m ago");
  assert.equal(app.relativeDate("2026-12-15T04:00:00Z", now), "8h ago");
  assert.equal(app.relativeDate("2026-12-13T12:00:00Z", now), "2d ago");
  assert.equal(app.relativeDate("2026-10-01T12:00:00Z", now), "on Oct 1");
  assert.equal(app.relativeDate("2025-10-01T12:00:00Z", now), "on Oct 1, 2025");
  assert.equal(app.relativeDate(null, now), "");
  assert.equal(app.relativeDate("garbage", now), "");
});

test("label colours are checked", () => {
  assert.equal(app.labelStyle("e11d21"), "background:#e11d21;color:#ffffff;border-color:transparent");
  assert.equal(app.labelStyle("D4C5F9"), "background:#d4c5f9;color:#1f2328;border-color:transparent");
  assert.equal(app.labelStyle("red;x:1"), "");
  assert.equal(app.labelStyle(null), "");
});

test("a row: marks, chips, two lines and the right-hand columns; no internal words", () => {
  const now = new Date("2026-12-15T12:00:00Z");
  const html = app.rowHTML(Object.assign({}, ROWS[0], { created: "2026-12-14T12:00:00Z" }), [], now, null);
  assert.match(html, /aria-label="open"/);
  assert.match(html, /aria-label="Reproduces on SymPy master"/);
  // Four slots left of the title: state, reproduces, duplicate, related; an absent mark leaves its slot empty.
  const slots = html.split('<span class="marks">')[1].split('</span><div class="rmain">')[0];
  assert.match(slots, /^<svg class="sticon open"[^]*?<\/svg><svg class="mark repro"[^]*?<\/svg><svg class="mark dup judged" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="Likely duplicate of issue 20 \(Codex&#39;s judgement; a fix confirms it in part\)"><title>Likely duplicate of issue 20 \(Codex&#39;s judgement; a fix confirms it in part\)<\/title><g fill="none" stroke="currentColor"[^]*?<\/svg><span class="mark"><\/span>$/);
  const twenty = app.rowHTML(ROWS[1], [], now, null);
  assert.match(twenty, /<svg class="mark dup confirmed"[^>]*aria-label="Likely duplicate of issue 10 \(Codex&#39;s judgement; a fix confirms it\)"><title>[^<]*<\/title><rect width="16" height="16" rx="3.5" fill="currentColor"\/><g class="inner"/);
  const measuredOnly = app.rowHTML(ROWS[8], [], now, null);
  assert.match(measuredOnly, /<span class="mark"><\/span><svg class="mark rel confirmed"[^>]*aria-label="One fix covers this and issue 31761 \(measured; Codex did not link them\)">/);
  const ghostMarks = app.rowHTML(ROWS[9], [], now, null).split('<span class="marks">')[1].split('<div class="rmain">')[0];
  assert.match(ghostMarks, /<span class="mark"><\/span><span class="mark"><\/span><svg class="mark rel judged"/);
  const none = app.rowHTML(ROWS[4], [], now, null).split('<span class="marks">')[1].split('<div class="rmain">')[0];
  assert.equal((none.match(/<span class="mark"><\/span>/g) || []).length, 3);
  // The old chip texts are gone from every row.
  for (const r of ROWS) {
    const visible = app.rowHTML(r, [], now, null).replace(/<title>[^<]*<\/title>/g, "").replace(/<[^>]+>/g, " ");
    for (const chip of ["likely duplicate", "related root cause", "same fix"]) assert.ok(!visible.includes(chip), `${r.n}: ${chip}`);
    assert.doesNotMatch(app.rowHTML(r, [], now, null), /lbl (claim|measured)/);
  }
  assert.deepEqual(app.TABS.filter(t => t[2]).map(t => t[2]), [["dup", "judged"], ["rel", "judged"], ["rel", "confirmed"]]);
  assert.match(app.linkIcon("rel", "judged", ""), /^<svg class="mark rel judged"[^>]* aria-hidden="true"><g fill="none"/);
  assert.equal(app.linkIcon("dup", null, "x"), '<span class="mark"></span>');
  // A SymPy label is drawn as a tracker label, with a tag mark, unlike our chips.
  assert.match(html, /<span class="lbl tracker" style="background:#e11d21;[^"]*" title="Label on the SymPy issue"><svg class="tag"[^]*?<\/svg>Wrong Result<\/span>/);
  assert.doesNotMatch(html, /lbl verdict/);  // a confirmed bug has a mark, not a chip
  assert.match(html, /<div class="l2">.*opened 1d ago.*integrals, core.*wrong result<\/div>/);
  assert.match(html, /<span class="col pass" title="Codex&#39;s fix makes 3 of this issue&#39;s 3 failing tests pass" aria-label="Codex&#39;s fix makes 3 of this issue&#39;s 3 failing tests pass">3\/3<small>tests fixed<\/small><\/span>/);
  assert.match(app.rowHTML(Object.assign({}, ROWS[0], { fixes: 3, fix: "partial", fix_score: [2, 3] }), [], now, null),
    /<span class="col" title="Codex&#39;s best fix makes 2 of this issue&#39;s 3 failing tests pass"[^>]*>2\/3<small>tests fixed<\/small>/);
  // The fix is named by the tool that made the issue's analysis; the count of linked issues by neither.
  assert.match(app.rowHTML(Object.assign({}, ROWS[0], { tool: "Claude Code" }), [], now, null),
    /<span class="col pass" title="Claude Code&#39;s fix makes 3 of this issue&#39;s 3 failing tests pass"/);
  assert.match(app.rowHTML(Object.assign({}, ROWS[0], { dups: 2 }), [], now, null),
    /title="2 linked issues: linked by an analysis or by a fix"/);
  // Every count has its slot, empty or not, so that positions do not shift; the number sits outside the title.
  assert.equal((html.match(/class="col/g) || []).length, 4);
  assert.match(html, /<span class="col empty" aria-hidden="true"><\/span>/);
  // The issue's number first on the title line: one click to GitHub, not on the second line any more.
  assert.match(html, /<div class="l1"><a class="inum" href="https:\/\/github.com\/sympy\/sympy\/issues\/10" aria-label="open issue 10 on GitHub" title="Open issue 10 on GitHub">#10<svg class="ext"[^>]*aria-hidden="true">[^]*?<\/svg><\/a><a class="row-title" href="10.html">/);
  assert.doesNotMatch(html.split('<div class="l2">')[1], /issues\/10"/);
  assert.match(html, /2<small>PRs<\/small>/);
  assert.match(html, /5<small>comments<\/small>/);
  assert.ok(app.numHTML(77, ["77"]).startsWith('<a class="inum" href="https://github.com/sympy/sympy/issues/77" aria-label="open issue 77 on GitHub"'));
  assert.ok(app.numHTML(77, ["77"]).includes("#<mark>77</mark>"));
  // "Compared, none found" is no chip at all.
  assert.doesNotMatch(app.rowHTML(ROWS[7], [], now, null), /lbl measured/);
  const fixed = app.rowHTML(ROWS[2], [], now, null);
  // No longer reproducing is an X in the check's slot, with the same size and stroke; in the pane's bar, with words.
  const x = /<svg class="mark gone" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="No longer reproduces on SymPy master"><title>No longer reproduces on SymPy master<\/title><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"\/><\/svg>/;
  assert.match(fixed, new RegExp(`<span class="marks"><svg class="sticon open"[^]*?</svg>${x.source}<span class="mark"></span><span class="mark"></span></span>`));
  assert.match(html, /<svg class="mark repro" viewBox="0 0 16 16" width="16" height="16"[^>]*>.*stroke-width="2"/);
  assert.match(fixed, /<span class="chips"><\/span>/);
  assert.match(app.paneBarHTML(ROWS[2]), new RegExp(`Issue 30 <span class="gone-note">${x.source} no longer reproduces on SymPy master</span></span>`));
  assert.doesNotMatch(app.paneBarHTML(ROWS[0]), /gone/);
  assert.doesNotMatch(app.rowHTML(ROWS[0], [], now, null), /gone/);
  // A row without tests: the start of the reason and what it cites, on the second line; escaped, links from numbers.
  const why = app.rowHTML(ROWS[3], ["list"], now, null);
  assert.match(why, /<div class="l2"><span class="gist">passes a <mark>list<\/mark> &lt;b&gt;where…<\/span><span class="sep">·<\/span><span class="cites">cites issue <a href="https:\/\/github.com\/sympy\/sympy\/issues\/456">456<\/a> and pull request <a href="https:\/\/github.com\/sympy\/sympy\/pull\/21634">21634<\/a> and <a href="https:\/\/github.com\/sympy\/sympy\/issues\/123">#123<\/a><\/span><\/div>/);
  assert.equal(app.citesHTML([[5, "pull"]]), 'pull request <a href="https://github.com/sympy/sympy/pull/5">5</a>');
  assert.equal(app.citesHTML([["1\"><b>", "issue"]]), 'issue <a href="https://github.com/sympy/sympy/issues/NaN">NaN</a>');
  // A number not known to be an issue or a pull request: a neutral #N.
  assert.equal(app.citesHTML([[7, null], [8, "issue"], [9, null]]), 'issue <a href="https://github.com/sympy/sympy/issues/8">8</a> and <a href="https://github.com/sympy/sympy/issues/7">#7</a>, <a href="https://github.com/sympy/sympy/issues/9">#9</a>');
  assert.doesNotMatch(app.rowHTML(ROWS[0], [], now, null), /gist|cites/);
  // "cites" only on a row without tests; a cited issue analysed here gets its analysis link.
  const tested = Object.assign({}, ROWS[0], { cites: [[5, "issue", true]] });
  assert.doesNotMatch(app.rowHTML(tested, [], now, null), /cites/);
  assert.equal(app.citesHTML([[5, "issue", true], [6, null, false]]), 'issue <a href="https://github.com/sympy/sympy/issues/5">5</a> <span class="analysis">(<a href="5.html">analysis</a>)</span> and <a href="https://github.com/sympy/sympy/issues/6">#6</a>');
  assert.doesNotMatch(fixed, /class="lbl verdict"/);
  assert.match(app.rowHTML(ROWS[3], [], now, null), /<span class="lbl verdict">usage error<\/span>/);
  const ghost = app.rowHTML(ROWS[9], [], now, null);
  assert.match(ghost, /class="row ghost"/);
  // Another issue links to SymPy, then to its analysis here.
  assert.match(ghost, /not analysed yet<span class="sep">·<\/span>linked from <a href="https:\/\/github.com\/sympy\/sympy\/issues\/10">10<\/a> <span class="analysis">\(<a href="10\.html">analysis<\/a>\)<\/span><\/div>/);
  assert.match(ghost, /aria-label="open"/);
  for (const r of ROWS) {
    const visible = app.rowHTML(r, [], now, null).replace(/<[^>]+>/g, " ").toLowerCase();
    for (const word of ["entry", "verdict", "triaged", "named by", "wrong-result", "not-a-bug-report",
      "missing-feature", "expected-behaviour", "the model"]) {
      assert.ok(!new RegExp(`(^|[^\\w-])${word}([^\\w-]|$)`).test(visible), `${r.n}: ${word}`);
    }
  }
});

test("two label choices in a row, in either order, and quoted values with commas", () => {
  let q = app.toggle("", "label", "Wrong Result");
  q = app.toggle(q, "label", "integrals");
  assert.equal(q, 'label:"wrong result",integrals');
  assert.deepEqual(app.parseQuery(q).filters.label.inc, ["wrong result", "integrals"]);
  let r = app.toggle("", "label", "integrals");
  r = app.toggle(r, "label", "Wrong Result");
  assert.deepEqual(app.parseQuery(r).filters.label.inc, ["integrals", "wrong result"]);
  const rows = [row(1, { labels: [["Wrong Result", null]] }), row(2, { labels: [["integrals", null]] }), row(3)];
  assert.deepEqual(app.filterRows(rows, q).map(x => x.n), [2, 1]);
  assert.deepEqual(app.filterRows(rows, '-label:"Wrong Result","Could Close"').map(x => x.n), [3, 2]);
  assert.deepEqual(app.parseQuery('-label:"Wrong Result","Could Close"').filters.label.exc, ["wrong result", "could close"]);
  assert.deepEqual(app.splitValues('"a, b",c'), ["a, b", "c"]);
  assert.deepEqual(app.tokenize('label:"wrong result",integrals foo "two words"'),
    ['label:"wrong result",integrals', "foo", '"two words"']);
});

test("the pane is closed when its issue leaves the list", () => {
  assert.equal(app.keepSelected(10, ROWS), 10);
  assert.equal(app.keepSelected(10, app.filterRows(ROWS, "type:usage-error")), null);
  assert.equal(app.keepSelected(null, ROWS), null);
  assert.equal(app.keepSelected(12345, ROWS), null);  // a fragment for a row that is not shown is not restored
});

test("the links of a not-analysed issue's pane, and the parts with their passages", () => {
  const byN = new Map(ROWS.map(r => [r.n, r]));
  const url = "https://github.com/sympy/sympy/issues/99#issuecomment-5:~:text=a%20%3Cb%3E";
  const r = Object.assign({}, ROWS[9], { named_by: [[10, "the zero case", "same-cause", [["the zero case", 'a <b> "c"', url]]],
    [20, "x", "duplicate", [["x", null, "https://github.com/sympy/sympy/issues/99#issuecomment-6"], ["y", null, null]]], [10, "old", "duplicate"]] });
  const html = app.namedOnlyHTML(r, byN);
  assert.ok(html.includes('<li>The analysis of <a href="https://github.com/sympy/sympy/issues/10">issue 10: title 10</a> <span class="analysis">(<a href="10.html">analysis</a>)</span> lists this issue as having the same or related root cause'));
  assert.ok(html.includes(`not measured): the zero case, beginning <a href="${url}">"a &lt;b&gt; &quot;c&quot;"</a>.</li>`));
  // Each part of a duplicate link is its own sentence (each says how much of this issue it covers).
  assert.ok(html.includes('not measured): x (<a href="https://github.com/sympy/sympy/issues/99#issuecomment-6">this part</a>).</li>'));
  assert.ok(html.includes("not measured): y.</li>"));
  assert.ok(html.includes("not measured): old.</li>"));  // older data: the part alone
  // A duplicate of a part of this issue is said so, with the other analysis's own part; "(closed)" when closed.
  const closedTen = new Map(byN); closedTen.set(10, Object.assign({}, byN.get(10), { state: "closed" }));
  const part = app.namedOnlyHTML(Object.assign({}, ROWS[9], { named_by: [[10, "p", "duplicate", [["p", null, null, "in-part", "the mul &lt;part&gt;"]], "Claude Code"],
    [20, "q", "duplicate", [["q", null, null, "in-part", null], ["the whole issue", null, null, "whole", null]], "Codex"],
    [10, "r", "same-cause", [["r", null, null, null, null]], "Claude Code"]] }), closedTen);
  assert.ok(part.includes('issue 10: title 10</a> (closed) <span class="analysis">'));
  assert.ok(part.includes("says the mul &lt;part&gt; duplicates part of this issue: p.</li>"));
  assert.ok(part.includes("says it duplicates part of this issue: q.</li>"));
  assert.ok(part.includes("lists this issue as a likely duplicate (Codex's judgement, not measured): the whole issue.</li>"));
  // Whose judgement: the tool that made the analysis that lists this issue (each its own); older data does not say.
  assert.ok(part.includes("lists this issue as having the same or related root cause (Claude Code's judgement, not measured): r.</li>"));
  assert.ok(html.includes("lists this issue as having the same or related root cause (the judgement of that analysis, not measured)"));
  assert.ok(!part.includes("Claude Code's judgement, not measured): the whole issue"));
  // The sentence built by build_site.py wins when the data has it.
  const built = app.namedOnlyHTML(Object.assign({}, ROWS[9], { named_by: [[10, "p", "duplicate", [["p", null, null, "in-part", null, "While analysing <a>issue 10</a>, Codex found x; it matches part of this issue (Codex's judgement): p."]]]] }), byN);
  assert.ok(built.includes("<li>While analysing <a>issue 10</a>, Codex found x; it matches part of this issue (Codex's judgement): p.</li>"));
  assert.ok(!html.includes('href="10.html">issue'));
});

test("a link to a row that the query hides reveals it first", () => {
  const key = r => String(r.n);
  // Shown already: the query stays.
  assert.equal(app.revealQuery(ROWS, "state:open", "10", app.ISSUES, key), "state:open");
  // A feature request (50) is hidden by default: show:all is added to the query when that suffices.
  assert.equal(app.revealQuery(ROWS, "", "50", app.ISSUES, key), "show:all");
  assert.equal(app.revealQuery(ROWS, "state:open", "50", app.ISSUES, key), "state:open show:all");
  // Otherwise the query is cleared (show:all alone, which also shows the hidden kinds).
  assert.equal(app.revealQuery(ROWS, "state:closed", "50", app.ISSUES, key), "show:all");
  assert.equal(app.revealQuery(ROWS, "state:closed", "10", app.ISSUES, key), "show:all");
});

test("the pane and the help use the tracker's words", () => {
  const byN = new Map(ROWS.map(r => [r.n, r]));
  const pane = (app.paneBarHTML(ROWS[0]) + app.namedOnlyHTML(ROWS[9], byN)).replace(/<[^>]+>/g, " ").toLowerCase();
  assert.ok(!/confirmed bug/.test(app.paneBarHTML(ROWS[0])));  // the assessment is shown once, below
  for (const word of ["entry", "verdict", "triaged", "named by", "wrong-result", "not-a-bug-report", "the model"]) {
    assert.ok(!new RegExp(`(^|[^\\w-])${word}([^\\w-]|$)`).test(pane), word);
  }
  for (const key of Object.keys(app.QUALIFIERS)) {
    for (const v of app.QUALIFIERS[key].values || []) {
      assert.ok(!["wrong-result", "not-a-bug-report", "missing-feature", "expected-behaviour"].includes(v), `${key}:${v}`);
    }
  }
});

function fix(id, fields) {
  const [n, name] = id.split("/");
  return Object.assign({ id, n: Number(n), name, page: `fix-${n}-${name.replace(/\.diff$/, "")}.html`, title: `title ${n}`,
    line: "", files: [], modules: [], added: 1, removed: 1, tests: [1, 1], passes: "all", still: [], others: [],
    also: false, breaks: [], combined: false, several: 1, tests_files: false, overlap: [], tool: "Codex" }, fields);
}

const FIXROWS = [
  fix("31794/product-subs.diff", { line: "Match products before substituting", files: ["sympy/core/mul.py",
    "sympy/simplify/radsimp.py", "sympy/core/tests/test_subs.py"], modules: ["core", "simplify"], added: 93,
    removed: 30, tests: [18, 18], others: [[31761, 8, 8, []]], also: true, tests_files: true, overlap: [31761] }),
  fix("31761/nested-powers.diff", { files: ["sympy/core/mul.py"], modules: ["core"], added: 39, removed: 35,
    tests: [8, 8], overlap: [31794] }),
  fix("31760/combined.diff", { files: ["sympy/core/expr.py", "sympy/integrals/integrals.py"], modules: ["core", "integrals"],
    added: 175, removed: 12, tests: [33, 33], combined: true, several: 4, others: [[30319, 4, 15, ["example 3"]]], also: true }),
  fix("31760/sine-rewrite.diff", { files: ["sympy/integrals/meijerint.py"], modules: ["integrals"], added: 15, removed: 2,
    tests: [1, 33], passes: "some", several: 4 }),
  fix("31700/pending.diff", { files: ["sympy/sets/sets.py"], modules: ["sets"], tests: null, passes: "pending",
    text: "the description mentions frobnicate\n    return frobnicate(x)" }),
];
const fs = q => app.filterRows(FIXROWS, q, app.FIXES).map(r => r.id);

test("the fixes list: each qualifier, newest issue first", () => {
  assert.deepEqual(fs(""), ["31794/product-subs.diff", "31761/nested-powers.diff", "31760/combined.diff",
    "31760/sine-rewrite.diff", "31700/pending.diff"]);
  assert.deepEqual(fs("file:sympy/core/mul.py"), ["31794/product-subs.diff", "31761/nested-powers.diff"]);
  assert.deepEqual(fs("file:sympy/integrals"), ["31760/combined.diff", "31760/sine-rewrite.diff"]);
  assert.deepEqual(fs("module:simplify"), ["31794/product-subs.diff"]);
  assert.deepEqual(fs("issue:31760"), ["31760/combined.diff", "31760/sine-rewrite.diff"]);
  assert.deepEqual(fs("passes:some"), ["31760/sine-rewrite.diff"]);
  assert.deepEqual(fs("passes:pending"), ["31700/pending.diff"]);
  assert.deepEqual(fs("also:yes"), ["31794/product-subs.diff", "31760/combined.diff"]);
  assert.deepEqual(fs("also:no").length, 3);
  assert.deepEqual(fs("touches:tests"), ["31794/product-subs.diff"]);
  assert.deepEqual(fs("touches:source-only").length, 4);
  assert.deepEqual(fs("combined:yes"), ["31760/combined.diff"]);
  assert.deepEqual(fs("combined:no").length, 4);
  assert.deepEqual(fs("overlap:yes"), ["31794/product-subs.diff", "31761/nested-powers.diff"]);
  assert.deepEqual(fs("-issue:31760 -overlap:yes"), ["31700/pending.diff"]);
  assert.deepEqual(fs("frobnicate"), ["31700/pending.diff"]);  // the fetched description and patch lines
  assert.deepEqual(fs("substituting"), ["31794/product-subs.diff"]);
  assert.deepEqual(app.parseQuery("file:x bogus:1 passes:most", app.FIXES).warnings, ['Unknown value "most" for passes:']);
});

test("the fixes list: sorts and tabs", () => {
  assert.deepEqual(fs("sort:smallest").slice(0, 2), ["31700/pending.diff", "31760/sine-rewrite.diff"]);
  assert.deepEqual(fs("sort:largest")[0], "31760/combined.diff");
  assert.deepEqual(fs("sort:tests").slice(0, 3), ["31794/product-subs.diff", "31761/nested-powers.diff", "31760/combined.diff"]);
  assert.deepEqual(fs("sort:others").slice(0, 2), ["31794/product-subs.diff", "31760/combined.diff"]);
  assert.deepEqual(app.FIX_TABS.map(([label, q]) => [label, app.filterRows(FIXROWS, q, app.FIXES).length]),
    [["All", 5], ["Makes all tests pass", 3], ["Makes tests of another issue pass", 2],
      ["Shares files with another issue's fix", 2]]);
  assert.equal(app.toggle("", "module", "core", app.FIXES), "module:core");
  assert.equal(app.serialize(app.parseQuery("sort:newest", app.FIXES), app.FIXES), "");
});

test("a fix row", () => {
  const html = app.fixRowHTML(FIXROWS[0], ["mul"], null, "31794/product-subs.diff");
  assert.match(html, /class="row fixrow sel" data-key="31794\/product-subs.diff"/);
  assert.match(html, /<a class="row-title" href="fix-31794-product-subs.html"><code>product-subs.diff<\/code> Match products before substituting<\/a>/);
  // The fix's issue number first on the title line, linked to GitHub; not on the second line.
  assert.match(html, /<div class="l1"><a class="inum" href="https:\/\/github.com\/sympy\/sympy\/issues\/31794" aria-label="open issue 31794 on GitHub"/);
  assert.doesNotMatch(html.split('<div class="l2">')[1], /issues\/31794"/);
  // In a chip, the issue number links to the SymPy issue only (no analysis link: unreadable on the filled chip).
  const ref = '<a href="https://github.com/sympy/sympy/issues/31761">31761</a>';
  assert.doesNotMatch(html, /class="analysis"/);
  assert.ok(html.includes(`title="Measured by running the tests">makes tests of ${ref} pass</span>`));
  assert.ok(html.includes(`shares files with fixes for ${ref}</span>`));
  assert.match(html, /3 files in core, simplify/);
  assert.match(html, /\+93 −30<small>lines<\/small>/);
  assert.match(html, /<span class="col pass"[^>]*>18\/18<small>tests fixed<\/small>/);
  assert.match(html, /title="Codex&#39;s fix makes 18 of its issue&#39;s 18 failing tests pass"/);
  assert.match(app.fixRowHTML(Object.assign({}, FIXROWS[0], { tool: "Claude Code" }), [], null, null),
    /title="Claude Code&#39;s fix makes 18 of its issue&#39;s 18 failing tests pass"/);
  const pending = app.fixRowHTML(FIXROWS[4], [], null, null);
  assert.match(pending, /…<small>tests fixed<\/small>/);
  assert.match(pending, /sympy\/sets\/sets.py/);
  const hostile = app.fixRowHTML(fix("1/x.diff", { line: "<script>x</script>", files: ['a/<img src=x>.py'] }), [], null, null);
  assert.doesNotMatch(hostile, /<script>|<img/);
});

test("a renamed file counts under both paths", () => {
  const rows = [fix("31750/moved.diff", { files: ["sympy/polys/new.py"], paths: ["sympy/polys/new.py", "sympy/polys/old.py"] }),
    fix("31740/other.diff", { files: ["sympy/core/x.py"] })];
  assert.deepEqual(app.filterRows(rows, "file:sympy/polys/old", app.FIXES).map(r => r.id), ["31750/moved.diff"]);
  assert.deepEqual(app.filterRows(rows, "file:sympy/polys/new", app.FIXES).map(r => r.id), ["31750/moved.diff"]);
  assert.deepEqual(app.filterRows(rows, "old.py", app.FIXES).map(r => r.id), ["31750/moved.diff"]);
});

test("while the long texts load, or if they fail, text search says what it covers", () => {
  assert.match(app.textNote("loading"), /names, first lines and file paths only until the full text has loaded/);
  assert.match(app.textNote("failed"), /could not be loaded/);
  assert.equal(app.textNote("loaded"), "");
});

test("the list opens on the likely duplicates", () => {
  const key = r => r.n;
  // An empty address means the likely duplicates, or all issues when there are none.
  assert.equal(app.homeQuery(ROWS), app.DUPLICATES);
  assert.equal(app.homeQuery(ROWS.map(r => Object.assign({}, r, { dup: null }))), app.ALL_ISSUES);
  assert.deepEqual(app.filterRows(ROWS, app.ALL_ISSUES).map(key), app.filterRows(ROWS, "").map(key));
  assert.equal(app.serialize(app.parseQuery("show:issues")), "show:issues");
  // Confirmed by a fix first, then newest.
  const rows = [row(1, { dup: "confirmed" }), row(2, { dup: "judged" }), row(3, { dup: "confirmed" }), row(4, {})];
  assert.deepEqual(app.filterRows(rows, app.DUPLICATES).map(key), [3, 1, 2]);
  // Duplicates of items in long reports are left out, and come back without longreport:no.
  rows.push(row(5, { dup: "judged", dup_long: true }));
  assert.deepEqual(app.filterRows(rows, app.DUPLICATES).map(key), [3, 1, 2]);
  const withLong = app.toggle(app.DUPLICATES, "longreport", "no");
  assert.equal(withLong, "duplicate:yes sort:confirmed");
  assert.deepEqual(app.filterRows(rows, withLong).map(key), [3, 1, 5, 2]);
  // duplicate:whole|part|unknown
  const ext = [row(6, { dup: "judged", dup_extents: ["whole"] }), row(7, { dup_extents: ["part", "unknown"] }), row(8, {})];
  assert.deepEqual(app.filterRows(ext, "duplicate:whole").map(key), [6]);
  assert.deepEqual(app.filterRows(ext, "duplicate:part").map(key), [7]);
  assert.deepEqual(app.filterRows(ext, "duplicate:unknown").map(key), [7]);
  ext.push(row(9, { rel: "judged", dup_extents: ["contradicted"] }));
  assert.deepEqual(app.filterRows(ext, "duplicate:contradicted").map(key), [9]);
  assert.deepEqual(app.filterRows(ext, "duplicate:no").map(key), [9, 8, 7]);
});

test("a row's second line in the duplicates view states its link", () => {
  const now = new Date("2026-12-15T12:00:00Z");
  // The line comes built by build_site.py (several analyses combined); the list shows it in the duplicates view.
  const r = row(31760, { dup: "judged", dup_line: "the analyses of issues <a>1</a>, <a>2</a> list this issue as a likely duplicate" });
  assert.ok(app.rowHTML(r, [], now, null, { dupView: true }).includes(`<span class="dupline">${r.dup_line}</span>`));
  assert.ok(!app.rowHTML(r, [], now, null).includes("dupline"));
  // An issue without an analysis: beside the duplicate line, "not analysed yet" and no second list of the sources
  // (the pane has them all); in the other views, the usual "linked from".
  const ghost = row(99999, { entry: false, dup: "judged", dup_line: "the analyses of issues <a>1</a>, <a>2</a>, <a>3</a>, <a>4</a> and 1 more list this issue as a likely duplicate",
    named_by: [1, 2, 3, 4, 5].map(a => [a, "the whole issue", "duplicate"]) });
  const l2 = html => html.split('<div class="l2">')[1].split("</div>")[0];
  assert.equal(l2(app.rowHTML(ghost, [], now, null, { dupView: true })),
    `<span class="dupline">${ghost.dup_line}</span><span class="sep">·</span>not analysed yet`);
  const plain = l2(app.rowHTML(ghost, [], now, null));
  assert.ok(plain.startsWith('not analysed yet<span class="sep">·</span>linked from <a href="https://github.com/sympy/sympy/issues/1">1</a>'));
  assert.equal((plain.match(/class="analysis"/g) || []).length, 5);
  assert.doesNotMatch(plain, /dupline/);
});

test("the home view with only matches against long reports, old links, and the hidden kinds", () => {
  const key = r => String(r.n);
  // Rows with the mark, all against long reports: the home view stays on the duplicates (it says what it left out).
  const onlyLong = [row(1, { dup: "judged", dup_long: true }), row(2, {})];
  assert.equal(app.homeQuery(onlyLong), app.DUPLICATES);
  assert.deepEqual(app.filterRows(onlyLong, app.DUPLICATES).map(r => r.n), []);
  assert.equal(app.homeQuery([row(2, {})]), app.ALL_ISSUES);
  // index.html#N with no query: the home view if it shows N, else all issues, else show:all.
  assert.equal(app.fragmentQuery(ROWS, app.DUPLICATES, "20", app.ISSUES, key), app.DUPLICATES);
  assert.equal(app.fragmentQuery(ROWS, app.DUPLICATES, "30", app.ISSUES, key), app.ALL_ISSUES);
  assert.equal(app.fragmentQuery(ROWS, app.DUPLICATES, "50", app.ISSUES, key), "show:all");
  // Feature requests and questions the query would add: none in the duplicates view, two in all issues.
  assert.equal(app.hiddenExtra(ROWS, app.DUPLICATES, app.ISSUES), 0);
  assert.equal(app.hiddenExtra(ROWS, "", app.ISSUES), 2);
});
