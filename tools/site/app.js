// The catalogue's list: search, filters, tabs, two views and a detail pane. Plain JavaScript, no dependencies.
// The pure functions at the top (query parsing, matching, sorting, and the pieces of a row) are tested with
// `node --test`; the rest runs only in a browser, on the data that build_site.py embeds in index.html.
"use strict";

const HIDDEN = ["not-a-bug-report", "missing-feature"];
// The words shown for the stored values.
const TYPE_OF = { confirmed: "confirmed-bug", "already-fixed": "already-fixed", "cannot-reproduce": "could-not-reproduce",
  "user-error": "usage-error", "expected-behaviour": "works-as-intended", unclear: "needs-decision",
  "missing-feature": "feature-request", "not-a-bug-report": "question" };
const TYPE_TEXT = { "confirmed-bug": "confirmed bug", "already-fixed": "already fixed",
  "could-not-reproduce": "could not reproduce", "usage-error": "usage error", "works-as-intended": "works as intended",
  "needs-decision": "needs a maintainer's decision", "feature-request": "feature request",
  question: "not a bug report" };
const FAILS_OF = { "wrong-result": "wrong", exception: "exception", timeout: "hang" };
const FAILS_TEXT = { wrong: "wrong result", exception: "raises an exception", hang: "hangs" };
// Two independent chips: the analyses' judgement (outlined) and what running the tests measured (filled).
const CLAIM_CHIPS = { duplicate: "likely duplicate", "same-cause": "related root cause" };
const FIX_CHIPS = { yes: "same fix", part: "same fix (in part)" };
const QUALIFIERS = {
  type: { label: "Assessment", values: Object.keys(TYPE_TEXT), test: (r, v) => TYPE_OF[r.verdict] === v },
  claim: { label: "Judgement", values: ["duplicate", "same-cause", "none"],
    test: (r, v) => (v === "none" ? !r.claim : r.claim === v) },
  // samefix:no means compared with the other issues and no shared fix found; never compared matches none.
  samefix: { label: "Same fix", values: ["yes", "part", "no"], test: (r, v) => r.samefix === v },
  shares: { label: "Shared cause", values: ["measured", "both", "names", "named-by", "named", "none"],
    test: (r, v) => r.shares.includes(v) },
  fix: { label: "Fix", values: ["passes", "partial", "nothing", "none"], test: (r, v) => r.fix === v },
  module: { label: "Module", values: null, test: (r, v) => r.area.includes(v) },
  label: { label: "Label", values: null, test: (r, v) => r.labels.some(l => l[0].toLowerCase() === v) },
  fails: { label: "Fails", values: ["wrong", "exception", "hang"],
    test: (r, v) => r.symptom.some(k => FAILS_OF[k] === v) },
  state: { label: "State", values: ["open", "closed"], test: (r, v) => r.state === v },
  tests: { label: "Tests", values: ["failing", "passing"], test: (r, v) => r.status === v },
  has: { label: "Has", values: ["pr"], test: (r) => r.prs > 0 },
  no: { label: "No", values: ["pr"], test: (r) => r.prs === 0 },
  links: { label: "Linked with", values: null, test: (r, v) => (r.linked || []).some(n => String(n) === v) },
  // The marks left of the title: shown at all (yes), filled (confirmed), or absent (no).
  // The duplicate mark means the issue could be closed as a duplicate (a link covers all of it); "part" and
  // "unknown" are duplicate links that cover a part of it or do not say how much, "contradicted" one that the tests
  // contradict (they all count as related).
  duplicate: { label: "Duplicate mark", values: ["yes", "confirmed", "whole", "part", "unknown", "contradicted", "no"],
    test: (r, v) => (v === "whole" ? !!r.dup : ["part", "unknown", "contradicted"].includes(v) ? (r.dup_extents || []).includes(v) : markIs(r.dup, v)) },
  // Rows whose whole-issue duplicate links are all matches against reports that list many separate defects
  // (long_reports.txt in the repository).
  longreport: { label: "Long reports", values: ["yes", "no"], test: (r, v) => !!r.dup_long === (v === "yes") },
  related: { label: "Related mark", values: ["yes", "confirmed", "no"], test: (r, v) => markIs(r.rel, v) },
  cites: { label: "Cites", values: null, test: (r, v) => (r.cites || []).some(c => String(c[0]) === v) },
};
// Old qualifier names and values, still understood so that shared links keep working.
const ALIASES = { verdict: "type", area: "module", symptom: "fails", status: "tests", names: "links", is: "show" };
const VALUE_ALIASES = { type: TYPE_OF, fails: FAILS_OF };
const STRENGTH = r => (r.samefix === "yes" ? 4 : r.samefix === "part" ? 2 : 0) + (r.claim === "duplicate" ? 3 : r.claim ? 1 : 0);
const SORTS = {
  opened: ["Newest", (a, b) => b.n - a.n],
  comments: ["Most commented", (a, b) => (b.comments || 0) - (a.comments || 0) || b.n - a.n],
  analysed: ["Recently analysed", (a, b) => (b.time || "").localeCompare(a.time || "") || b.n - a.n],
  links: ["Most linked", (a, b) => b.dups - a.dups || STRENGTH(b) - STRENGTH(a) || b.n - a.n],
  failing: ["Most failing tests", (a, b) => (b.failing || 0) - (a.failing || 0) || b.n - a.n],
  confirmed: ["Confirmed by a fix first", (a, b) => (b.dup === "confirmed") - (a.dup === "confirmed") || b.n - a.n],
};
const SORT_ALIASES = { newest: "opened", shared: "links", duplicates: "links", triaged: "analysed" };
const markIs = (state, v) => (v === "yes" ? !!state : v === "no" ? !state : state === v);
// The list opens on the likely duplicates (issues that could be closed as one), without matches against reports
// that list many separate defects, confirmed first; "All issues" is an explicit query, so that links to it keep
// working.
const DUPLICATES = "duplicate:yes longreport:no sort:confirmed";
const ALL_ISSUES = "show:issues";
const NO_DUPLICATES = "No duplicate link covers a whole issue yet, so all issues are shown.";
const LONG_TEXT = "matches against reports that list many separate defects";
// The query of an empty address: the likely duplicates (also when all of them are matches against reports that list
// many separate defects: the view then says so, with the control to show them), or all issues when no row has the
// duplicate mark.
const homeQuery = rows => (filterRows(rows, "duplicate:yes").length ? DUPLICATES : ALL_ISSUES);
const TABS = [
  ["All issues", ALL_ISSUES],
  ["Likely duplicates", DUPLICATES, ["dup", "judged"]],
  ["Open", "state:open"],
  ["Closed", "state:closed"],
  ["Same or related root cause", "related:yes", ["rel", "judged"]],
  ["Same fix", "samefix:yes", ["rel", "confirmed"]],
];
// More preset views, in a menu of their own.
const VIEWS = [
  ["Reproduces on SymPy master", "tests:failing type:confirmed-bug,already-fixed"],
  ["Fix passes", "fix:passes"],
  ["No longer reproduces", "tests:passing type:confirmed-bug,already-fixed"],
  ["Judged not a bug", "type:usage-error,works-as-intended,could-not-reproduce"],
  ["Needs a maintainer's decision", "type:needs-decision"],
];
const MENUS = ["type", "module", "label"];

