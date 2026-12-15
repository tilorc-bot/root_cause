// The catalogue's list: search, filters, tabs and a detail pane. Plain JavaScript, no dependencies.
// The pure functions at the top (query parsing, matching, sorting) are tested with `node --test`;
// the rest runs only in a browser, on the data that build_site.py embeds in index.html.
"use strict";

const HIDDEN = ["not-a-bug-report", "missing-feature"];
const VERDICTS = ["confirmed", "already-fixed", "cannot-reproduce", "user-error", "expected-behaviour", "unclear",
  "not-a-bug-report", "missing-feature"];
const QUALIFIERS = {
  verdict: { label: "Verdict", values: VERDICTS, test: (r, v) => r.verdict === v },
  shares: { label: "Shared cause", values: ["measured", "both", "names", "named-by", "named", "none"],
    test: (r, v) => r.shares.includes(v) },
  fix: { label: "Fix", values: ["passes", "partial", "nothing", "none"], test: (r, v) => r.fix === v },
  area: { label: "Area", values: null, test: (r, v) => r.area.includes(v) },
  symptom: { label: "Symptom", values: ["wrong-result", "exception", "timeout"], test: (r, v) => r.symptom.includes(v) },
  state: { label: "State", values: ["open", "closed"], test: (r, v) => r.state === v },
  status: { label: "Status", values: ["failing", "passing"], test: (r, v) => r.status === v },
  names: { label: "Names", values: null, test: (r, v) => r.names.some(x => String(x[0]) === v) },
};
const ORDER = Object.keys(QUALIFIERS);
const SORTS = {
  newest: ["Newest issue", (a, b) => b.n - a.n],
  triaged: ["Recently triaged", (a, b) => (b.time || "").localeCompare(a.time || "") || b.n - a.n],
  shared: ["Most shared", (a, b) => (b.shares.includes("measured") - a.shares.includes("measured")) ||
    (b.names.length + b.named_by.length) - (a.names.length + a.named_by.length) || b.n - a.n],
  failing: ["Most failing checks", (a, b) => (b.failing || 0) - (a.failing || 0) || b.n - a.n],
};
const TABS = [
  ["Shares a cause", "shares:named,measured"],
  ["Fix passes", "fix:passes"],
  ["Now passing", "status:passing verdict:confirmed,already-fixed"],
  ["Judged not a bug", "verdict:user-error,expected-behaviour,cannot-reproduce"],
  ["Needs a decision", "verdict:unclear"],
];

function tokenize(q) {
  return String(q || "").match(/-?[\w-]*:"[^"]*"?|-?"[^"]*"?|\S+/g) || [];
}

