// Tests of the list's query functions in tools/site/app.js: node --test tests/app.test.js
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const app = require("../tools/site/app.js");

function row(n, fields) {
  return Object.assign({
    n, entry: true, title: `title ${n}`, state: "open", verdict: "confirmed", reason: "", cause: "", area: [],
    symptom: [], failing: 0, checks: 1, status: "passing", fix: null, names: [], named_by: [], shares: ["none"],
    shared_text: "", fix_text: "", date: "2026-12-15", time: `20261215-1200${String(n % 100).padStart(2, "0")}`,
    checknames: [],
  }, fields);
}

const ROWS = [
  row(10, { verdict: "confirmed", area: ["integrals", "core"], symptom: ["wrong-result"], failing: 3, checks: 4,
    status: "failing", fix: "passes", names: [[99, "the zero case", ["not triaged"]], [20, "add", ["named back"]]],
    shares: ["both", "named"], reason: "integrate is wrong", checknames: ["Gaussian"], time: "20261215-090000" }),
  row(20, { verdict: "confirmed", area: ["core"], symptom: ["exception"], failing: 1, checks: 2, status: "failing",
    fix: "partial", names: [[10, "x", ["named back"]]], named_by: [[10, "add"]], shares: ["measured", "both", "named"],
    state: "closed", time: "20261215-100000" }),
  row(30, { verdict: "already-fixed", fix: null, time: "20261215-110000" }),
  row(40, { verdict: "user-error", checks: null, failing: null, status: null }),
  row(50, { verdict: "not-a-bug-report", checks: null, failing: null, status: null, title: "please add a feature" }),
  row(60, { verdict: "missing-feature", checks: null, failing: null, status: null }),
  row(70, { verdict: "unclear", checks: null, failing: null, status: null }),
  row(80, { verdict: "confirmed", fix: "none", failing: 2, checks: 2, status: "failing", symptom: ["timeout"] }),
  row(99, { entry: false, verdict: null, title: "a list of bugs", named_by: [[10, "the zero case"]], shares: ["named"],
    checks: null, failing: null, status: null, date: null, time: null }),
];
const ns = q => app.filterRows(ROWS, q).map(r => r.n);

test("the default view hides two verdicts and lists the newest issue first", () => {
  assert.deepEqual(ns(""), [99, 80, 70, 40, 30, 20, 10]);
  assert.deepEqual(ns("is:all"), [99, 80, 70, 60, 50, 40, 30, 20, 10]);
  assert.deepEqual(ns("verdict:not-a-bug-report"), [50]);  // asking for a hidden verdict shows it
  assert.deepEqual(ns("feature"), []);
  assert.deepEqual(ns("feature is:all"), [50]);
});

test("each qualifier", () => {
  assert.deepEqual(ns("verdict:confirmed"), [80, 20, 10]);
  assert.deepEqual(ns("shares:measured"), [20]);
  assert.deepEqual(ns("shares:both"), [20, 10]);
  assert.deepEqual(ns("shares:named"), [99, 20, 10]);
  assert.deepEqual(ns("shares:none"), [80, 70, 40, 30]);
  assert.deepEqual(ns("fix:passes"), [10]);
  assert.deepEqual(ns("fix:partial"), [20]);
  assert.deepEqual(ns("fix:none"), [80]);
  assert.deepEqual(ns("area:core"), [20, 10]);
  assert.deepEqual(ns("area:integrals"), [10]);
  assert.deepEqual(ns("symptom:timeout"), [80]);
  assert.deepEqual(ns("state:closed"), [20]);
  assert.deepEqual(ns("status:failing"), [80, 20, 10]);
  assert.deepEqual(ns("status:passing"), [30]);
  assert.deepEqual(ns("names:99"), [10]);
  assert.deepEqual(ns("names:10"), [20]);
});

test("or-lists, exclusion, and qualifiers combined with and", () => {
  assert.deepEqual(ns("verdict:user-error,unclear"), [70, 40]);
  assert.deepEqual(ns("-verdict:confirmed"), [99, 70, 40, 30]);
  assert.deepEqual(ns("verdict:confirmed -area:integrals"), [80, 20]);
  assert.deepEqual(ns("verdict:confirmed status:failing fix:passes,none"), [80, 10]);
  assert.deepEqual(ns("shares:named,measured"), [99, 20, 10]);
});

test("free text: number, title, reason, check names, named issues; - excludes", () => {
  assert.deepEqual(ns("99"), [99, 10]);  // the named-only row and the entry that names it
  assert.deepEqual(ns("integrate"), [10]);
  assert.deepEqual(ns("gaussian"), [10]);
  assert.deepEqual(ns("bugs"), [99]);
  assert.deepEqual(ns("verdict:confirmed -gaussian"), [80, 20]);
  assert.deepEqual(ns('"a list"'), [99]);
});

