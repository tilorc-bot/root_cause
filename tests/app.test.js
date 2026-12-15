// Tests of the list's pure functions in tools/site/app.js: node --test tests/app.test.js
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const app = require("../tools/site/app.js");

function row(n, fields) {
  return Object.assign({
    n, entry: true, title: `title ${n}`, state: "open", verdict: "confirmed", reason: "", cause: "", area: [],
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
    time: "20261215-090000", comments: 5, prs: 2, labels: [["Wrong Result", "e11d21"]] }),
  row(20, { area: ["core"], symptom: ["exception"], failing: 1, checks: 2, status: "failing", fix: "partial",
    names: [[10, "x", []]], named_by: [[10, "add", "duplicate"]], linked: [10], claim: "duplicate", samefix: "yes",
    repro: "yes", state: "closed", time: "20261215-100000", comments: 1, prs: 0, labels: [["core.subs", "0000ff"]] }),
  row(30, { verdict: "already-fixed", repro: "no-longer", time: "20261215-110000" }),
  row(40, { verdict: "user-error", checks: null, failing: null, status: null }),
  row(50, { verdict: "not-a-bug-report", checks: null, failing: null, status: null, title: "please add a feature" }),
  row(60, { verdict: "missing-feature", checks: null, failing: null, status: null }),
  row(70, { verdict: "unclear", checks: null, failing: null, status: null }),
  row(80, { fix: "none", failing: 2, checks: 2, status: "failing", symptom: ["timeout"], repro: "yes", prs: 1 }),
  row(99, { entry: false, verdict: null, title: "a list of bugs", named_by: [[10, "the zero case", "same-cause"]],
    linked: [10], claim: "same-cause", checks: null, failing: null, status: null, date: null, time: null }),
];
const ns = q => app.filterRows(ROWS, q).map(r => r.n);

test("the default view hides feature requests and questions, newest issue first", () => {
  assert.deepEqual(ns(""), [99, 80, 70, 40, 30, 20, 10]);
  assert.deepEqual(ns("show:all"), [99, 80, 70, 60, 50, 40, 30, 20, 10]);
  assert.deepEqual(ns("type:not-a-bug-report"), [50]);  // asking for a hidden type shows it
  assert.deepEqual(ns("feature"), []);
  assert.deepEqual(ns("feature show:all"), [50]);
});

test("each qualifier", () => {
  assert.deepEqual(ns("type:confirmed-bug"), [80, 20, 10]);
  assert.deepEqual(ns("type:usage-error"), [40]);
  assert.deepEqual(ns("type:needs-decision"), [70]);
  assert.deepEqual(ns("claim:duplicate"), [20, 10]);
  assert.deepEqual(ns("claim:same-cause"), [99]);
  assert.deepEqual(ns("claim:none"), [80, 70, 40, 30]);
  assert.deepEqual(ns("samefix:yes"), [20]);
  assert.deepEqual(ns("samefix:part"), [10]);
  assert.deepEqual(ns("samefix:no"), [99, 80, 70, 40, 30]);
  assert.deepEqual(ns("fix:passes"), [10]);
  assert.deepEqual(ns("fix:none"), [80]);
  assert.deepEqual(ns("module:core"), [20, 10]);
  assert.deepEqual(ns('label:"Wrong Result"'), [10]);
  assert.deepEqual(ns("label:core.subs"), [20]);
  assert.deepEqual(ns("has:pr"), [80, 10]);
  assert.deepEqual(ns("no:pr"), [20]);  // unknown counts (no tracker data) match neither
  assert.deepEqual(ns("fails:hang"), [80]);
  assert.deepEqual(ns("fails:exception"), [20]);
  assert.deepEqual(ns("state:closed"), [20]);
  assert.deepEqual(ns("tests:failing"), [80, 20, 10]);
  assert.deepEqual(ns("tests:passing"), [30]);
  assert.deepEqual(ns("links:10"), [99, 20]);
  assert.deepEqual(ns("links:99"), [10]);
});