// A query: qualifiers (key:a,b means a or b; -key:a excludes; different keys combine with and),
// is:all, sort:<name>, and free text (a leading - excludes the word).
function parseQuery(q) {
  const st = { filters: {}, text: [], all: false, sort: "newest", warnings: [] };
  for (const tok of tokenize(q)) {
    const m = tok.match(/^(-?)([a-z]+):(.*)$/i);
    const key = m && m[2].toLowerCase();
    if (m && (QUALIFIERS[key] || key === "is" || key === "sort")) {
      const neg = m[1] === "-";
      const vals = m[3].replace(/"/g, "").split(",").map(v => v.trim().toLowerCase()).filter(Boolean);
      for (const v of vals) {
        if (key === "is") {
          if (v === "all") st.all = !neg; else st.warnings.push(`Unknown value "${v}" for is:`);
        } else if (key === "sort") {
          if (SORTS[v]) st.sort = v; else st.warnings.push(`Unknown sort "${v}"`);
        } else if (QUALIFIERS[key].values && !QUALIFIERS[key].values.includes(v)) {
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

function serialize(st) {
  const parts = [];
  for (const key of ORDER) {
    const f = st.filters[key];
    if (!f) continue;
    if (f.inc.length) parts.push(`${key}:${f.inc.join(",")}`);
    if (f.exc.length) parts.push(`-${key}:${f.exc.join(",")}`);
  }
  if (st.all) parts.push("is:all");
  if (st.sort !== "newest") parts.push(`sort:${st.sort}`);
  for (const t of st.text) parts.push((t.neg ? "-" : "") + (/\s/.test(t.s) ? `"${t.s}"` : t.s));
  return parts.join(" ");
}

function haystack(r) {
  return [r.n, r.title, r.reason, r.cause, ...(r.checknames || []), ...r.names.map(x => x[0]),
    ...r.named_by.map(x => x[0])].join("\n").toLowerCase();
}

// Whether row r matches the parsed query; `skip` ignores one qualifier (for the counts in its menu).
// The verdict menu also ignores the default hiding of two verdicts, so that it counts them.
function matches(r, st, skip) {
  const verdicts = st.filters.verdict ? st.filters.verdict.inc : [];
  if (skip !== "verdict" && !st.all && HIDDEN.includes(r.verdict) && !verdicts.includes(r.verdict)) return false;
  for (const key of Object.keys(st.filters)) {
    if (key === skip) continue;
    const f = st.filters[key], test = v => QUALIFIERS[key].test(r, v);
    if (f.inc.length && !f.inc.some(test)) return false;
    if (f.exc.some(test)) return false;
  }
  if (st.text.length) {
    const hay = r._hay || (r._hay = haystack(r));
    for (const t of st.text) if (hay.includes(t.s) === t.neg) return false;
  }
  return true;
}

function filterRows(rows, q) {
  const st = typeof q === "string" ? parseQuery(q) : q;
  return rows.filter(r => matches(r, st)).sort(SORTS[st.sort][1]);
}

// Turn one qualifier value on or off in a query string.
function toggle(q, key, value) {
  const st = parseQuery(q);
  if (key === "sort") {
    st.sort = value;
  } else if (key === "is") {
    st.all = !st.all;
  } else {
    const f = st.filters[key] || (st.filters[key] = { inc: [], exc: [] });
    if (f.inc.includes(value)) f.inc = f.inc.filter(v => v !== value);
    else { f.inc.push(value); f.exc = f.exc.filter(v => v !== value); }
  }
  return serialize(st);
}

const same = (a, b) => serialize(parseQuery(a)) === serialize(parseQuery(b));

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

if (typeof module !== "undefined") {
  module.exports = { HIDDEN, QUALIFIERS, SORTS, TABS, parseQuery, serialize, matches, filterRows, toggle, same, tokenize,
    highlight, escapeHTML };
} else {
  document.documentElement.classList.add("js");
  document.addEventListener("DOMContentLoaded", start);  // start() marks the page "ready" when the list is shown
}

/* ------------------------------------------------------------------ browser only */

function start() {
  const $ = s => document.querySelector(s);
  const esc = escapeHTML;
  const ROWS = JSON.parse($("#data").textContent);
  const byN = new Map(ROWS.map(r => [r.n, r]));
  const issueUrl = n => `https://github.com/sympy/sympy/issues/${n}`;
  const wide = () => window.matchMedia("(min-width: 1001px)").matches;
  let query = new URLSearchParams(location.search).get("q") || "";
  let shown = [], selected = null, timer = null;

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

  const mark = (text, st) => highlight(text, st.text.filter(t => !t.neg).map(t => t.s));

  function rowHTML(r, st) {
    const sep = '<span class="sep">·</span>';
    const sel = r.n === selected ? " sel" : "";
    if (!r.entry) {
      return `<li class="row ghost${sel}" data-n="${r.n}"><div><div class="row-head">
        <a class="row-title" href="${issueUrl(r.n)}">${mark(r.title || `Issue ${r.n}`, st)}</a><span class="lbl v-none">not triaged</span></div>
        <div class="row-meta"><a href="${issueUrl(r.n)}">${r.n}</a>${sep}${mark(r.shared_text, st)}</div></div>
        <div class="row-side">${esc(r.state || "")}</div></li>`;
    }
    const meta = [`<a href="${issueUrl(r.n)}">${mark(String(r.n), st)}</a>`];
    if (r.symptom.length) meta.push(esc(r.symptom.join(", ")));
    if (r.area.length) meta.push(`area ${esc(r.area.join(", "))}`);
    if (r.date) meta.push(`triaged ${esc(r.date)}`);
    const more = [];
    if (r.shared_text) more.push(`<span class="lbl shared">shared cause</span>${mark(r.shared_text, st)}`);
    if (r.fix_text) more.push(esc(r.fix_text));
    return `<li class="row${sel}" data-n="${r.n}"><div><div class="row-head">
      <a class="row-title" href="${r.n}.html">${mark(r.title || `Issue ${r.n}`, st)}</a><span class="lbl v-${esc(r.verdict)}">${esc(r.verdict)}</span></div>
      <div class="row-meta">${meta.join(sep)}</div>
      ${more.length ? `<div class="row-meta">${more.join(sep)}</div>` : ""}
      <div class="row-meta">${mark(r.cause, st)}</div></div>
      <div class="row-side">${esc(r.state || "")}</div></li>`;
  }

  function menuHTML(key, st) {
    const Q = QUALIFIERS[key], f = st.filters[key] || { inc: [], exc: [] };
    let values = Q.values;
    if (key === "area") values = [...new Set(ROWS.flatMap(r => r.area))].sort();
    const counts = {};
    for (const r of ROWS) if (matches(r, st, key)) for (const v of values) if (Q.test(r, v)) counts[v] = (counts[v] || 0) + 1;
    const n = f.inc.length + f.exc.length;
    return `<details class="menu${n ? " on" : ""}" data-key="${key}"><summary>${esc(Q.label)}${n ? ` <span class="cnt">${n}</span>` : ""}</summary>
      <div class="pop">${values.map(v => `<button type="button" data-toggle="${key}:${esc(v)}" aria-pressed="${f.inc.includes(v)}">
        <span>${esc(v)}</span><span class="n">${counts[v] || 0}</span></button>`).join("")}</div></details>`;
  }

  function sortHTML(st) {
    return `<details class="menu" data-key="sort"><summary>Sort: ${esc(SORTS[st.sort][0])}</summary><div class="pop">${
      Object.keys(SORTS).map(k => `<button type="button" data-toggle="sort:${k}" aria-pressed="${st.sort === k}"><span>${esc(SORTS[k][0])}</span></button>`).join("")
    }</div></details>`;
  }

  function render() {
    const st = parseQuery(query);
    shown = filterRows(ROWS, st);
    const open = [...document.querySelectorAll("details.menu[open]")].map(d => d.dataset.key);
    $("#tabs").innerHTML = TABS.map(([label, q]) => `<button type="button" class="tab" data-q="${esc(q)}" aria-pressed="${same(q, query)}">${esc(label)}
      <span class="counter">${filterRows(ROWS, q).length}</span></button>`).join("");
    $("#fbtns").innerHTML = ["verdict", "shares", "fix", "area", "symptom", "state"].map(k => menuHTML(k, st)).join("") + sortHTML(st);
    for (const k of open) { const d = document.querySelector(`details.menu[data-key="${k}"]`); if (d) d.open = true; }
    const hidden = ROWS.filter(r => HIDDEN.includes(r.verdict)).length;
    $("#count").innerHTML = `<b>${shown.length}</b> ${shown.length === 1 ? "issue" : "issues"}`;
    $("#hiddenwrap").innerHTML = `<label><input type="checkbox" id="showall"${st.all ? " checked" : ""}> also show feature requests and questions (${hidden})</label>`;
    $("#warn").textContent = st.warnings.join(" · ");
    $("#reset").hidden = !query;
    $("#list").innerHTML = shown.length ? shown.map(r => rowHTML(r, st)).join("") :
      '<li class="list-empty"><b>No issues match.</b> Remove a filter, or <button type="button" class="linkbtn" data-reset="1">go back to the default view</button>.</li>';
  }

  function namedOnlyHTML(r) {
    return `<h1>Issue ${r.n}${r.title ? ": " + esc(r.title) : ""}</h1>
      <p><a href="${issueUrl(r.n)}">SymPy issue ${r.n}</a> on GitHub${r.state ? ` (${esc(r.state)})` : ""}. Not triaged: this issue has no entry.</p>
      <h2>Shared cause</h2><p>Entries that say this issue shares their cause (the model's claims, not measured):</p>
      <ul>${r.named_by.map(([a, part]) => `<li><a href="${a}.html">Issue ${a}${byN.get(a) && byN.get(a).title ? ": " + esc(byN.get(a).title) : ""}</a>: ${esc(part)}</li>`).join("")}</ul>`;
  }

  async function select(n, scroll) {
    const r = byN.get(n);
    if (!r) return;
    if (r.entry && !wide()) { location.href = `${n}.html`; return; }
    selected = n;
    for (const li of document.querySelectorAll(".row")) li.classList.toggle("sel", Number(li.dataset.n) === n);
    if (scroll) { const li = document.querySelector(`.row[data-n="${n}"]`); if (li) li.scrollIntoView({ block: "nearest" }); }
    history.replaceState(null, "", location.pathname + location.search + "#" + n);
    const pane = $("#detail");
    const bar = `<div class="dbar"><span class="grow">${r.entry ? "Entry" : "Not triaged"}</span>${r.entry ? `<a class="btn" href="${n}.html">Open page</a>` : ""}
      <button type="button" class="btn" data-close="1">Close <span class="kbd">Esc</span></button></div>`;
    pane.hidden = false;
    $("main.app").classList.remove("no-detail");
    if (!r.entry) { pane.innerHTML = bar + namedOnlyHTML(r); return; }
    pane.innerHTML = bar + '<p class="muted">Loading...</p>';
    try {
      const html = await (await fetch(`${n}.html`)).text();
      const main = new DOMParser().parseFromString(html, "text/html").querySelector("main");
      if (selected === n) { pane.innerHTML = bar + main.innerHTML; pane.scrollTop = 0; }
    } catch (err) {
      location.href = `${n}.html`;
    }
  }

  function close() {
    selected = null;
    $("#detail").hidden = true;
    $("main.app").classList.add("no-detail");
    for (const li of document.querySelectorAll(".row.sel")) li.classList.remove("sel");
    history.replaceState(null, "", location.pathname + location.search);
  }

  input.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(() => setQuery(input.value, true), 150); });
  input.addEventListener("keydown", e => { if (e.key === "Enter") { clearTimeout(timer); setQuery(input.value, true); } });
  $("#tabs").addEventListener("click", e => {
    const t = e.target.closest("[data-q]");
    if (t) setQuery(same(t.dataset.q, query) ? "" : t.dataset.q);
  });
  document.addEventListener("click", e => {
    const t = e.target.closest("[data-toggle]");
    if (t) { const [k, v] = t.dataset.toggle.split(/:(.*)/); setQuery(toggle(query, k, v)); return; }
    if (e.target.closest("[data-reset]")) { setQuery(""); return; }
    if (e.target.closest("[data-close]")) { close(); return; }
    for (const d of document.querySelectorAll("details.menu[open]")) if (!d.contains(e.target)) d.open = false;
    const row = e.target.closest(".row"), link = e.target.closest("a");
    if (row && (!link || link.classList.contains("row-title")) && !e.metaKey && !e.ctrlKey && !e.shiftKey) {
      const r = byN.get(Number(row.dataset.n));
      if (!r) return;
      if (wide() || !r.entry) { e.preventDefault(); select(r.n); }
      else if (!link) location.href = `${r.n}.html`;  // a tap anywhere on a triaged row opens its page
    }
  });
  document.addEventListener("change", e => { if (e.target.id === "showall") setQuery(toggle(query, "is", "all")); });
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
      const i = shown.findIndex(r => r.n === selected);
      const next = i < 0 ? 0 : Math.min(shown.length - 1, Math.max(0, i + (e.key === "j" ? 1 : -1)));
      select(shown[next].n, true);
    }
  });

  render();
  document.documentElement.classList.add("ready");  // only now is the table without JavaScript hidden
  const fromHash = Number(location.hash.slice(1));
  if (fromHash && byN.has(fromHash) && (wide() || !byN.get(fromHash).entry)) select(fromHash, true); else close();
}