// A token runs to the next whitespace outside quotes: label:"wrong result",integrals is one token.
function tokenize(q) {
  return String(q || "").match(/(?:[^\s"]+|"[^"]*"?)+/g) || [];
}

// The values of a qualifier, split on commas outside quotes, without the quotes.
const splitValues = v => (v.match(/(?:[^,"]+|"[^"]*"?)+/g) || []).map(x => x.replace(/"/g, "").trim().toLowerCase())
  .filter(Boolean);

// A query: qualifiers (key:a,b means a or b; -key:a excludes; different keys combine with and; a value with a
// space in quotes), show:all, sort:<name>, and free text (a leading - excludes the word).
// `spec` says which qualifiers and sorts a list has: ISSUES (the default) or FIXES.
function parseQuery(q, spec) {
  spec = spec || ISSUES;
  const st = { filters: {}, text: [], all: false, sort: spec.defaultSort, warnings: [] };
  for (const tok of tokenize(q)) {
    const m = tok.match(/^(-?)([a-z]+):(.*)$/i);
    const key = m && (spec.aliases[m[2].toLowerCase()] || m[2].toLowerCase());
    if (m && (spec.qualifiers[key] || key === "show" || key === "sort")) {
      const neg = m[1] === "-";
      const vals = splitValues(m[3]);
      for (const raw of vals) {
        const v = (spec.valueAliases[key] && spec.valueAliases[key][raw]) || raw;
        if (key === "show") {
          if (v === "all") st.all = !neg; else if (v === "issues") st.issues = !neg; else st.warnings.push(`Unknown value "${v}" for show:`);
        } else if (key === "sort") {
          const s = spec.sortAliases[v] || v;
          if (spec.sorts[s]) st.sort = s; else st.warnings.push(`Unknown sort "${v}"`);
        } else if (spec.qualifiers[key].values && !spec.qualifiers[key].values.includes(v)) {
          st.warnings.push(`Unknown value "${v}" for ${key}:`);
        } else {
          const f = st.filters[key] || (st.filters[key] = { inc: [], exc: [] });
          const slot = neg ? f.exc : f.inc;
          if (!slot.includes(v)) slot.push(v);
        }
      }
    } else {
      const neg = tok.length > 1 && tok[0] === "-";
      const s = (neg ? tok.slice(1) : tok).replace(/"/g, "").toLowerCase();
      if (s) st.text.push({ neg, s });
    }
  }
  return st;
}

const quoteValue = v => (/[\s"]/.test(v) ? `"${v.replace(/"/g, "")}"` : v);

function serialize(st, spec) {
  spec = spec || ISSUES;
  const parts = [];
  for (const key of Object.keys(spec.qualifiers)) {
    const f = st.filters[key];
    if (!f) continue;
    if (f.inc.length) parts.push(`${key}:${f.inc.map(quoteValue).join(",")}`);
    if (f.exc.length) parts.push(`-${key}:${f.exc.map(quoteValue).join(",")}`);
  }
  if (st.issues) parts.push("show:issues");
  if (st.all) parts.push("show:all");
  if (st.sort !== spec.defaultSort) parts.push(`sort:${st.sort}`);
  for (const t of st.text) parts.push((t.neg ? "-" : "") + (/\s/.test(t.s) ? `"${t.s}"` : t.s));
  return parts.join(" ");
}

function haystack(r) {
  return [r.n, r.title, r.reason, r.cause, ...(r.checknames || []), ...r.names.map(x => x[0]),
    ...r.named_by.map(x => x[0]), ...(r.linked || []), ...(r.cites || []).map(x => x[0])].join("\n").toLowerCase();
}

// Whether row r matches the parsed query; `skip` ignores one qualifier (for the counts in its menu).
// The assessment menu also ignores the default hiding of two assessments, so that it counts them.
function matches(r, st, skip, spec) {
  spec = spec || ISSUES;
  if (spec.hidden && skip !== spec.hiddenSkip && !st.all && spec.hidden(r, st)) return false;
  for (const key of Object.keys(st.filters)) {
    if (key === skip) continue;
    const f = st.filters[key], test = v => spec.qualifiers[key].test(r, v);
    if (f.inc.length && !f.inc.some(test)) return false;
    if (f.exc.some(test)) return false;
  }
  if (st.text.length) {
    const hay = r._hay || (r._hay = spec.haystack(r));
    for (const t of st.text) if (hay.includes(t.s) === t.neg) return false;
  }
  return true;
}

function filterRows(rows, q, spec) {
  spec = spec || ISSUES;
  const st = typeof q === "string" ? parseQuery(q, spec) : q;
  return rows.filter(r => matches(r, st, undefined, spec)).sort(spec.sorts[st.sort][1]);
}

// Turn one qualifier value on or off in a query string.
function toggle(q, key, value, spec) {
  spec = spec || ISSUES;
  const st = parseQuery(q, spec);
  if (key === "sort") {
    st.sort = value;
  } else if (key === "show") {
    st.all = !st.all;
  } else {
    value = value.toLowerCase();
    const f = st.filters[key] || (st.filters[key] = { inc: [], exc: [] });
    if (f.inc.includes(value)) f.inc = f.inc.filter(v => v !== value);
    else { f.inc.push(value); f.exc = f.exc.filter(v => v !== value); }
  }
  return serialize(st, spec);
}

const same = (a, b, spec) => serialize(parseQuery(a, spec), spec) === serialize(parseQuery(b, spec), spec);

const escapeHTML = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

// The text as HTML with the search words marked: matches are found in the text itself, then each piece is escaped.
function highlight(text, words) {
  text = String(text ?? "");
  words = words.filter(w => w.length > 1);
  if (!words.length) return escapeHTML(text);
  const re = new RegExp(words.map(w => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|"), "gi");
  let out = "", last = 0, m;
  while ((m = re.exec(text))) {
    out += escapeHTML(text.slice(last, m.index)) + "<mark>" + escapeHTML(m[0]) + "</mark>";
    last = m.index + m[0].length;
  }
  return out + escapeHTML(text.slice(last));
}

// A title as HTML: `backtick spans` as code, search words marked.
function titleHTML(title, words) {
  return String(title ?? "").split(/(`[^`]+`)/).map((piece, i) =>
    i % 2 ? `<code>${highlight(piece.slice(1, -1), words)}</code>` : highlight(piece, words)).join("");
}

// "8h ago", "2d ago", or the date for older issues; `now` is a Date.
function relativeDate(iso, now) {
  const then = new Date(iso);
  if (!iso || isNaN(then)) return "";
  const minutes = Math.max(0, Math.round((now - then) / 60000));
  if (minutes < 60) return `${Math.max(1, minutes)}m ago`;
  if (minutes < 60 * 24) return `${Math.round(minutes / 60)}h ago`;
  if (minutes < 60 * 24 * 30) return `${Math.round(minutes / 60 / 24)}d ago`;
  const date = then.toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "UTC" });
  return then.getUTCFullYear() === now.getUTCFullYear() ? `on ${date}` : `on ${date}, ${then.getUTCFullYear()}`;
}

// The style of a label chip: its colour as background, with black or white text; nothing for a colour that is
// not six hex digits (the colour is tracker-written text).
function labelStyle(color) {
  if (typeof color !== "string" || !/^[0-9a-f]{6}$/i.test(color)) return "";
  const [r, g, b] = [0, 2, 4].map(i => parseInt(color.slice(i, i + 2), 16));
  const light = 0.299 * r + 0.587 * g + 0.114 * b > 150;
  return `background:#${color.toLowerCase()};color:${light ? "#1f2328" : "#ffffff"};border-color:transparent`;
}

const STATE_ICONS = {
  open: '<svg class="sticon open" viewBox="0 0 16 16" width="16" height="16" aria-label="open" role="img"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="8" cy="8" r="1.75" fill="currentColor"/></svg>',
  closed: '<svg class="sticon closed" viewBox="0 0 16 16" width="16" height="16" aria-label="closed" role="img"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5.2 8.2l1.9 1.9 3.7-3.9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  unknown: '<svg class="sticon unknown" viewBox="0 0 16 16" width="16" height="16" aria-label="state unknown" role="img"><path d="M4.5 8h7" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
};
// The mark of a label that SymPy's tracker carries (not ours).
const TAG = '<svg class="tag" viewBox="0 0 16 16" width="10" height="10" aria-hidden="true"><path d="M2 2h5.5L14 8.5 8.5 14 2 7.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="5" cy="5" r="1.2" fill="currentColor"/></svg>';
// A check when an issue's tests still fail on SymPy master; an X when they all pass there now.
const REPRO_MARKS = {
  yes: '<svg class="mark repro" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="Reproduces on SymPy master"><title>Reproduces on SymPy master</title><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  "no-longer": '<svg class="mark gone" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="No longer reproduces on SymPy master"><title>No longer reproduces on SymPy master</title><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
};

// The marks of links between issues (as in build_site.py): a duplicate (two overlapping squares) and a related
// issue (two links of a chain); outlined for an analysis's judgement, filled (on a solid square) when a fix confirms it.
const LINK_GLYPHS = {
  dup: '<path d="M4.5 11H3a1.5 1.5 0 0 1-1.5-1.5V3A1.5 1.5 0 0 1 3 1.5h6.5A1.5 1.5 0 0 1 11 3v1.5"/><rect x="5" y="5" width="9.5" height="9.5" rx="1.5"/>',
  rel: '<g transform="rotate(-45 8 8)"><rect x="0.6" y="5.6" width="8.6" height="4.8" rx="2.4"/><rect x="6.8" y="5.6" width="8.6" height="4.8" rx="2.4"/></g>',
};
function linkIcon(kind, state, tip) {
  if (!state) return '<span class="mark"></span>';
  const glyph = state === "judged" ? `<g fill="none" stroke="currentColor" stroke-width="1.5">${LINK_GLYPHS[kind]}</g>`
    : `<rect width="16" height="16" rx="3.5" fill="currentColor"/><g class="inner" fill="none" stroke-width="2.2" transform="translate(2.4 2.4) scale(.7)">${LINK_GLYPHS[kind]}</g>`;
  const label = tip ? ` role="img" aria-label="${escapeHTML(tip)}"><title>${escapeHTML(tip)}</title>` : ' aria-hidden="true">';
  return `<svg class="mark ${kind} ${state === "judged" ? "judged" : "confirmed"}" viewBox="0 0 16 16" width="16" height="16"${label}${glyph}</svg>`;
}

// The query under which the row with this key is shown: the query itself when it shows the row; else the query
// with show:all, show:all alone, or no query, the first that shows it.
function revealQuery(rows, query, key, spec, keyOf) {
  const showing = q => filterRows(rows, q, spec).some(r => keyOf(r) === key);
  return [query, `${query} show:all`.trim(), "show:all", ""].find(showing) ?? "";
}

// For an address with no query that names one row: the home view when it shows the row, else all issues, else
// all issues with feature requests and questions.
function fragmentQuery(rows, home, key, spec, keyOf) {
  return [home, ALL_ISSUES, "show:all"].find(q => filterRows(rows, q, spec).some(r => keyOf(r) === key)) || home;
}

// How many feature requests and questions the query would add with show:all.
function hiddenExtra(rows, query, spec) {
  return filterRows(rows, toggle(query, "show", "all", spec), spec).length - filterRows(rows, query, spec).length;
}

// The issue to keep open in the detail pane: the selected one while it is in the list shown, else none.
const keepSelected = (n, shown, key) => (n !== null && shown.some(r => (key ? key(r) : r.n) === n) ? n : null);

// The top of the detail pane: no assessment here (the page below shows it once).
function paneBarHTML(r) {
  const gone = r.repro === "no-longer" ? ` <span class="gone-note">${REPRO_MARKS["no-longer"]} no longer reproduces on SymPy master</span>` : "";
  return `<div class="dbar"><span class="grow">Issue ${r.n}${gone}</span>${r.entry ? `<a class="btn" href="${r.n}.html">Open page</a>` : ""}
    <button type="button" class="btn" data-close="1">Close <span class="kbd">Esc</span></button></div>`;
}

// The detail of an issue that has no analysis of its own; `byN` maps numbers to rows.
// Another issue: its text linked to the SymPy issue, "(closed)" when asked, then a small link to its analysis
// here when there is one.
function issueRef(n, html, analysed, closed) {
  return `<a href="https://github.com/sympy/sympy/issues/${Number(n)}">${html}</a>` + (closed ? " (closed)" : "") +
    (analysed ? ` <span class="analysis">(<a href="${Number(n)}.html">analysis</a>)</span>` : "");
}

// The parts of a link (as in build_site.py): each part, then its quote (or "this part") linked to the passage on
// GitHub. The part comes as HTML, escaped by build_site.py with its citations linked; the URL was built there from
// the number and the encoded quote.
function passagesHTML(items) {
  const esc = escapeHTML;
  const html = items.map(([part, quote, url]) => part + (url && quote ? `, beginning <a href="${esc(url)}">"${esc(quote)}"</a>`
    : url ? ` (<a href="${esc(url)}">this part</a>)` : "")).join("; ");
  return html.endsWith(".") ? html : html + ".";
}

function namedOnlyHTML(r, byN) {
  const esc = escapeHTML, issueUrl = `https://github.com/sympy/sympy/issues/${r.n}`;
  const title = n => (byN.get(n) && byN.get(n).title ? ": " + esc(byN.get(n).title) : "");
  return `<h1>Issue ${r.n}${r.title ? ": " + esc(r.title) : ""}</h1>
    <p><a href="${issueUrl}">SymPy issue ${r.n}</a> on GitHub${r.state ? ` (${esc(r.state)})` : ""}. Not analysed yet.</p>
    <h2>Duplicates and related issues</h2>
    <ul class="links">${r.named_by.flatMap(([a, part, kind, items, tool]) => {
      items = items || [[esc(part), null, null, kind === "duplicate" ? "whole" : null, null]];
      // Whose judgement: the tool that made the analysis of issue a (older data does not say).
      const who = tool ? `${esc(tool)}'s judgement` : "the judgement of that analysis";
      const ref = issueRef(a, `issue ${a}${title(a)}`, true, byN.get(a) && byN.get(a).state === "closed");
      // A duplicate covers the whole of this issue, or only a part of it (then it is not a duplicate of this one).
      if (kind !== "duplicate") return [`<li>The analysis of ${ref} lists this issue as having the same or related root cause (${who}, not measured): ${passagesHTML(items)}</li>`];
      // The sentence comes built by build_site.py (as on the issue pages); older data falls back to these.
      return items.map(it => (it[5] ? `<li>${it[5]}</li>` : it[3] === "in-part" ? `<li>The analysis of ${ref} says ${it[4] || "it"} duplicates part of this issue: ${passagesHTML([it])}</li>`
        : `<li>The analysis of ${ref} lists this issue as a likely duplicate (${who}, not measured): ${passagesHTML([it])}</li>`));
    }).join("")}</ul>`;
}

// "issue 123, 456 and pull request 21634 and #789", each number a link to SymPy's tracker, built from the numbers
// only; a number not known to be an issue or a pull request is a neutral #N (GitHub redirects a pull request).
// A cited issue that the catalogue has analysed is followed by a link to its analysis.
function citesHTML(cites) {
  const link = ([n, kind, analysed], text) => `<a href="https://github.com/sympy/sympy/${kind === "pull" ? "pull" : "issues"}/${Number(n)}">${text}</a>` +
    (analysed ? ` <span class="analysis">(<a href="${Number(n)}.html">analysis</a>)</span>` : "");
  const groups = [["issue", cites.filter(c => c[1] === "issue")], ["pull request", cites.filter(c => c[1] === "pull")],
    ["", cites.filter(c => c[1] !== "issue" && c[1] !== "pull")]];
  return groups.filter(([, list]) => list.length).map(([word, list]) =>
    (word ? `${word} ` : "") + list.map(c => link(c, `${word ? "" : "#"}${Number(c[0])}`)).join(", ")).join(" and ");
}

// The issue's number at the start of the title line: one click to the issue on GitHub (num_html and EXT_ICON in
// build_site.py, for the tables without JavaScript).
const EXT = '<svg class="ext" viewBox="0 0 16 16" width="11" height="11" aria-hidden="true"><path d="M9.5 2.5h4v4M13.5 2.5 7.5 8.5M11.5 9.5v3a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1h3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function numHTML(n, words) {
  return `<a class="inum" href="https://github.com/sympy/sympy/issues/${Number(n)}" aria-label="open issue ${Number(n)} on GitHub" title="Open issue ${Number(n)} on GitHub">#${highlight(String(n), words)}${EXT}</a>`;
}

// The HTML of one row of the list; `now` is a Date, `words` the search words to mark.
function rowHTML(r, words, now, selected, opts = {}) {
  const esc = escapeHTML, sep = '<span class="sep">·</span>';
  const issueUrl = `https://github.com/sympy/sympy/issues/${r.n}`;
  const chips = [];
  for (const [name, color] of r.labels) chips.push(`<span class="lbl tracker" style="${labelStyle(color)}" title="Label on the SymPy issue">${TAG}${esc(name)}</span>`);
  // Confirmed bugs and already-fixed issues carry a mark instead; other assessments a short chip.
  if (r.verdict && !r.repro && r.verdict !== "confirmed") chips.push(`<span class="lbl verdict">${esc(TYPE_TEXT[TYPE_OF[r.verdict]])}</span>`);
  const opened = r.created ? `<span title="${esc(r.created.slice(0, 10))}">opened ${esc(relativeDate(r.created, now))}</span>` : "";
  const meta = [];
  if (opened) meta.push(opened);
  const dupLine = !!(opts.dupView && r.dup_line);
  if (dupLine) meta.push(`<span class="dupline">${r.dup_line}</span>`);
  // A row without tests says why the issue is worth reading, and what the reason cites.
  if (r.gist) meta.push(`<span class="gist">${highlight(r.gist, words)}</span>`);
  if (r.gist && r.cites && r.cites.length) meta.push(`<span class="cites">cites ${citesHTML(r.cites)}</span>`);
  if (!r.entry) {
    meta.push("not analysed yet");
    // Beside the duplicate line, the full list of sources is left to the pane.
    if (r.named_by.length && !dupLine) meta.push(`linked from ${[...new Set(r.named_by.map(x => x[0]))].map(a => issueRef(a, highlight(String(a), words), true)).join(", ")}`);
  } else {
    if (r.area.length) meta.push(esc(r.area.join(", ")));
    if (r.symptom.length) meta.push(esc(r.symptom.map(k => FAILS_TEXT[FAILS_OF[k]]).join(", ")));
  }
  const [fn, fm] = r.fix_score || [];
  const cols = [
    [r.dups || "", "linked", `${r.dups} linked issue${r.dups === 1 ? "" : "s"}: linked by an analysis or by a fix`, ""],
    [r.fix_score ? `${fn}/${fm}` : "", "tests fixed",
      `${r.tool ? `${r.tool}'s ` : "The "}${r.fixes > 1 ? "best fix" : "fix"} makes ${fn} of this issue's ${fm} failing tests pass`, r.fix === "passes" ? " pass" : ""],
    [r.prs || "", r.prs === 1 ? "PR" : "PRs", `${r.prs} linked pull request${r.prs === 1 ? "" : "s"}, ${r.prs_open} open`, ""],
    [r.comments || "", "comments", `${r.comments} comment${r.comments === 1 ? "" : "s"}`, ""],
  ].map(([value, label, tip, cls]) => value === "" ? `<span class="col empty" aria-hidden="true"></span>` :
    `<span class="col${cls}" title="${esc(tip)}" aria-label="${esc(tip)}">${esc(String(value))}<small>${esc(label)}</small></span>`).join("");
  return `<li class="row${r.entry ? "" : " ghost"}${selected !== null && String(r.n) === String(selected) ? " sel" : ""}" data-n="${r.n}" data-key="${r.n}">` +
    `<span class="marks">${STATE_ICONS[r.state] || STATE_ICONS.unknown}${REPRO_MARKS[r.repro] || '<span class="mark"></span>'}` +
    `${linkIcon("dup", r.dup, r.dup_tip)}${linkIcon("rel", r.rel, r.rel_tip)}</span>` +
    `<div class="rmain"><div class="l1">${numHTML(r.n, words)}<a class="row-title" href="${r.entry ? `${r.n}.html` : issueUrl}">` +
    `${titleHTML(r.title || `Issue ${r.n}`, words)}</a><span class="chips">${chips.join("")}</span></div>` +
    `<div class="l2">${meta.join(sep)}</div></div><div class="rcols">${cols}</div></li>`;
}


// The issues list: its qualifiers, sorts and default hiding.
const ISSUES = {
  qualifiers: QUALIFIERS, aliases: ALIASES, valueAliases: VALUE_ALIASES, sorts: SORTS, sortAliases: SORT_ALIASES,
  defaultSort: "opened", haystack, hiddenSkip: "type",
  hidden: (r, st) => HIDDEN.includes(r.verdict) && !(st.filters.type ? st.filters.type.inc : []).includes(TYPE_OF[r.verdict]),
};

/* ------------------------------------------------------------------ the fixes list */

const yes = v => v === "yes";
const FIX_QUALIFIERS = {
  // A renamed file counts under its old and its new path.
  file: { label: "File", values: null, test: (r, v) => (r.paths || r.files).some(p => p.toLowerCase().startsWith(v)) },
  module: { label: "Module", values: null, test: (r, v) => r.modules.includes(v) },
  issue: { label: "Issue", values: null, test: (r, v) => String(r.n) === v },
  passes: { label: "Tests fixed", values: ["all", "some", "none", "pending"], test: (r, v) => r.passes === v },
  also: { label: "Makes tests of another issue pass", values: ["yes", "no"], test: (r, v) => r.also === yes(v) },
  touches: { label: "Touches", values: ["tests", "source-only"], test: (r, v) => r.tests_files === (v === "tests") },
  combined: { label: "Combined", values: ["yes", "no"], test: (r, v) => r.combined === yes(v) },
  overlap: { label: "Shares files with another issue's fix", values: ["yes", "no"], test: (r, v) => (r.overlap.length > 0) === yes(v) },
};
const size = r => r.added + r.removed;
const ownShare = r => (r.tests && r.tests[1] ? r.tests[0] / r.tests[1] : -1);
const FIX_SORTS = {
  newest: ["Newest issue", (a, b) => b.n - a.n || a.name.localeCompare(b.name)],
  smallest: ["Smallest", (a, b) => size(a) - size(b) || b.n - a.n],
  largest: ["Largest", (a, b) => size(b) - size(a) || b.n - a.n],
  tests: ["Most of its tests pass", (a, b) => ownShare(b) - ownShare(a) || b.n - a.n],
  others: ["Fixes most other issues", (a, b) => b.others.length - a.others.length || b.n - a.n],
};
const FIX_TABS = [
  ["All", ""],
  ["Makes all tests pass", "passes:all"],
  ["Makes tests of another issue pass", "also:yes"],
  ["Shares files with another issue's fix", "overlap:yes"],
];
// What free text searches: the issue, the fix's name and first line, its files, and (once fetched) its whole
// description and the patch's added and removed lines.
const fixHaystack = r => [r.n, r.title, r.name, r.line, ...(r.paths || r.files), r.text || ""].join("\n").toLowerCase();
const FIXES = { qualifiers: FIX_QUALIFIERS, aliases: {}, valueAliases: {}, sorts: FIX_SORTS, sortAliases: {},
  defaultSort: "newest", haystack: fixHaystack, hidden: null };

// The HTML of one row of the fixes list.
function fixRowHTML(r, words, now, selected) {
  const esc = escapeHTML, sep = '<span class="sep">·</span>';
  const chips = [];
  // In a chip, an issue number links to the SymPy issue only; the fix's page has the links to the analyses.
  const refs = ns => ns.map(n => issueRef(n, esc(String(n)), false)).join(", ");
  if (r.others.length) chips.push(`<span class="lbl measured" title="Measured by running the tests">makes tests of ${refs(r.others.map(o => o[0]))} pass</span>`);
  if (r.overlap.length) chips.push(`<span class="lbl verdict" title="A fix for another issue changes some of the same files">shares files with fixes for ${refs(r.overlap)}</span>`);
  if (r.combined) chips.push('<span class="lbl verdict" title="All of the issue\'s fixes together">combined</span>');
  const meta = [titleHTML(r.title || `Issue ${r.n}`, words)];
  meta.push(highlight(r.files.length > 2 ? `${r.files.length} files in ${r.modules.join(", ")}` : r.files.join(", "), words));
  const [own, failed] = r.tests || [];
  const cols = [
    [`+${r.added} −${r.removed}`, "lines", `${r.added} lines added, ${r.removed} removed`, ""],
    [r.tests ? `${own}/${failed}` : r.passes === "pending" ? "…" : "", "tests fixed",
      r.tests ? `${r.tool ? `${r.tool}'s fix` : "The fix"} makes ${own} of its issue's ${failed} failing tests pass` : "test results pending", r.passes === "all" ? " pass" : ""],
    [r.others.length || "", "other issues", `makes failing tests of ${r.others.length} other issue${r.others.length === 1 ? "" : "s"} pass`, ""],
    [r.files.length, r.files.length === 1 ? "file" : "files", r.files.join(", "), ""],
  ].map(([value, label, tip, cls]) => value === "" ? '<span class="col empty" aria-hidden="true"></span>' :
    `<span class="col${cls}" title="${esc(tip)}" aria-label="${esc(tip)}">${esc(String(value))}<small>${esc(label)}</small></span>`).join("");
  return `<li class="row fixrow${r.id === selected ? " sel" : ""}" data-key="${esc(r.id)}"><span class="marks"></span>` +
    `<div class="rmain"><div class="l1">${numHTML(r.n, words)}<a class="row-title" href="${esc(r.page)}"><code>${highlight(r.name, words)}</code> ` +
    `${highlight(r.line, words)}</a><span class="chips">${chips.join("")}</span></div>` +
    `<div class="l2">${meta.join(sep)}</div></div><div class="rcols">${cols}</div></li>`;
}

if (typeof module !== "undefined") {
  module.exports = { HIDDEN, QUALIFIERS, SORTS, TABS, VIEWS, CLAIM_CHIPS, FIX_CHIPS, TYPE_OF, TYPE_TEXT, paneBarHTML,
    namedOnlyHTML, splitValues, keepSelected, parseQuery, serialize, matches, filterRows, toggle, same,
    tokenize, highlight, escapeHTML, titleHTML, relativeDate, labelStyle, rowHTML, ISSUES, FIXES, FIX_TABS,
    fixRowHTML, textNote, citesHTML, linkIcon, issueRef, passagesHTML,
    revealQuery, homeQuery, numHTML, DUPLICATES, ALL_ISSUES, fragmentQuery, hiddenExtra };
} else {
  document.documentElement.classList.add("js");
  document.addEventListener("DOMContentLoaded", () => {
    // start() marks the page "ready" when the list is shown.
    if (document.getElementById("data")) start(issuesList());
    else if (document.getElementById("fixdata")) start(fixesList());
  });
}

/* ------------------------------------------------------------------ browser only */

function issuesList() {
  const rows = JSON.parse(document.getElementById("data").textContent);
  const byN = new Map(rows.map(r => [r.n, r]));
  return {
    rows, spec: ISSUES, tabs: TABS, views: VIEWS, menus: MENUS, noun: ["issue", "issues"], home: homeQuery(rows),
    key: r => String(r.n), row: rowHTML, page: r => (r.entry ? `${r.n}.html` : null),
    values: key => (key === "module" ? [...new Set(rows.flatMap(r => r.area))].sort()
      : key === "label" ? [...new Set(rows.flatMap(r => r.labels.map(l => l[0])))].sort((a, b) => a.localeCompare(b)) : null),
    valueText: (key, v) => (key === "type" ? TYPE_TEXT[v] : v),
    hidden: { count: rows.filter(r => HIDDEN.includes(r.verdict)).length, text: "also show feature requests and questions" },
    bar: paneBarHTML, local: r => (r.entry ? null : namedOnlyHTML(r, byN)), lead: r => r.cause,
  };
}

// What the fixes list says about free-text search while the long texts load, or if they could not be loaded.
function textNote(state) {
  if (state === "loading") return "Text search covers names, first lines and file paths only until the full text has loaded.";
  if (state === "failed") return "The full text could not be loaded: text search covers names, first lines and file paths only.";
  return "";
}

function fixesList() {
  const rows = JSON.parse(document.getElementById("fixdata").textContent);
  let state = "loading";
  return {
    rows, spec: FIXES, tabs: FIX_TABS, views: [], menus: ["module", "passes", "also", "touches"], noun: ["fix", "fixes"],
    key: r => r.id, row: fixRowHTML, page: r => r.page,
    values: key => (key === "module" ? [...new Set(rows.flatMap(r => r.modules))].sort() : null),
    valueText: (key, v) => v, hidden: null,
    bar: r => `<div class="dbar"><span class="grow">Fix for issue ${r.n}</span><a class="btn" href="${escapeHTML(r.page)}">Open page</a>
      <button type="button" class="btn" data-close="1">Close <span class="kbd">Esc</span></button></div>`,
    local: () => null, lead: () => "",
    note: () => textNote(state),
    // The long texts for searching: fetched from the site itself, once; `done` runs when that has settled.
    load: done => fetch("fixes-diffs.json").then(response => {
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return response.json();
    }).then(texts => {
      for (const r of rows) { r.text = texts[r.id] || ""; delete r._hay; }
      state = "loaded";
    }).catch(() => { state = "failed"; }).then(done),
  };
}

function start(cfg) {
  const $ = s => document.querySelector(s);
  const esc = escapeHTML, spec = cfg.spec, ROWS = cfg.rows;
  const byKey = new Map(ROWS.map(r => [cfg.key(r), r]));
  const wide = () => window.matchMedia("(min-width: 1001px)").matches;
  const now = new Date();
  let query = new URLSearchParams(location.search).get("q") || "";
  // An empty query means the list's home view.
  const home = cfg.home || "";
  const effective = () => query || home;
  let shown = [], selected = null, timer = null, touched = false;
  const initialHash = decodeURIComponent(location.hash.slice(1));
  let view = "roomy";
  try { view = localStorage.getItem("view") === "compact" ? "compact" : "roomy"; } catch (err) { /* private mode */ }

  const input = $("#q");
  input.value = query;

  function setQuery(q, keepInput) {
    query = q.trim();
    if (!keepInput) input.value = query;
    const url = new URL(location.href);
    if (query) url.searchParams.set("q", query); else url.searchParams.delete("q");
    history.replaceState(null, "", url);
    render();
  }

  function menuHTML(key, st) {
    const Q = spec.qualifiers[key], f = st.filters[key] || { inc: [], exc: [] };
    const values = cfg.values(key) || Q.values;
    const counts = {};
    for (const r of ROWS) if (matches(r, st, key, spec)) for (const v of values) if (Q.test(r, v.toLowerCase())) counts[v] = (counts[v] || 0) + 1;
    const n = f.inc.length + f.exc.length;
    return `<details class="menu${n ? " on" : ""}" data-key="${key}"><summary>${esc(Q.label)}${n ? ` <span class="cnt">${n}</span>` : ""}</summary>
      <div class="pop">${values.length ? values.map(v => `<button type="button" data-toggle="${key}:${esc(v)}" aria-pressed="${f.inc.includes(v.toLowerCase())}">
        <span>${esc(cfg.valueText(key, v))}</span><span class="n">${counts[v] || 0}</span></button>`).join("") :
        '<p class="hint">None in this catalogue.</p>'}</div></details>`;
  }

  function viewsHTML() {
    if (!cfg.views.length) return "";
    const on = cfg.views.some(([, q]) => same(q, effective(), spec));
    return `<details class="menu${on ? " on" : ""}" data-key="views"><summary>Views</summary><div class="pop">${
      cfg.views.map(([label, q]) => `<button type="button" data-q="${esc(q)}" aria-pressed="${same(q, effective(), spec)}"><span>${esc(label)}</span>
        <span class="n">${filterRows(ROWS, q, spec).length}</span></button>`).join("")}</div></details>`;
  }

  function sortHTML(st) {
    return `<details class="menu" data-key="sort"><summary>${esc(spec.sorts[st.sort][0])}</summary><div class="pop">${
      Object.keys(spec.sorts).map(k => `<button type="button" data-toggle="sort:${k}" aria-pressed="${st.sort === k}"><span>${esc(spec.sorts[k][0])}</span></button>`).join("")
    }</div></details>`;
  }

  function viewHTML() {
    return `<span class="views" role="group" aria-label="View">${["roomy", "compact"].map(v =>
      `<button type="button" data-view="${v}" aria-pressed="${view === v}" title="${v === "roomy" ? "Two lines per row" : "One line per row"}">${v === "roomy" ? "Roomy" : "Compact"}</button>`).join("")}</span>`;
  }

  function render() {
    const eff = effective(), st = parseQuery(eff, spec);
    shown = filterRows(ROWS, st, spec);
    const dupView = !!(st.filters.duplicate && st.filters.duplicate.inc.some(v => ["yes", "confirmed", "whole"].includes(v)));
    const words = st.text.filter(t => !t.neg).map(t => t.s);
    const open = [...document.querySelectorAll("details.menu[open]")].map(d => d.dataset.key);
    $("#tabs").innerHTML = cfg.tabs.map(([label, q, icon]) => `<button type="button" class="tab" data-q="${esc(q)}" aria-pressed="${same(q, eff, spec)}">${icon ? linkIcon(icon[0], icon[1], "") : ""}${esc(label)}
      <span class="counter">${filterRows(ROWS, q, spec).length}</span></button>`).join("");
    $("#fbtns").innerHTML = viewsHTML() + cfg.menus.map(k => menuHTML(k, st)).join("") + sortHTML(st) + viewHTML();
    for (const k of open) { const d = document.querySelector(`details.menu[data-key="${k}"]`); if (d) d.open = true; }
    $("#count").innerHTML = `<b>${shown.length}</b> ${cfg.noun[shown.length === 1 ? 0 : 1]}`;
    // Feature requests and questions: the control counts those the current view would add, and is left out at none.
    const extra = cfg.hidden && !st.all ? hiddenExtra(ROWS, eff, spec) : 0;
    $("#hiddenwrap").innerHTML = cfg.hidden && (st.all || extra > 0) ? `<label><input type="checkbox" id="showall"${st.all ? " checked" : ""}> ${esc(cfg.hidden.text)}${st.all ? "" : ` (${extra})`}</label>` : "";
    // The duplicates view leaves out matches against reports that list many separate defects: say how many, with a
    // control to show them.
    const lr = st.filters.longreport;
    if (dupView && lr && lr.inc.includes("no")) {
      const withLong = toggle(eff, "longreport", "no", spec), n = filterRows(ROWS, withLong, spec).length - shown.length;
      if (n > 0) $("#hiddenwrap").insertAdjacentHTML("beforeend", `<span class="leftout">Left out: ${n} ${LONG_TEXT}. <button type="button" class="linkbtn" data-q="${esc(withLong)}">also show ${LONG_TEXT} (${n})</button></span>`);
    }
    const note = [st.text.length && cfg.note ? cfg.note() : "", !query && home === ALL_ISSUES && cfg.home ? NO_DUPLICATES : ""].filter(Boolean).join(" ");
    $("#warn").textContent = [...st.warnings, note].filter(Boolean).join(" · ");
    $("#reset").hidden = !query;
    const list = $("#list");
    list.classList.toggle("compact", view === "compact");
    if (selected !== null && keepSelected(selected, shown, cfg.key) === null) close();
    list.innerHTML = shown.length ? shown.map(r => cfg.row(r, words, now, selected, { dupView })).join("") :
      `<li class="list-empty"><b>No ${cfg.noun[1]} match.</b> Remove a filter, or <button type="button" class="linkbtn" data-reset="1">go back to the default view</button>.</li>`;
  }

  async function select(key, scroll) {
    const r = byKey.get(key);
    if (!r) return;
    const page = cfg.page(r);
    if (page && !wide()) { location.href = page; return; }
    selected = key;
    for (const li of document.querySelectorAll(".row")) li.classList.toggle("sel", li.dataset.key === key);
    if (scroll) { const li = [...document.querySelectorAll(".row")].find(x => x.dataset.key === key); if (li) li.scrollIntoView({ block: "nearest" }); }
    history.replaceState(null, "", location.pathname + location.search + "#" + encodeURIComponent(key));
    const pane = $("#detail");
    const bar = cfg.bar(r);
    pane.hidden = false;
    $("main.app").classList.remove("no-detail");
    const local = cfg.local(r);
    if (local !== null) { pane.innerHTML = bar + local; return; }
    pane.innerHTML = bar + '<p class="muted">Loading...</p>';
    try {
      const html = await (await fetch(page)).text();
      const main = new DOMParser().parseFromString(html, "text/html").querySelector("main");
      const h1 = main.querySelector("h1"), lead = cfg.lead(r);
      if (h1 && lead) h1.insertAdjacentHTML("afterend", `<p class="dcause">${esc(lead)}</p>`);
      if (selected === key) { pane.innerHTML = bar + main.innerHTML; pane.scrollTop = 0; }
    } catch (err) {
      location.href = page;
    }
  }

  function close() {
    selected = null;
    $("#detail").hidden = true;
    $("main.app").classList.add("no-detail");
    for (const li of document.querySelectorAll(".row.sel")) li.classList.remove("sel");
    history.replaceState(null, "", location.pathname + location.search);
  }

  input.addEventListener("input", () => { touched = true; clearTimeout(timer); timer = setTimeout(() => setQuery(input.value, true), 150); });
  input.addEventListener("keydown", e => { if (e.key === "Enter") { touched = true; clearTimeout(timer); setQuery(input.value, true); } });
  $("#helpbtn").addEventListener("click", () => {
    const help = $("#help");
    help.hidden = !help.hidden;
    $("#helpbtn").setAttribute("aria-expanded", String(!help.hidden));
  });
  document.addEventListener("click", e => {
    // A link to a part of the page shown in the pane scrolls the pane; the address keeps the selection.
    const inPane = e.target.closest('#detail a[href^="#"]');
    if (inPane) {
      e.preventDefault();
      const pane = $("#detail"), bar = pane.querySelector(".dbar");
      const target = pane.querySelector(`[id="${CSS.escape(inPane.getAttribute("href").slice(1))}"]`);
      // Scroll the pane so that the target sits just under the pane's sticky bar.
      if (target) pane.scrollTop += target.getBoundingClientRect().top - pane.getBoundingClientRect().top - (bar ? bar.offsetHeight : 0) - 8;
      return;
    }
    // A link to the analysis of another issue in the list opens it in the pane, without leaving the list.
    const toRow = e.target.closest("#detail a[href]");
    const m = toRow && !toRow.closest(".dbar") && !e.metaKey && !e.ctrlKey && !e.shiftKey &&
      /^(\d+)\.html$/.exec(toRow.getAttribute("href"));
    if (m && byKey.has(m[1]) && wide()) {
      e.preventDefault();
      const q = revealQuery(ROWS, effective(), m[1], spec, cfg.key);
      if (q !== effective()) setQuery(q);
      select(m[1], true);
      return;
    }
    if (e.target.closest("button, a, input, .row")) touched = true;
    const t = e.target.closest("[data-q]");
    if (t) setQuery(same(t.dataset.q, effective(), spec) ? "" : t.dataset.q);
  });
  document.addEventListener("click", e => {
    const v = e.target.closest("[data-view]");
    if (v) {
      view = v.dataset.view;
      try { localStorage.setItem("view", view); } catch (err) { /* private mode */ }
      render();
      return;
    }
    const t = e.target.closest("[data-toggle]");
    if (t) { const [k, val] = t.dataset.toggle.split(/:(.*)/); setQuery(toggle(effective(), k, val, spec)); return; }
    if (e.target.closest("[data-reset]")) { setQuery(""); return; }
    if (e.target.closest("[data-close]")) { close(); return; }
    for (const d of document.querySelectorAll("details.menu[open]")) if (!d.contains(e.target)) d.open = false;
    const row = e.target.closest(".row"), link = e.target.closest("a");
    if (row && (!link || link.classList.contains("row-title")) && !e.metaKey && !e.ctrlKey && !e.shiftKey) {
      const r = byKey.get(row.dataset.key);
      if (!r) return;
      const page = cfg.page(r);
      if (wide() || !page) { e.preventDefault(); select(row.dataset.key); }
      else if (!link) location.href = page;  // a tap anywhere on a row opens its page
    }
  });
  document.addEventListener("change", e => { if (e.target.id === "showall") setQuery(toggle(effective(), "show", "all", spec)); });
  document.addEventListener("keydown", e => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
    if (e.key === "Escape") {
      if (typing) input.blur();
      else if (document.querySelector("details.menu[open]")) document.querySelectorAll("details.menu[open]").forEach(d => d.open = false);
      else close();
      return;
    }
    if (typing || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "/") { e.preventDefault(); input.focus(); input.select(); }
    if (e.key === "j" || e.key === "k") {
      if (!shown.length) return;
      const i = shown.findIndex(r => cfg.key(r) === selected);
      const next = i < 0 ? 0 : Math.min(shown.length - 1, Math.max(0, i + (e.key === "j" ? 1 : -1)));
      select(cfg.key(shown[next]), true);
    }
  });

  // Open the row the address names, if it is in the list.
  function restore() {
    const r = byKey.get(initialHash);
    if (r && keepSelected(initialHash, shown, cfg.key) !== null && (wide() || !cfg.page(r))) { select(initialHash, true); return true; }
    return false;
  }

  // An old link to one issue (index.html#31760, no query) names a row that the home view may not show: show all
  // issues (or also feature requests and questions) first, so that the row is selected. A search is left alone.
  if (!query && home && byKey.has(initialHash)) {
    const q = fragmentQuery(ROWS, home, initialHash, spec, cfg.key);
    if (q !== home) { query = q; input.value = q; history.replaceState(null, "", `?q=${encodeURIComponent(q)}${location.hash}`); }
  }
  render();
  const legend = $("#legend");
  if (legend && !window.matchMedia("(min-width: 601px)").matches) legend.open = false;
  document.documentElement.classList.add("ready");  // only now is the table without JavaScript hidden
  const restored = restore();
  if (!restored && !cfg.load) close();
  // When the long texts arrive, the search runs again; the row the address named is opened then, if the
  // reader has not changed anything meanwhile.
  if (cfg.load) cfg.load(() => { render(); if (!touched && selected === null && !restore()) close(); });
}