test("named-only rows", () => {
  const r = app.filterRows(ROWS, "99")[0];
  assert.equal(r.entry, false);
  assert.deepEqual(ns("verdict:confirmed 99"), [10]);  // a qualifier on entries leaves named-only rows out
  assert.deepEqual(ns("status:failing,passing"), [80, 30, 20, 10]);
});

test("sorts", () => {
  assert.deepEqual(ns("sort:triaged verdict:confirmed,already-fixed"), [80, 30, 20, 10]);
  assert.deepEqual(ns("sort:shared shares:named"), [20, 10, 99]);
  assert.deepEqual(ns("sort:failing status:failing"), [10, 80, 20]);
  assert.deepEqual(ns("sort:newest verdict:confirmed"), [80, 20, 10]);
});

test("parsing, warnings and serializing", () => {
  const st = app.parseQuery('verdict:confirmed,unclear -area:core "two words" -foo is:all sort:shared');
  assert.deepEqual(st.filters.verdict, { inc: ["confirmed", "unclear"], exc: [] });
  assert.deepEqual(st.filters.area, { inc: [], exc: ["core"] });
  assert.deepEqual(st.text, [{ neg: false, s: "two words" }, { neg: true, s: "foo" }]);
  assert.equal(st.all, true);
  assert.equal(st.sort, "shared");
  assert.equal(app.serialize(st), 'verdict:confirmed,unclear -area:core is:all sort:shared "two words" -foo');
  assert.deepEqual(app.parseQuery("verdict:bogus sort:size is:x").warnings,
    ['Unknown value "bogus" for verdict:', 'Unknown sort "size"', 'Unknown value "x" for is:']);
  assert.deepEqual(app.parseQuery("http://x").text, [{ neg: false, s: "http://x" }]);
});

test("toggling a value, and the tabs", () => {
  assert.equal(app.toggle("", "verdict", "confirmed"), "verdict:confirmed");
  assert.equal(app.toggle("verdict:confirmed", "verdict", "unclear"), "verdict:confirmed,unclear");
  assert.equal(app.toggle("verdict:confirmed", "verdict", "confirmed"), "");
  assert.equal(app.toggle("-verdict:unclear", "verdict", "unclear"), "verdict:unclear");
  assert.equal(app.toggle("foo", "is", "all"), "is:all foo");
  assert.equal(app.toggle("is:all", "is", "all"), "");
  assert.equal(app.toggle("", "sort", "failing"), "sort:failing");
  assert.ok(app.same("fix:passes  ", "fix:passes"));
  const counts = app.TABS.map(([, q]) => app.filterRows(ROWS, q).length);
  assert.deepEqual(counts, [3, 1, 1, 1, 1]);  // shares a cause, fix passes, now passing, not a bug, needs a decision
});

test("shares:names and shares:named-by, fix:nothing", () => {
  const rows = [
    row(1, { names: [[2, "p", []]], shares: ["names", "named"] }),
    row(2, { named_by: [[1, "p"]], shares: ["named-by", "named"] }),
    row(3, { fix: "nothing" }),
  ];
  assert.deepEqual(app.filterRows(rows, "shares:names").map(r => r.n), [1]);
  assert.deepEqual(app.filterRows(rows, "shares:named-by").map(r => r.n), [2]);
  assert.deepEqual(app.filterRows(rows, "shares:named").map(r => r.n), [2, 1]);
  assert.deepEqual(app.filterRows(rows, "fix:nothing").map(r => r.n), [3]);
  assert.deepEqual(app.parseQuery("fix:nothing shares:named-by").warnings, []);
});

test("the verdict menu counts the hidden verdicts too", () => {
  const st = app.parseQuery("");
  const count = v => ROWS.filter(r => app.matches(r, st, "verdict") && r.verdict === v).length;
  assert.equal(count("not-a-bug-report"), 1);
  assert.equal(count("missing-feature"), 1);
  assert.equal(ROWS.filter(r => app.matches(r, st, "area") && r.verdict === "missing-feature").length, 0);
});

test("highlighting finds words in the text and escapes the pieces", () => {
  assert.equal(app.highlight("0 < x < 1", ["lt"]), "0 &lt; x &lt; 1");
  assert.equal(app.highlight("0 < xy & y", ["xy"]), "0 &lt; <mark>xy</mark> &amp; y");
  assert.equal(app.highlight("A <b>bold</b> AB", ["ab"]), "A &lt;b&gt;bold&lt;/b&gt; <mark>AB</mark>");
  assert.equal(app.highlight("a.b", ["."]), "a.b");  // one-letter words are not marked
  assert.equal(app.highlight("x(1)+x(1)", ["(1)"]), "x<mark>(1)</mark>+x<mark>(1)</mark>");
  assert.equal(app.highlight(null, ["ab"]), "");
});