test("old qualifier names still work", () => {
  assert.deepEqual(ns("verdict:confirmed"), ns("type:confirmed-bug"));
  assert.deepEqual(ns("verdict:unclear"), [70]);
  assert.deepEqual(ns("area:core"), ns("module:core"));
  assert.deepEqual(ns("symptom:timeout"), [80]);
  assert.deepEqual(ns("status:passing"), [30]);
  assert.deepEqual(ns("names:99"), [10]);
  assert.deepEqual(ns("is:all").length, 9);
  assert.equal(app.serialize(app.parseQuery("verdict:confirmed area:core is:all sort:triaged")),
    "type:confirmed-bug module:core show:all sort:analysed");
});

test("or-lists, exclusion, and qualifiers combined with and", () => {
  assert.deepEqual(ns("type:usage-error,needs-decision"), [70, 40]);
  assert.deepEqual(ns("-type:confirmed-bug"), [99, 70, 40, 30]);
  assert.deepEqual(ns("type:confirmed-bug -module:integrals"), [80, 20]);
  assert.deepEqual(ns("claim:duplicate,same-cause samefix:yes,part"), [20, 10]);
});

test("free text: number, title, reason, test names, linked issues; - excludes", () => {
  assert.deepEqual(ns("99"), [99, 10]);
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
  assert.deepEqual(ns("sort:analysed type:confirmed-bug,already-fixed"), [80, 30, 20, 10]);
  assert.deepEqual(ns("sort:links claim:duplicate,same-cause"), [20, 10, 99]);  // same fix in full first
  assert.deepEqual(ns("sort:failing tests:failing"), [10, 80, 20]);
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
  assert.deepEqual(counts, [["Open", 6], ["Closed", 1], ["Likely duplicates", 2], ["Same or related root cause", 1],
    ["Same fix", 2]]);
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
  assert.match(html, /<span class="lbl claim"[^>]*>likely duplicate<\/span>/);
  assert.match(html, /<span class="lbl measured"[^>]*>same fix \(in part\)<\/span>/);
  assert.match(html, /<span class="lbl" style="background:#e11d21;[^"]*">Wrong Result<\/span>/);
  assert.doesNotMatch(html, /confirmed/);  // a confirmed bug has a mark, not a chip
  assert.match(html, /<div class="l2">.*opened 1d ago.*integrals, core.*wrong result<\/div>/);
  assert.match(html, /<span class="col pass" title="fix: [^"]*">3\/3<small>fix<\/small><\/span>/);
  assert.match(html, /2<small>PRs<\/small>/);
  assert.match(html, /5<small>comments<\/small>/);
  assert.match(html, /<span class="cnum">10<\/span>/);  // the number shown inline in the compact view
  const fixed = app.rowHTML(ROWS[2], [], now, null);
  assert.match(fixed, /No longer reproduces on SymPy master/);
  assert.doesNotMatch(fixed, /class="lbl verdict"/);
  assert.match(app.rowHTML(ROWS[3], [], now, null), /<span class="lbl verdict">usage error<\/span>/);
  const ghost = app.rowHTML(ROWS[8], [], now, null);
  assert.match(ghost, /class="row ghost"/);
  assert.match(ghost, /not analysed yet<span class="sep">·<\/span>linked from 10/);
  assert.match(ghost, /aria-label="open"/);
  for (const r of ROWS) {
    const visible = app.rowHTML(r, [], now, null).replace(/<[^>]+>/g, " ").toLowerCase();
    for (const word of ["entry", "verdict", "triaged", "named by", "wrong-result", "not-a-bug-report",
      "missing-feature", "expected-behaviour", "the model"]) {
      assert.ok(!new RegExp(`(^|[^\\w-])${word}([^\\w-]|$)`).test(visible), `${r.n}: ${word}`);
    }
  }
});
