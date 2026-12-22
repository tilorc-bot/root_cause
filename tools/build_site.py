#!/usr/bin/env python3
"""Build the static site of the catalogue from the entries and the two tables.

    python build_site.py --out DIR [--titles FILE] [--root DIR]

Everything on the site is derived at build time from entries/, runs.jsonl
and measurements.jsonl (and state.json for the cross-check's progress), and
suggestions.jsonl for the front page.
Files:

  index.html          the front page: the open issues that could probably be closed (the agreed records of
                      suggestions.jsonl, by the issues' states now), then those not agreed and those now closed;
                      plain HTML. An old address of the list (?q=... or #N) goes on to issues.html.
  issues.html         the list of issues, newest first: every entry, and every
                      issue an entry names as sharing its cause. With
                      JavaScript (app.js) it can be searched, filtered and
                      sorted, and shows an entry beside the list; without it,
                      it is a plain table of the default view. The rows are
                      embedded in it as JSON.
  <issue>.html        one page per entry, its shared cause first
  shared-causes.html  likely duplicates: the numbers, links measured in full and
                      in part, pairs of entries that name each other, issues
                      named by more than one entry
  app.js, style.css   copied from tools/site/
  fixes.html          the list of fixes
  closable.html, now-passing.html, cross-fixes.html
                      old pages, linking to the list

--titles is a JSON object mapping issue numbers to {"title": ..., "state":
"open" or "closed"} (or to a plain title), as fetch_titles.py writes it;
without it (or for issues it lacks) the pages show numbers only. Claims are
never merged into groups: a named issue may report several unrelated bugs.
report.md is rendered with the `markdown` package when it is installed (raw
HTML in it is shown as text, and only http(s) and mailto links are kept),
else shown as plain text.

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import json
import re
import shutil
import sys
import urllib.parse
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_suggestions import load as load_suggestions, named_issues  # noqa: E402
from diffs import changed_lines, is_test_file, modules, parse_diff, paths, render_files, split_fix  # noqa: E402
from tables import KINDS, ROOT, current_runs, engine, read_jsonl, read_state  # noqa: E402

ISSUE_URL = "https://github.com/sympy/sympy/issues/{}"
COMMIT_URL = "https://github.com/sympy/sympy/commit/{}"
SAFE_URL = re.compile(r"(https?://|mailto:)", re.IGNORECASE)
REPO_URL = "https://github.com/tilorc-bot/root_cause"
ASSETS = Path(__file__).resolve().parent / "site"
HIDDEN = ("not-a-bug-report", "missing-feature")
INTERNAL_WORDS = re.compile(r"(?<![\w-])(entry|entries|verdict|triaged|provenance|same_cause_as|cross-check|"
                            r"checks?|wrong-result|not-a-bug-report|missing-feature|expected-behaviour|named by|"
                            r"named back|the model)(?![\w-])", re.IGNORECASE)
CLAIM_CHIPS = {"duplicate": "likely duplicate", "same-cause": "related root cause"}
ICONS = {
    "open": '<svg class="icon open" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="open">'
            '<circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
            '<circle cx="8" cy="8" r="1.75" fill="currentColor"/></svg>',
    "closed": '<svg class="icon closed" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="closed">'
              '<circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
              '<path d="M5.2 8.2l1.9 1.9 3.7-3.9" fill="none" stroke="currentColor" stroke-width="1.6" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "yes": '<svg class="icon repro" viewBox="0 0 16 16" width="16" height="16" role="img" '
           'aria-label="Reproduces on SymPy master"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" '
           'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "no-longer": '<svg class="icon gone" viewBox="0 0 16 16" width="16" height="16" role="img" '
                 'aria-label="No longer reproduces on SymPy master"><title>No longer reproduces on SymPy master'
                 '</title><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2" '
                 'stroke-linecap="round"/></svg>',
}
# Next to the title of an issue page (and in the detail pane's bar), where there is room for words.
GONE_NOTE = f'<span class="gone-note">{ICONS["no-longer"]} no longer reproduces on SymPy master</span>'
NO_LONGER_HELP = ("no longer reproduces (an X in place of the check): every test written for this issue now passes "
                  "on SymPy master; it failed when the issue was analysed, or on the version it was reported for.")
FAVICON = ('<link rel="icon" href="data:image/svg+xml,' + urllib.parse.quote(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><rect x="1" y="1" width="14" height="14" rx="3" '
    'fill="none" stroke="#0969da" stroke-width="1.6"/><path d="M4.5 8.5l2.4 2.4L11.5 5.6" fill="none" '
    'stroke="#0969da" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>', safe="") + '">')
TAG_ICON = ('<svg class="tag" viewBox="0 0 16 16" width="10" height="10" aria-hidden="true"><path d="M2 2h5.5L14 8.5 '
            '8.5 14 2 7.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
            '<circle cx="5" cy="5" r="1.2" fill="currentColor"/></svg>')
LINK_STATES = ("outlined: the judgement of an analysis, or a fix that covers only part; filled: a fix covers the "
               "whole issue or a whole example")
# The marks of links between issues: a duplicate (two overlapping squares) and a related issue (two links of a
# chain). Outlined: an analysis's judgement; filled (the glyph on a solid square): a fix confirms it. The same drawings
# are in app.js.
LINK_GLYPHS = {
    "dup": '<path d="M4.5 11H3a1.5 1.5 0 0 1-1.5-1.5V3A1.5 1.5 0 0 1 3 1.5h6.5A1.5 1.5 0 0 1 11 3v1.5"/>'
           '<rect x="5" y="5" width="9.5" height="9.5" rx="1.5"/>',
    "rel": '<g transform="rotate(-45 8 8)"><rect x="0.6" y="5.6" width="8.6" height="4.8" rx="2.4"/>'
           '<rect x="6.8" y="5.6" width="8.6" height="4.8" rx="2.4"/></g>',
}


def link_icon(kind, state, tip, cls="icon"):
    """The mark of a duplicate ("dup") or related ("rel") link, outlined ("judged") or filled ("confirmed")."""
    glyph = (f'<g fill="none" stroke="currentColor" stroke-width="1.5">{LINK_GLYPHS[kind]}</g>' if state == "judged"
             else '<rect width="16" height="16" rx="3.5" fill="currentColor"/><g class="inner" fill="none" '
                  f'stroke-width="2.2" transform="translate(2.4 2.4) scale(.7)">{LINK_GLYPHS[kind]}</g>')
    label = f'role="img" aria-label="{escape(tip)}"><title>{escape(tip)}</title>' if tip else 'aria-hidden="true">'
    return f'<svg class="{cls} {kind} {state}" viewBox="0 0 16 16" width="16" height="16" {label}{glyph}</svg>'


# One line at 1300 px: each mark with two or three words; the "?" help and the summary page say more.
LEGEND = (f'{ICONS["open"]} open {ICONS["closed"]} closed {ICONS["yes"]} reproduces '
          f'{ICONS["no-longer"]} no longer reproduces '
          f'{link_icon("dup", "judged", "")} likely duplicate {link_icon("rel", "judged", "")} related '
          f'{link_icon("dup", "confirmed", "")}{link_icon("rel", "confirmed", "")} filled: confirmed by a fix '
          f'<span class="lbl tracker">{TAG_ICON}label</span> on SymPy')
NO_DUPLICATES = "No duplicate link covers a whole issue yet, so all issues are shown."
LONG_TEXT = "matches against reports that list many separate defects"
MARK_TEXT = {"confirmed": "confirmed", "judged": "yes", None: ""}  # the columns without JavaScript
CLAIM_TEXT = {"duplicate": "Likely duplicate", "same-cause": "Same or related root cause"}
VERDICT_TEXT = {"confirmed": "confirmed bug", "already-fixed": "already fixed",
                "cannot-reproduce": "could not reproduce", "user-error": "usage error",
                "expected-behaviour": "works as intended",
                "missing-feature": "feature request", "not-a-bug-report": "not a bug report",
                "unclear": "needs a maintainer's decision"}
SYMPTOM_TEXT = {"wrong-result": "wrong result", "exception": "raises an exception", "timeout": "hangs"}
WHEN = {"check": "when first analysed", "rerun": "on a newer SymPy", "cross-check": "with another issue's fix"}
STEP_TEXT = {"triage": "is it a bug", "cause": "root cause", "fix": "fix"}
STEP_LONG = {"triage": "is it a bug, and if so tests that show it", "cause": "the root cause, and which other issues "
             "it duplicates or relates to", "fix": "a fix"}
FIX_CHIPS = {"yes": "same fix", "part": "same fix (in part)"}
SOURCE = ("Where these come from: some of the listed issues are analysed by an AI coding agent (which agent, "
          "model and version, at the bottom of each issue's page); only confirmed bugs get a root cause and "
          "fixes. \"Measured\" always means that a script ran the tests; the results record the first results and "
          "later changes.")
OLD_PAGES = {
    "closable.html": ("Probably closable", "tests:passing type:confirmed-bug,already-fixed"),
    "now-passing.html": ("Now passing on master", "tests:passing type:confirmed-bug,already-fixed"),
    "cross-fixes.html": ("Fixes that fix other issues", None),
}
# The front page was the issues list until December 2026: an old address of the list (a search, ?q=..., or one
# issue, #N) goes on to issues.html with the same query and fragment. Without JavaScript the front page is shown.
REDIRECT = ('<script>if (new URLSearchParams(location.search).has("q") || /^#\\d+$/.test(location.hash)) '
            'location.replace("issues.html" + location.search + location.hash);</script>')
LISTS = ("issues.html", "fixes.html")  # the pages that run app.js
EVIDENCE_URL = REPO_URL + "/tree/main/suggestions/{}"
ANALYSIS_URL = REPO_URL + "/tree/main/analyses/{}/{}"  # another analysis of an issue: the issue, the run id
# The tool that ran a session (a run line's engine): its name, and how the issue page introduces it.
ENGINE_TEXT = {"codex": ("Codex", "Codex, OpenAI's coding agent,"),
               "claude": ("Claude Code", "Claude Code, Anthropic's coding agent,")}
ACTION_TEXT = {"fixed": "as fixed", "not-a-bug": "as not a bug"}
VERDICT_WORDS = {"agree": "agrees", "agree-in-part": "agrees in part", "disagree": "does not agree"}
FRONT_SECTIONS = (
    ("duplicate", "duplicates", "Duplicates",
     "Close each issue under \u201cclose\u201d as a duplicate of the issue to keep."),
    ("fixed", "fixed", "No longer goes wrong",
     "What the issue reports no longer goes wrong on SymPy master."),
    ("not-a-bug", "not-a-bug", "Not a bug",
     "What the issue reports is correct, documented or intended behaviour."),
)


def e(value):
    return escape(str(value), quote=True)


def issue_url(issue):
    return ISSUE_URL.format(int(issue))


def commit_link(commit):
    return f'<a class="nowrap" href="{e(COMMIT_URL.format(commit))}"><code>{e(commit[:10])}</code></a>'


def day(date):
    return f'<span class="nowrap">{e(date)}</span>'


def models_text(run):
    """The model and reasoning level of a run: "gpt-x, reasoning level high", or per step when they differ."""
    models = list(dict.fromkeys((s["model"], s["effort"]) for s in run["steps"].values()))
    if len(models) == 1:
        return f"{models[0][0]}, reasoning level {models[0][1]}"
    return "; ".join(f"{STEP_TEXT.get(step, step)}: {s['model']}, reasoning level {s['effort']}"
                     for step, s in run["steps"].items())


def outcome(line):
    if line["result"] == "ok":
        return '<span class="ok">passes</span>'
    return f'<span class="bug">fails</span>: {e(SYMPTOM_TEXT[line["kind"]])}'


def sentence(text):
    """Text ending with one full stop."""
    return text.rstrip(".") + "."


def table(headers, rows, num=()):
    """An HTML table in a horizontally scrolling box; `headers` None for a table without a header row."""
    head = "".join(f'<th{" class=num" if i in num else ""}>{h}</th>' for i, h in enumerate(headers or []))
    head = f"<thead><tr>{head}</tr></thead>\n" if headers else ""
    body = "".join("<tr>" + "".join(f'<td{" class=num" if i in num else ""}>{c}</td>' for i, c in enumerate(row))
                   + "</tr>\n" for row in rows)
    return f'<div class="table"><table>\n{head}<tbody>\n{body}</tbody></table></div>\n'


def render_markdown(text):
    """Render a model-written report: raw HTML is shown as text, unsafe links are dropped, images are
    replaced by their alt text, headings start at h3."""
    try:
        import markdown
        from markdown.treeprocessors import Treeprocessor
    except ImportError:
        return f"<pre>{e(text)}</pre>"

    class Clean(Treeprocessor):
        def run(self, root):
            for el in root.iter():
                if el.tag == "img":  # no image is loaded from another site: show its alt text
                    alt = el.get("alt", "")
                    el.tag, el.text = "span", f"[image: {alt}]" if alt else "[image]"
                    el.attrib.clear()
                if re.fullmatch(r"h[1-6]", el.tag):
                    el.tag = f"h{min(6, int(el.tag[1]) + 2)}"
                    el.set("id", "r-" + slug("".join(el.itertext())))
                for attr in ("href", "src"):
                    if el.get(attr) is not None and not SAFE_URL.match(el.get(attr)):
                        del el.attrib[attr]

    md = markdown.Markdown(extensions=["fenced_code", "tables"])
    md.preprocessors.deregister("html_block")
    md.inlinePatterns.deregister("html")
    md.treeprocessors.register(Clean(md), "clean", 5)
    return md.convert(text)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


RULED_OUT = re.compile(r"\b(exclud\w*|reject\w*|rul(?:e|es|ed|ing) (?:\w+ )?out|candidates? (?:\w+ )?(?:checked|"
                       r"considered|examined)|no other issue|unrelated)\b", re.IGNORECASE)


def report_mention(report, issue):
    """Where a report mentions an issue: ("ruled-out", anchor) when the mention is inside a paragraph or list
    about excluded or rejected candidates (or the one right after wording like that), ("mentions", anchor)
    for any other mention, or None. The anchor is the id of the section's heading on the page, or None."""
    anchor, previous, found = None, "", None
    for block in re.split(r"\n\s*\n", report):
        heading = re.match(r"\s*#{1,6}\s+(.*\S)", block)
        if heading:
            anchor = "r-" + slug(plain(heading.group(1)))
        if mentions(block, issue):
            if RULED_OUT.search(block) or RULED_OUT.search(previous):
                return "ruled-out", anchor
            found = found or ("mentions", anchor)
        previous = block
    return found


def mentions(text, issue):
    """Whether Markdown text refers to an issue by number: #N, issue N or a link to it."""
    return bool(re.search(rf"(#|\bissues?\s+|/issues/){issue}\b", text, re.IGNORECASE))


def example_of(name):
    """The example a test belongs to: the part of its name before the first colon ("example 4: pole inside erf"
    and "example 4:pole" belong to "example 4"); None for a name without one, or a control without one."""
    if CONTROL.match(name):
        return None
    return (name.split(":", 1)[0].strip() or None) if ":" in name else None


# A control: a test the analysis added that should pass, named "control, ..." or "example 4: control, ...". A leading
# marker is tried first, so "control: control, x" is a control of no example.
CONTROL = re.compile(r"control(?=[:,\s])[:,]?\s*", re.I)
EXAMPLE_CONTROL = re.compile(r"(?P<ex>[^:]*):\s*control(?=[:,\s])[:,]?\s*", re.I)


def control_name(name):
    """For a test named as a control, its name without the word and its separator ("control, x" and
    "control: x" give "x", "example 4: control, x" gives "example 4: x"); None for any other test."""
    m = CONTROL.match(name)
    if m:
        return name[m.end():]
    m = EXAMPLE_CONTROL.match(name)
    return f'{m["ex"].strip()}: {name[m.end():]}' if m else None


TESTS_NOTE = ("Tests that fail show the bug. Tests that pass are usually controls that {} added itself, nearby "
              "inputs that work, to show where the problem stops; a passing test does not by itself mean the issue "
              "was wrong.")


def natural(text):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", text)]


def examples_text(examples):
    """"example 4" or "examples 3 and 4"."""
    names = [name for name, _ in examples]
    if len(names) == 1:
        return names[0]
    words = [n.split(" ", 1)[1] if n.startswith("example ") else n for n in names]
    head = "examples " if all(n.startswith("example ") for n in names) else ""
    return head + ", ".join(words[:-1]) + " and " + words[-1] if head else ", ".join(names[:-1]) + " and " + names[-1]


def title_html(title):
    """A title as HTML: escaped, with `backtick spans` as code."""
    return "".join(f"<code>{e(piece[1:-1])}</code>" if i % 2 else e(piece)
                   for i, piece in enumerate(re.split(r"(`[^`]+`)", title)))


def json_for_html(data):
    """JSON to embed in a script element: characters the HTML parser would act on are written as escapes."""
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def fix_page_name(issue, name):
    return f"fix-{issue}-{name[:-5] if name.endswith('.diff') else name}.html"


RAW_URL = "https://raw.githubusercontent.com/tilorc-bot/root_cause/main/entries/{}/fixes/{}"


def fix_description(text):
    """The text of a fix before its first `diff --git` line."""
    lines = text.split("\n")
    for n, line in enumerate(lines):
        if line.startswith("diff --git "):
            return "\n".join(lines[:n]).strip()
    return ""


def shorten(text, limit=200, more="..."):
    """Text on one line, cut at about `limit` characters on a word boundary."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit - len(more)].rsplit(" ", 1)[0].rstrip(",;:") + more


# An issue or pull request cited in text: "#N", "issue N", "PR #N", "pull request N" (and plurals).
CITE = re.compile(r"\b(?P<kw>PRs?|pull requests?|issues?)\s+#?(?P<a>\d+)\b|(?<![\w&])#(?P<b>\d+)\b", re.I)


# Text that names another repository: a Markdown link or a URL to anywhere but SymPy's repository, or owner/repo#N.
ELSEWHERE = re.compile(r"\[[^\]\n]*\]\((?P<target>[^)\s]*)[^)\n]*\)|(?P<url>https?://[^\s)]+)"
                       r"|\b(?P<repo>[\w.-]+/[\w.-]+)#\d+")
SYMPY_URL = re.compile(r"https?://github\.com/sympy/sympy(?:[/#?]|$)", re.I)


def elsewhere(text):
    """The spans of text that refer to another repository, where a number is not a SymPy citation."""
    spans = []
    for m in ELSEWHERE.finditer(text):
        target = m["target"] if m["target"] is not None else m["url"]
        if (not SYMPY_URL.match(target)) if target is not None else m["repo"].lower() != "sympy/sympy":
            spans.append(m.span())
    return spans


def citations(text, own, largest, types=None):
    """The issues and pull requests a text cites: [(n, kind, start, end)] with kind "pull", "issue", or None
    when unknown. The tracker data (`types`: number to "issue" or "pull") decides when it knows the number;
    else the words ("PR", "issue"); a bare #N is unknown. Only numbers from 1 to `largest`, not the issue's
    own number, and not in a reference to another repository."""
    found, skip = [], elsewhere(text)
    for m in CITE.finditer(text):
        digits = m["a"] or m["b"]
        if len(digits) > 7 or not 1 <= int(digits) <= largest or int(digits) == own:
            continue
        if any(start <= m.start() < end for start, end in skip):
            continue
        word = (m["kw"] or "").lower()
        kind = (types or {}).get(int(digits)) or ("pull" if word.startswith("p") else "issue" if word else None)
        found.append((int(digits), kind, m.start(), m.end()))
    return found


def cited(text, own, largest, types=None):
    """[[n, kind], ...]: each number once, in order, with the first kind known for it."""
    kinds = {}
    for n, kind, _, _ in citations(text, own, largest, types):
        kinds[n] = kinds.get(n) or kind
    return [[n, kind] for n, kind in kinds.items()]


def cite_url(n, kind):
    return f"https://github.com/sympy/sympy/{'pull' if kind == 'pull' else 'issues'}/{n}"


def claims_of(cause):
    """The issues a cause.json names, as same_cause_as items: those of same_cause_as (formats 1 and 2), or each
    candidate (format 3) as an item without a kind whose part is the candidate's why."""
    cause = cause or {}
    if "same_cause_as" in cause:
        return cause["same_cause_as"]
    return [{"issue": c["issue"], "part": c["why"]} for c in cause.get("candidates", [])]


def passage(issue, claim):
    """One part of a link, read defensively: {"part", "quote", "url"}. "quote" is the first words of the part
    in the issue (one line, at most 200 characters) and "url" a link straight to the passage on GitHub: to the
    comment the part is in, with the quote's first 8 words as a text fragment. Both are None when the analysis
    gives neither (every analysis before they existed)."""
    quote, comment = claim.get("quote"), claim.get("comment")
    quote = " ".join(quote.split())[:200] if isinstance(quote, str) and quote.strip() else None
    if isinstance(comment, str) and comment.isdigit():
        comment = int(comment)
    comment = comment if type(comment) is int and comment > 0 else None
    url = None
    if quote or comment:
        fragment = f"issuecomment-{comment}" if comment else ""
        if quote:
            words = " ".join(quote.split()[:8])
            fragment += ":~:text=" + urllib.parse.quote(words, safe="").replace("-", "%2D")
        url = f"https://github.com/sympy/sympy/issues/{int(issue)}#{fragment}"
    own = claim.get("own_part")
    own = " ".join(own.split()) if isinstance(own, str) and own.strip() else None
    return {"part": claim["part"], "quote": quote, "url": url, "own_part": own}


# How much of an issue a duplicate link covers. Written by the issue's own analysis, `own_part` says which part of
# this issue it is (absent in older analyses); written by another analysis, `part` says which part of this one.
WHOLE = ("the whole issue", "whole issue", "the entire issue")
NOT_REPORTED = "not reported in this issue:"


PARTIAL_TIP = {"part": "part of this issue duplicates it; ", "in-part": "it duplicates part of this issue; ",
               "side": "a failure found while analysing this issue duplicates it; ",
               "unknown": "judged a duplicate, how much of this issue is not recorded; "}


def read_long_reports(root):
    """The issues in long_reports.txt (one number per line, # comments): reports that list many separate defects,
    whose matches are left out of the list's default view."""
    path = Path(root) / "long_reports.txt"
    numbers = set()
    for line in (path.read_text(encoding="utf-8").splitlines() if path.is_file() else []):
        line = line.split("#", 1)[0].strip()
        if line.isdigit():
            numbers.add(int(line))
    return numbers


def own_extent(own_part):
    """A duplicate link written by the issue's own analysis: "whole", "part", "side" (a failure the issue does
    not report) or "unknown" (no own_part)."""
    if own_part is None:
        return "unknown"
    own = own_part.strip().lower()
    return "whole" if own == "the whole issue" else "side" if own.startswith(NOT_REPORTED) else "part"


def incoming_extent(part):
    """A duplicate link written by another analysis about this issue: "whole" or "in-part"."""
    return "whole" if part.strip().lower() in WHOLE else "in-part"


def passages_html(items, full_stop=True, prose=e):
    """The parts of a link, escaped (with `prose`, which may also link citations), each followed by its quote
    (or "this part") linked to the passage; as a sentence's end (with one full stop) unless `full_stop` is
    false."""
    out = []
    for p in items:
        html = prose(p["part"])
        if p["url"] and p["quote"]:
            html += f', beginning <a href="{e(p["url"])}">"{e(p["quote"])}"</a>'
        elif p["url"]:
            html += f' (<a href="{e(p["url"])}">this part</a>)'
        out.append(html)
    html = "; ".join(out)
    return html if not full_stop or html.endswith(".") else html + "."


def cite_escaped(text, own, largest, types=None):
    """Escaped text with its citations linked to SymPy's tracker (the matched text is already escaped)."""
    out, at = [], 0
    for n, kind, start, end in citations(text, own, largest, types):
        out += [text[at:start], f'<a href="{cite_url(n, kind)}">{text[start:end]}</a>']
        at = end
    return "".join(out) + text[at:]


def cite_prose(html, own, largest, types=None):
    """Escaped text, or rendered Markdown, with explicit citations (#N, issue N, PR #N, pull request N) linked
    to SymPy's tracker; never inside a tag, a link, code (a code element, a block, or `backquoted` text), and
    never another repository's reference. No link to an analysis here, to keep prose readable."""
    out, inside = [], 0
    for piece in re.split(r"(<[^>]*>|`[^`]*`)", html):
        tag = re.match(r"<(/?)(\w+)", piece)
        if tag and tag[2].lower() in ("a", "code", "pre"):
            inside = max(0, inside + (-1 if tag[1] else 1))
        if piece.startswith(("<", "`")) or inside:
            out.append(piece)
        else:
            out.append(cite_escaped(piece, own, largest, types))
    return "".join(out)


def analysis_link(issue):
    """The small link to the catalogue's page on an issue, after a link to the issue itself."""
    return f' <span class="analysis">(<a href="{issue}.html">analysis</a>)</span>'


# The external-link glyph after a row's own number; the same drawing is in app.js (EXT).
EXT_ICON = ('<svg class="ext" viewBox="0 0 16 16" width="11" height="11" aria-hidden="true"><path d="M9.5 2.5h4v4M13.5 '
            '2.5 7.5 8.5M11.5 9.5v3a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1h3" fill="none" '
            'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def num_html(issue):
    """A row's own number, #N with the external-link glyph, linking to the SymPy issue (numHTML in app.js)."""
    n = int(issue)
    return (f'<a class="inum" href="{e(issue_url(n))}" aria-label="open issue {n} on GitHub" '
            f'title="Open issue {n} on GitHub">#{n}{EXT_ICON}</a>')


def cite_html(text, own, largest, types=None, analysed=()):
    """The text, escaped, with each citation a link to SymPy's tracker built from the parsed number, and the
    link to the analysis of a cited issue that has one."""
    out, at = [], 0
    for n, kind, start, end in citations(text, own, largest, types):
        out += [e(text[at:start]), f'<a href="{cite_url(n, kind)}">{e(text[start:end])}</a>'
                + (analysis_link(n) if n in analysed else "")]
        at = end
    return "".join(out) + e(text[at:])


def first_paragraph(text):
    """The first paragraph of prose in Markdown text: headings, quotes, lists, tables and code are skipped."""
    lines, fence = [], False
    for raw in text.split("\n"):
        line = raw.strip()
        if line.startswith(("```", "~~~")):
            fence = not fence
        elif not fence and line and not line.startswith(("#", ">", "|", "<")) \
                and not re.match(r"([-*+]|\d+\.)\s", line):
            lines.append(line)
            continue
        if lines and not fence:
            break
    return " ".join(lines)


def plain(text):
    """Markdown inline syntax removed: links and images keep their text, inline code its content
    verbatim, and emphasis in the prose around it its content."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    pieces = re.split(r"(`+[^`]*`+)", text)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r"(\*\*|__|\*)(\S(?:.*?\S)?)\1", r"\2", pieces[i])
    for i in range(1, len(pieces), 2):
        pieces[i] = pieces[i].strip("`")
    return " ".join("".join(pieces).split())


def one_line_cause(report):
    """The first sentence or two of the report's first paragraph, as plain text of about 200 characters."""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", plain(first_paragraph(report)))
    text = sentences[0]
    if len(text) < 80 and len(sentences) > 1:
        text += " " + sentences[1]
    text = shorten(text)
    return text[:-1] + "." if text.endswith(":") else text


def fix_areas(text):
    """The SymPy subpackages a fix changes, from the paths of its parsed files ("sympy" for a file directly in
    sympy/); files in tests/ folders and outside sympy/ (such as doc/) are ignored."""
    return modules(parse_diff(split_fix(text)[1]))


def duration(seconds):
    if seconds is None:
        return "not recorded"
    minutes, s = divmod(round(seconds), 60)
    return f"{minutes} min {s} s" if minutes else f"{s} s"


TOKEN_PARTS = (("input_tokens", "cached_input_tokens", "cached"),
               ("output_tokens", "reasoning_output_tokens", "reasoning"))


def tokens(counts):
    """The named counts, without a total: cached input is part of input, reasoning part of output."""
    if not counts:
        return "not recorded"
    counts, parts = dict(counts), []
    for whole, part, label in TOKEN_PARTS:
        if whole in counts:
            text = f"{whole.split('_')[0]} {counts.pop(whole):,}"
            if part in counts:
                text += f" (of which {label} {counts.pop(part):,})"
            parts.append(text)
    parts += [f"{e(k)} {v:,}" for k, v in counts.items()]
    return ", ".join(parts)


def label_color(value):
    """A label colour as six lower-case hex digits, or None: tracker-written text is not trusted."""
    return value.lower() if isinstance(value, str) and re.fullmatch(r"[0-9a-fA-F]{6}", value) else None


STAMP = re.compile(r"\d{4}-\d{2}-\d{2}T[\d:.]+Z")
# Why an issue was closed, as the tracker says it (its state reason); any other value is not shown.
CLOSED_AS = {"completed": "closed as completed", "not_planned": "closed as not planned",
             "duplicate": "closed as a duplicate"}


def tracker_data(value):
    """The opening date, labels, comment count, linked pull requests, and when and why it was closed of one issue,
    checked."""
    created, closed, reason = value.get("created"), value.get("closed"), value.get("reason")
    labels = value.get("labels") if isinstance(value.get("labels"), list) else []
    prs = value.get("prs") if isinstance(value.get("prs"), list) else [] if "prs" in value else None
    comments = value.get("comments")
    return {
        "created": created if isinstance(created, str) and STAMP.fullmatch(created) else None,
        "closed": closed if isinstance(closed, str) and STAMP.fullmatch(closed) else None,
        "reason": reason if reason in CLOSED_AS else None,
        "labels": [[label["name"], label_color(label.get("color"))] for label in labels
                   if isinstance(label, dict) and isinstance(label.get("name"), str)],
        "comments": comments if type(comments) is int and comments >= 0 else None,
        "prs": None if prs is None else [pr["number"] for pr in prs
                                         if isinstance(pr, dict) and type(pr.get("number")) is int],
        "prs_open": sum(1 for pr in prs or [] if isinstance(pr, dict) and pr.get("state") == "open"),
    }


def suggestion_fields(r):
    """(field, issue) for every issue a valid suggestion record names, in the order of its fields."""
    suggested = r["found"]["suggested"]
    return ([("close", n) for n in r["close"]] + ([("keep", r["keep"])] if "keep" in r else [])
            + [("found.suggested.close", n) for n in suggested["close"]]
            + ([("found.suggested.keep", suggested["keep"])] if "keep" in suggested else [])
            + [("checked.keep_open", k["issue"]) for k in (r.get("checked") or {}).get("keep_open", [])])


class Catalogue:
    """The entries and both tables, with what the pages derive from them."""

    def __init__(self, root, titles=None):
        root = Path(root)
        self.long_reports = read_long_reports(root)
        self.titles, self.states, self.tracker, self.types = {}, {}, {}, {}
        # When the tracker data was fetched (UTC), for the footer.
        fetched = (titles or {}).get("fetched")
        stamp = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"
        self.fetched = fetched if isinstance(fetched, str) and re.fullmatch(stamp, fetched) else None
        for key, value in (titles or {}).items():
            if not str(key).isdigit():
                continue
            if isinstance(value, str):
                value = {"title": value}
            if not isinstance(value, dict):
                continue
            if isinstance(value.get("title"), str):
                self.titles[int(key)] = value["title"]
            if value.get("state") in ("open", "closed"):
                self.states[int(key)] = value["state"]
            self.tracker[int(key)] = tracker_data(value)
            if value.get("type") in ("issue", "pull"):
                self.types[int(key)] = value["type"]  # what the number is on SymPy's tracker
        # The suggestions of issues to close (suggestions.jsonl): records with a problem of their own are left
        # out; tools/check_suggestions.py reports them. So is a record that names a pull request where it means an
        # issue, which only the tracker data can tell: build_site.py reports it (suggestion_problems).
        self.suggestions, self.suggestion_problems = [], []
        for r in load_suggestions(root / "suggestions.jsonl")[0]:
            fields = {}  # each number once, with the first field that names it
            for field, n in suggestion_fields(r):
                fields.setdefault(n, field)
            pulls = [f"{field} names pull request {n}" for n, field in fields.items() if self.types.get(n) == "pull"]
            self.suggestion_problems += [f"suggestions.jsonl: record {r['id']} left out: {p}" for p in pulls]
            if not pulls:
                self.suggestions.append(r)
        self.runs = read_jsonl(root / "runs.jsonl")
        self.log = read_jsonl(root / "measurements.jsonl")
        self.state = read_state(root)
        self.run_by_id = {r["id"]: r for r in self.runs}
        self.current = current_runs(self.runs, root)
        self.entries = {}
        folders = (root / "entries").iterdir() if (root / "entries").is_dir() else []
        for folder in sorted((p for p in folders if p.is_dir() and p.name.isdigit()), key=lambda p: int(p.name)):
            self.entries[int(folder.name)] = self.read_entry(folder)
        # The model's claims: the issues each entry names in same_cause_as, and who names each issue.
        # Each claim has a kind: "duplicate" or "same-cause" (entry format 2); a claim without one (format 1)
        # is "same-cause". A candidate (entry format 3) is read as a claim without a kind, its why as the
        # part (see claims_of). An issue named more than once is one claim, with the parts joined and the stronger
        # kind. The parts are also kept by kind (self.kind_parts), since one analysis can call some parts of
        # another issue duplicates and others the same or a related root cause.
        self.claims, self.named_by, self.kinds, self.kind_parts = {}, {}, {}, {}
        for issue, entry in self.entries.items():
            parts = {}
            for claim in claims_of(entry["cause"]):
                parts.setdefault(claim["issue"], []).append(claim["part"])
                kind = "duplicate" if claim.get("kind") == "duplicate" else "same-cause"
                self.kind_parts.setdefault((issue, claim["issue"]), {}).setdefault(kind, []).append(
                    passage(claim["issue"], claim))
                if self.kinds.get((issue, claim["issue"])) != "duplicate":
                    self.kinds[issue, claim["issue"]] = kind
            named = [(other, "; ".join(p)) for other, p in parts.items()]
            if named:
                self.claims[issue] = named
            for other, part in named:
                self.named_by.setdefault(other, []).append((issue, part))
        current = set(self.current.values())
        # Last baseline line per check of each current run, and every baseline line in order.
        self.history = {}
        for line in self.log:
            if "with_fix" not in line and line["run"] in current:
                self.history.setdefault(line["check"], []).append(line)
        # The last with-fix line for each (check, run, fix, fix run), between current runs, and the
        # baseline result it was measured against (the last baseline line before it in the log).
        last, baseline, self.base_result = {}, {}, {}
        for line in self.log:
            if "with_fix" not in line:
                baseline[line["check"], line["run"]] = line["result"]
            elif line["run"] in current and line["fix_run"] in current and line.get("kind") != "timeout":
                # A time-out with a fix applied is not shown as the fix's effect: it may be the load.
                key = line["check"], line["run"], line["with_fix"], line["fix_run"]
                last[key] = line
                self.base_result[key] = baseline.get((line["check"], line["run"]))
        self.fix_effects = list(last.values())

    def effect(self, line):
        """What a with-fix line says the fix does: "pass" (BUG to OK), "fail" (OK to BUG) or
        "changed" (BUG to BUG of another kind)."""
        if line["result"] == "ok":
            return "pass"
        key = line["check"], line["run"], line["with_fix"], line["fix_run"]
        return "fail" if self.base_result.get(key) == "ok" else "changed"

    def read_entry(self, folder):
        entry = {"issue": int(folder.name), "triage": json.loads((folder / "triage.json").read_text("utf-8")),
                 "script": (folder / "repro.py").is_file(), "report": None, "cause": None, "fixes": []}
        if (folder / "report.md").is_file():
            entry["report"] = (folder / "report.md").read_text("utf-8")
        if (folder / "cause.json").is_file():
            entry["cause"] = json.loads((folder / "cause.json").read_text("utf-8"))
        if (folder / "fixes").is_dir():
            entry["fixes"] = [(p.name, p.read_text("utf-8")) for p in sorted((folder / "fixes").glob("*.diff"))]
        return entry

    def verdict(self, issue):
        return self.entries[issue]["triage"]["verdict"]

    def run(self, issue):
        return self.run_by_id.get(self.current.get(issue))

    def tool(self, issue):
        """The name of the tool that made the issue's default analysis: Codex or Claude Code."""
        return ENGINE_TEXT[engine(self.run(issue) or {})][0]

    def tools(self, issues):
        """The tools that made the default analyses of these issues (those analysed), in ENGINE_TEXT's order."""
        names = {self.tool(i) for i in issues if i in self.entries}
        return [name for name, _ in ENGINE_TEXT.values() if name in names]

    def judgement(self, issues):
        """Whose judgement a link is, for the analyses of these issues that make it: "Codex's judgement", or
        "Codex's and Claude Code's judgement" when they were made by different tools."""
        tools = self.tools(issues)
        return " and ".join(f"{name}'s" for name in tools) + " judgement" if tools else "the analyses' judgement"

    def claimants(self, a, b, kind=None):
        """Of issues a and b, those whose analysis links the other (with this kind, when given)."""
        return [x for x, y in ((a, b), (b, a)) if (kind in self.link_kinds(x, y) if kind else self.link_kinds(x, y))]

    def checks(self, issue):
        """Map each check of the issue's current run to its baseline lines, in the order first measured."""
        prefix = f"{issue}/"
        return {c: lines for c, lines in self.history.items() if c.startswith(prefix)}

    def failing(self, issue):
        return [lines[-1] for lines in self.checks(issue).values() if lines[-1]["result"] == "bug"]

    def symptom(self, issue):
        kinds = {line["kind"] for line in self.failing(issue)}
        return ", ".join(k for k in KINDS if k in kinds)

    def now_passing(self, issue):
        """Checks that were BUG when published and whose latest baseline is OK: their latest lines."""
        return [lines[-1] for lines in self.checks(issue).values()
                if lines[0]["result"] == "bug" and lines[-1]["result"] == "ok"]

    def effects(self, fix_issue=None, check_issue=None, result="ok", others=True):
        """Last with-fix lines with this result, of fixes of `fix_issue` and/or on checks of `check_issue`."""
        out = []
        for line in self.fix_effects:
            fi, ci = int(line["with_fix"].split("/")[0]), int(line["check"].split("/")[0])
            if line["result"] != result or (fi != ci) != others:
                continue
            if (fix_issue is None or fi == fix_issue) and (check_issue is None or ci == check_issue):
                out.append(line)
        return out

    def shared_effects(self, fix_issue=None, check_issue=None):
        """The with-fix lines where a fix of one issue makes a test of ANOTHER issue pass that fails on SymPy
        master now: the only measurements that link two issues. An older one (the test passes on master now)
        stays in the history table but links nothing."""
        return [m for m in self.effects(fix_issue, check_issue)
                if m["check"] in self.target_checks(int(m["check"].split("/")[0]))]

    def supported(self, a, b):
        """Whether a fix of one of the two issues makes a currently failing test of the other pass."""
        return bool(self.shared_effects(a, b) or self.shared_effects(b, a))

    def one_line(self, issue):
        """One line on the issue: the start of the report for a confirmed bug, else of the reason; the reason
        also when the report's start uses the catalogue's own words (the full report stays on the page)."""
        entry = self.entries[issue]
        start = one_line_cause(entry["report"]) if entry["report"] else ""
        if start and not INTERNAL_WORDS.search(start):
            return start
        return shorten(entry["triage"]["reason"])

    def areas(self, issue):
        return sorted(set().union(*(fix_areas(text) for _, text in self.entries[issue]["fixes"])))

    def best_fix(self, issue):
        """(n, m, fix): of the m checks that failed when the entry was published, the most that one
        fix makes pass (combined.diff on a tie). None when the entry has no fix."""
        fixes = self.entries[issue]["fixes"]
        if not fixes:
            return None
        failed = {check for check, lines in self.checks(issue).items() if lines[0]["result"] == "bug"}
        scores = []
        for name, _ in fixes:
            passing = {m["check"] for m in self.fix_effects
                       if m["with_fix"] == f"{issue}/{name}" and m["result"] == "ok" and m["check"] in failed}
            scores.append((len(passing), name == "combined.diff", name))
        n, _, name = max(scores)
        return n, len(failed), name

    def fix_state(self, issue):
        """For a confirmed entry: "passes" (a fix makes every failing check pass), "partial" (some but
        not all), "nothing" (none of them) or "none" (no fix file); None when its fixes are not
        measured yet, and for other verdicts."""
        if self.verdict(issue) != "confirmed":
            return None
        best = self.best_fix(issue)
        if best is None:
            return "none"
        n, m, _ = best
        if not m:
            return None
        return "passes" if n == m else "partial" if n else "nothing"

    def measured_with(self, issue):
        """Measured links in either direction: a fix of this issue makes another issue's check pass,
        or a fix of another issue makes a check of this one pass."""
        return self.shared_effects(fix_issue=issue) + self.shared_effects(check_issue=issue)

    def shares(self, issue):
        out = ["measured"] if self.measured_with(issue) else []
        if any(self.names(b, issue) for b, _ in self.claims.get(issue, [])):
            out.append("both")
        if self.claims.get(issue):
            out.append("names")
        if self.named_by.get(issue):
            out.append("named-by")
        if self.claims.get(issue) or self.named_by.get(issue):
            out.append("named")
        return out or ["none"]

    def shared_text(self, issue):
        """One line on what is said or measured about this issue's shared cause."""
        parts = []
        named = self.claims.get(issue, [])
        if named:
            back = sum(self.names(b, issue) for b, _ in named)
            parts.append(f"names {len(named)} {'issue' if len(named) == 1 else 'issues'}"
                         + (f", {back} named back" if back else ""))
        others = [a for a, _ in self.named_by.get(issue, []) if not self.names(issue, a)]
        if others:
            parts.append("named by " + ", ".join(map(str, others)))
        fixes_others = sorted({int(m["check"].split("/")[0]) for m in self.shared_effects(fix_issue=issue)})
        if fixes_others:
            parts.append("measured: fix makes checks of " + ", ".join(map(str, fixes_others)) + " pass")
        fixed_by = sorted({int(m["with_fix"].split("/")[0]) for m in self.shared_effects(check_issue=issue)})
        if fixed_by:
            parts.append("measured: a fix of " + ", ".join(map(str, fixed_by)) + " makes checks pass")
        return "; ".join(parts)

    def fix_score(self, issue):
        """[n, m] for a measured fix: the best fix makes n of the m failing checks pass; else None."""
        if self.fix_state(issue) in (None, "none"):
            return None
        n, m, _ = self.best_fix(issue)
        return [n, m]

    def fix_text(self, issue):
        state = self.fix_state(issue)
        if state is None:
            return "fix: results pending" if self.verdict(issue) == "confirmed" else ""
        if state == "none":
            return "no fix"
        n, m, _ = self.best_fix(issue)
        return (f"best fix: {n} of {m} failing tests pass" if state == "partial" else
                f"fix: {n} of {m} failing tests pass")

    def record(self, issue):
        """The row of the list for an entry, or for an issue that is only named by entries."""
        tracker = self.tracker.get(issue) or {"created": None, "labels": [], "comments": None, "prs": None,
                                              "prs_open": 0}
        row = {"n": issue, "title": self.titles.get(issue, ""), "state": self.states.get(issue),
               "created": tracker["created"], "labels": tracker["labels"], "comments": tracker["comments"],
               "prs": None if tracker["prs"] is None else len(tracker["prs"]), "prs_open": tracker["prs_open"],
               "claim": self.claim(issue), "samefix": self.samefix(issue), "dups": len(self.linked(issue)),
               "repro": self.reproduces(issue),
               "names": [[b, part, self.statuses(issue, b)] for b, part in self.claims.get(issue, [])],
               # Who links this issue: [a, parts, kind, [[part as HTML (escaped, citations linked), quote,
               # url to the passage, extent of a duplicate ("whole" or "in-part"), a's own part as HTML], ...],
               # the tool that made a's analysis].
               "named_by": [[a, part, kind, [self.named_item(a, kind, p) for p in self.link_items(a, issue)[kind]],
                             self.tool(a)]
                            for a, _ in self.named_by.get(issue, [])
                            for kind, part in self.link_kinds(a, issue).items()],
               "linked": sorted(self.linked(issue)), **self.link_marks(issue), **self.duplicate_rows(issue),
               "shares": self.shares(issue), "shared_text": self.shared_text(issue)}
        if issue not in self.entries:
            return dict(row, entry=False, verdict=None, reason="", cause="", area=[], symptom=[], failing=None,
                        checks=None, status=None, fix=None, fix_text="", fix_score=None, date=None, time=None,
                        checknames=[], gist="", cites=[], fixes=0)
        checks = self.checks(issue)
        failing = self.failing(issue)
        run = self.run(issue)
        reason = self.entries[issue]["triage"]["reason"]
        return dict(row, entry=True, tool=self.tool(issue), verdict=self.verdict(issue), reason=reason,
                    cause=self.one_line(issue), area=self.areas(issue),
                    symptom=[k for k in KINDS if k in {m["kind"] for m in failing}],
                    failing=len(failing) if checks else None, checks=len(checks) or None,
                    status=("failing" if failing else "passing") if checks else None,
                    fix=self.fix_state(issue), fix_text=self.fix_text(issue), fix_score=self.fix_score(issue),
                    date=run["date"] if run else None, time=run["id"].split("-", 1)[1] if run else None,
                    checknames=[c.split("/", 1)[1] for c in checks],
                    # Without tests, the row says why the issue is worth reading: the start of the reason.
                    gist="" if checks or self.entries[issue]["script"] else shorten(reason, 160, "\u2026"),
                    cites=[[n, kind, n in self.entries]
                           for n, kind in cited(reason, issue, self.largest(), self.types)],
                    fixes=len(self.entries[issue]["fixes"]))

    def largest(self):
        """The largest issue number the catalogue knows: citations of larger numbers are not links."""
        if not hasattr(self, "_largest"):
            self._largest = max([*self.entries, *self.titles, *self.named_by, *self.tracker], default=0)
        return self._largest

    def prose(self, text, own=0):
        """Model-written plain text, escaped, with its citations linked to SymPy's tracker."""
        return cite_prose(e(text), own, self.largest(), self.types)

    def reproduces(self, issue):
        """From the latest results, for any issue with tests: "yes" when a test fails on SymPy master now,
        "no-longer" when every test passes; None without tests or results."""
        if issue not in self.entries or not self.checks(issue):
            return None
        return "yes" if self.failing(issue) else "no-longer"

    def records(self):
        """Every entry, and every issue an entry names that has no entry, newest issue first."""
        return [self.record(i) for i in sorted(set(self.entries) | set(self.named_by), reverse=True)]

    def names(self, a, b):
        return any(other == b for other, _ in self.claims.get(a, []))

    def part(self, a, b):
        return next(part for other, part in self.claims[a] if other == b)

    def fix_level(self, fix_issue, check_issue):
        """What the best fix of one issue does to the other issue's currently failing tests: "full" when it
        makes all of them pass, or all failing tests of at least one of the other issue's examples; "part" when
        it makes some pass; else None (also when it makes none of them pass)."""
        detail = self.cover_detail(fix_issue, check_issue)
        if detail is None:
            return None
        return "full" if detail["full"] or detail["examples"] else "part"

    def fix_cover(self, fix_issue, check_issue):
        """(k, m, fix): the best fix of one issue makes k of the other issue's m currently failing tests pass
        (k > 0); None when no fix of the one makes any of them pass."""
        detail = self.cover_detail(fix_issue, check_issue)
        return None if detail is None else (detail["k"], detail["m"], detail["fix"])

    def has_examples(self, issue):
        return any(example_of(check.split("/", 1)[1]) for check in self.checks(issue))

    def cover_detail(self, fix_issue, check_issue, fix=None):
        """What the best fix of one issue (or the given fix) does to the other issue's currently failing tests:
        {"k", "m", "fix", "full", "examples"}, where examples are the other issue's examples whose failing tests
        it all makes pass, each (name, number of failing tests). The best fix completes most; None when no fix
        of the one makes any of them pass."""
        made = {}
        for line in self.shared_effects(fix_issue, check_issue):
            if fix is None or line["with_fix"] == fix:
                made.setdefault(line["with_fix"], set()).add(line["check"])
        if not made:
            return None
        target = self.target_checks(check_issue)
        groups = {}
        if self.has_examples(check_issue):
            for check in target:
                example = example_of(check.split("/", 1)[1])
                if example:
                    groups.setdefault(example, set()).add(check)
            # A failing control is counted with its example, but an example whose failing tests are all
            # controls is no example of the bug.
            groups = {ex: tests for ex, tests in groups.items()
                      if any(control_name(t.split("/", 1)[1]) is None for t in tests)}

        lines = {}
        for line in self.shared_effects(fix_issue, check_issue):
            lines.setdefault(line["with_fix"], []).append(line)

        def detail(name, checks):
            examples = sorted(((ex, len(tests)) for ex, tests in groups.items() if tests <= checks),
                              key=lambda item: natural(item[0]))
            partial = sorted(((ex, len(tests & checks), len(tests)) for ex, tests in groups.items()
                              if 0 < len(tests & checks) < len(tests)), key=lambda item: natural(item[0]))
            k = len(target & checks)
            last = max(lines[name], key=lambda m: (m["date"], m["commit"]))
            return {"k": k, "m": len(target), "fix": name, "full": bool(target) and k == len(target),
                    "examples": examples, "partial": partial, "measured": (last["commit"], last["date"]),
                    "passing": sorted((c.split("/", 1)[1] for c in target & checks), key=natural)}

        return max((detail(name, checks) for name, checks in made.items()),
                   key=lambda d: (d["full"], len(d["examples"]), d["k"], d["fix"]))

    def fix_records(self):
        """One record per fix of every issue: what it changes and what it makes pass."""
        records = []
        for issue, entry in self.entries.items():
            run = self.run(issue)
            failed = {check for check, lines in self.checks(issue).items() if lines[0]["result"] == "bug"}
            for name, text in entry["fixes"]:
                full = f"{issue}/{name}"
                description, diff = split_fix(text)
                files = parse_diff(diff)
                own = [m for m in self.fix_effects if m["with_fix"] == full and m["check"] in failed]
                passing = {m["check"] for m in own if m["result"] == "ok"}
                measured = max(own, key=lambda m: (m["date"], m["commit"])) if own else None
                pending = not self.checks(issue)
                passes = (None if pending or not failed else "all" if passing >= failed
                          else "some" if passing else "none")
                others = []
                for other in sorted({int(m["check"].split("/")[0]) for m in self.shared_effects(fix_issue=issue)
                                     if m["with_fix"] == full}):
                    d = self.cover_detail(issue, other, full)
                    others.append([other, d["k"], d["m"], [ex for ex, _ in d["examples"]]])
                breaks = [m["check"] for m in self.fix_effects if m["with_fix"] == full and self.effect(m) == "fail"]
                records.append({
                    "id": full, "n": issue, "name": name, "page": fix_page_name(issue, name), "tool": self.tool(issue),
                    "title": self.titles.get(issue, ""), "line": description.split("\n", 1)[0].strip(),
                    "description": description, "files": [f["path"] for f in files], "paths": paths(files),
                    "statuses": [f["status"] for f in files], "modules": sorted(modules(files)),
                    "search": description + "\n" + changed_lines(files),
                    "added": sum(f["added"] for f in files), "removed": sum(f["removed"] for f in files),
                    "tests": None if passes is None else [len(passing), len(failed)],
                    "still": sorted(c.split("/", 1)[1] for c in failed - passing) if passes else [],
                    "passing": sorted((c.split("/", 1)[1] for c in passing), key=natural),
                    "measured": [measured["commit"], measured["date"]] if measured and passes else None,
                    "passes": passes or "pending", "others": others, "also": bool(others), "breaks": breaks,
                    "combined": name == "combined.diff", "several": len(entry["fixes"]),
                    "tests_files": any(is_test_file(path) for path in paths(files)),
                    "commit": run["sympy_commit"] if run else None, "date": run["date"] if run else None,
                    "overlap": []})
        by_path = {}
        for r in records:
            for path in r["paths"]:
                by_path.setdefault(path, set()).add(r["n"])
        for r in records:
            r["overlap"] = sorted({n for path in r["paths"] for n in by_path[path]} - {r["n"]})
        return records

    def model_view(self, a, b):
        """What the analysis of issue a said about issue b: ("names", part) when it lists b; ("ruled-out",
        anchor) when its report mentions b among excluded candidates; ("mentions", anchor) when it mentions b
        otherwise; ("silent", None)."""
        if self.names(a, b):
            return "names", self.part(a, b)
        report = (self.entries.get(a) or {}).get("report")
        return (report and report_mention(report, b)) or ("silent", None)

    def claimed_by_model(self, a, b):
        """For a measured link between a and b, what either analysis said: "yes", "considered and
        ruled out", "mentioned, not linked" or "not mentioned"."""
        views = {self.model_view(a, b)[0], self.model_view(b, a)[0]}
        for view, text in (("names", "yes"), ("ruled-out", "considered and ruled out"),
                           ("mentions", "mentioned, not linked")):
            if view in views:
                return text
        return "not mentioned"

    def target_checks(self, issue):
        """The tests of an issue that fail on SymPy master now: what another issue's fix is measured against."""
        return {m["check"] for m in self.failing(issue)}

    def link_kinds(self, a, b):
        """What entry a says about issue b, by kind: {kind: its parts joined}, in the order first written."""
        return {kind: "; ".join(p["part"] for p in parts) for kind, parts in self.kind_parts.get((a, b), {}).items()}

    def link_items(self, a, b):
        """What entry a says about issue b, by kind: {kind: [passage(...), ...]}, each part with its quote and
        its link to the passage on GitHub when the analysis gives them."""
        return self.kind_parts.get((a, b), {})

    def kinds_between(self, a, b):
        """Every kind of link the analyses made between the two issues, in either direction."""
        return set(self.link_kinds(a, b)) | set(self.link_kinds(b, a))

    def claim_kind(self, a, b):
        """"duplicate" when either entry names the other as a duplicate, "same-cause" when either names the
        other otherwise, else None."""
        kinds = {self.kinds.get((a, b)), self.kinds.get((b, a))}
        return "duplicate" if "duplicate" in kinds else "same-cause" if "same-cause" in kinds else None

    def evidence(self, a, b):
        """What the cross-check found for issues a and b: "yes" when a fix of either makes every failing
        check of the other pass, "part" when some, "no" otherwise."""
        levels = {self.fix_level(a, b), self.fix_level(b, a)}
        return "yes" if "full" in levels else "part" if "part" in levels else "no"

    def claim(self, issue):
        """The row's claim chip: "duplicate" or "same-cause", the strongest over its links, or None."""
        kinds = {self.claim_kind(issue, other) for other in self.linked(issue)}
        return "duplicate" if "duplicate" in kinds else "same-cause" if "same-cause" in kinds else None

    def samefix(self, issue):
        """The row's measurement chip: "yes" (a fix makes all currently failing tests of the other pass, either
        way) or "part" (some), the strongest over its links; "no" when the issue has been compared with the
        others (its fixes and tests tried against theirs) and none was found; None when never compared."""
        evidence = {self.evidence(issue, other) for other in self.linked(issue)}
        if "yes" in evidence or "part" in evidence:
            return "yes" if "yes" in evidence else "part"
        return "no" if self.compared(issue) else None

    def compared(self, issue):
        """Whether the issue's analysis has been tried against the other issues (listed in state.json)."""
        return issue in self.current and self.current[issue] in set(self.state["cross_checked_runs"])

    def link_marks(self, issue):
        """The row's two link marks: {"dup", "dup_tip", "rel", "rel_tip"}. A state is "confirmed" when a fix
        confirms a link of that kind (the same fix, in full or for a complete example), "judged" when there are
        only the analyses' judgements (or links confirmed in part), None without links of that kind. Related links
        include a same fix with an issue that no analysis links."""
        links = {"dup": [], "rel": []}
        for other in self.linked(issue):
            kinds, evidence = self.kinds_between(issue, other), self.evidence(issue, other)
            extents = {x for x, _, _ in self.duplicates(issue, other)}
            # The duplicate mark only for a link that covers the whole of this issue; one that covers a part of it,
            # or whose extent is not recorded, counts as related.
            if "whole" in extents:
                links["dup"].append((other, "duplicate", evidence))
            partial = extents - {"whole"}
            if "same-cause" in kinds or partial or (not kinds and evidence != "no"):
                order = ("contradicted", "part", "in-part", "side", "unknown")
                label = "same-cause" if "same-cause" in kinds else next((x for x in order if x in partial), None)
                links["rel"].append((other, label, evidence))
        out = {}
        for key, found in links.items():
            found.sort(key=lambda x: ({"yes": 0, "part": 1, "no": 2}[x[2]], x[1] is None, x[0]))
            out[key] = None if not found else "confirmed" if found[0][2] == "yes" else "judged"
            out[key + "_tip"] = self.link_tip(issue, key, found)
        return out

    def named_item(self, a, kind, p):
        """One part of a link to a row, for the pane of a row not analysed (built in app.js)."""
        own = p["own_part"]
        return [self.prose(p["part"]), p["quote"], p["url"],
                incoming_extent(p["part"]) if kind == "duplicate" else None,
                self.prose(own) if own and own_extent(own) != "whole" else None,
                self.incoming_sentence(a, p) if kind == "duplicate" else None]

    def ref(self, issue, text=None, closed=True):
        """Another issue: a link to the SymPy issue, "(closed)" when it is, then a link to its analysis here."""
        return (f'<a href="{e(issue_url(issue))}">{e(text or f"issue {issue}")}</a>'
                + (" (closed)" if closed and self.states.get(issue) == "closed" else "")
                + (analysis_link(issue) if issue in self.entries else ""))

    def source_part(self, other, own):
        """The part of issue `other` that its analysis says matches: None for the whole issue or when not said."""
        if own is None or own_extent(own) == "whole":
            return None
        if own_extent(own) == "side":
            return f"a failure that issue {other} does not report ({self.prose(own[len(NOT_REPORTED):].strip())})"
        return self.prose(own)

    def whole_link_html(self, other, direction, p):
        """A link that covers the whole of this issue, as the row's second line says it."""
        if direction == "out":
            return f"likely duplicate of {self.ref(other)}, {passages_html([p], False, self.prose)}"
        part = self.source_part(other, p["own_part"])
        return (f"the analysis of {self.ref(other)} lists this issue as a likely duplicate"
                + (f" of one part of it: {part}" if part else ""))

    def incoming_sentence(self, other, p):
        """A duplicate link written by issue `other`'s analysis about this issue, as a sentence (HTML), naming the
        tool that made that analysis."""
        ref, part, who = self.ref(other), self.source_part(other, p["own_part"]), e(self.tool(other))
        if incoming_extent(p["part"]) == "whole":
            return (f"The analysis of {ref} lists this issue as a likely duplicate"
                    + (f" of one part of it: {part}" if part else "") + f" ({who}'s judgement).")
        here = passages_html([p], prose=self.prose)
        if p["own_part"] and own_extent(p["own_part"]) == "side":
            return (f"While analysing {ref}, {who} found {part}; it matches part of this issue ({who}'s judgement): "
                    f"{here}")
        what = f"a part of issue {other} ({part})" if part else f"issue {other}"
        return f"The analysis of {ref} says that {what} matches part of this issue ({who}'s judgement): {here}"

    def duplicates(self, issue, other):
        """The duplicate links between the two issues as seen from this one: [(extent, direction, passage)], with
        direction "out" (this issue's analysis names the other) or "in", and extent as own_extent or
        incoming_extent give it."""
        out = [(own_extent(p["own_part"]), "out", p) for p in self.link_items(issue, other).get("duplicate", [])]
        out += [(incoming_extent(p["part"]), "in", p) for p in self.link_items(other, issue).get("duplicate", [])]
        if self.contradicted(issue, other):
            return [("contradicted", direction, p) for _, direction, p in out]
        return out

    def contradicted(self, a, b):
        """Whether a duplicate link between two analysed issues is contradicted by their tests: one has a test that
        fails on SymPy master now and every test of the other passes, so they are not the same bug as it stands.
        An issue without tests says nothing, and a closed issue whose tests still fail is no contradiction."""
        return {self.reproduces(a), self.reproduces(b)} == {"yes", "no-longer"}

    def contradiction(self, issue, other):
        """The clause that says why a duplicate link between the two issues does not hold, from this issue's side."""
        if self.reproduces(other) == "no-longer":
            return (f", but every test written for issue {other} passes on SymPy master, so the two are not the "
                    "same bug as it stands; they may share a cause.")
        return (f", but every test written for this issue passes on SymPy master while issue {other} still fails; "
                "they may share a cause.")

    def contradicted_pairs(self):
        """Every pair (a, b), a < b, linked as duplicates and contradicted by the tests."""
        return [p for p in self.claim_pairs("duplicate") if self.contradicted(*p)]

    def duplicate_rows(self, issue):
        """For a row: the extents of its duplicate links ("whole", "part", "unknown") for the duplicate: qualifier,
        the whole-issue links for the row's second line in the duplicates view ([n, direction, HTML]), and whether
        those links are all with reports that list many separate defects."""
        extents, whole, passages = set(), [], []
        for other in sorted(self.linked(issue)):
            for extent, direction, p in self.duplicates(issue, other):
                extents.add({"in-part": "part", "side": "part"}.get(extent, extent))
                if extent == "whole":
                    whole.append([other, direction, self.whole_link_html(other, direction, p)])
                    passages.append((other, direction, p))
        long = bool(whole) and all(self.long_report(w[0]) for w in whole)
        return {"dup_extents": sorted(extents), "dup_whole": whole, "dup_long": long,
                "dup_line": self.duplicate_line(passages)}

    def duplicate_line(self, passages):
        """The row's second line in the duplicates view: its whole-issue links, those of several analyses combined
        ("the analyses of issues A, B, C, D and 2 more list this issue as a likely duplicate"), each number a link
        to the SymPy issue (the pane has the links to the analyses)."""
        def number(n):
            return (f'<a href="{e(issue_url(n))}">{n}</a>' + (" (closed)" if self.states.get(n) == "closed" else ""))

        def numbers(ns):
            shown = [number(n) for n in ns[:4]]
            if len(ns) > 4:
                return ", ".join(shown) + f" and {len(ns) - 4} more"
            return shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + " and " + shown[-1]

        # Several parts of one issue count once; a part is named only when it is the only one (the pane has all).
        outs = sorted({n for n, d, _ in passages if d == "out"})
        ins = sorted({n for n, d, _ in passages if d == "in"})
        parts = []
        if len(outs) == 1:
            there = {passages_html([p], False, self.prose) for _, d, p in passages if d == "out"}
            parts.append(f"likely duplicate of issue {number(outs[0])}"
                         + (f", {there.pop()}" if len(there) == 1 else ""))
        elif outs:
            parts.append(f"likely duplicate of issues {numbers(outs)}")
        if len(ins) == 1:
            source = {self.source_part(ins[0], p["own_part"]) for _, d, p in passages if d == "in"}
            part = source.pop() if len(source) == 1 else None
            parts.append(f"the analysis of issue {number(ins[0])} lists this issue as a likely duplicate"
                         + (f" of one part of it: {part}" if part else ""))
        elif ins:
            parts.append(f"the analyses of issues {numbers(ins)} list this issue as a likely duplicate")
        return "; ".join(parts)

    def long_report(self, issue):
        """A report that lists many separate defects (long_reports.txt)."""
        return issue in self.long_reports

    def link_tip(self, issue, key, found):
        """The tooltip of a link mark: the strongest link first, and how many there are."""
        if not found:
            return ""
        phrases = []
        for other, kind, evidence in found:
            example = ""
            if evidence == "yes":
                # Whose tests: a fix of the other issue covers this issue's tests, or the other way round.
                details = [(d, owner) for d, owner in ((self.cover_detail(other, issue), "this issue"),
                                                       (self.cover_detail(issue, other), f"issue {other}")) if d]
                if not any(d["full"] for d, _ in details):
                    example = next((f", {d['examples'][0][0]} of {owner}" for d, owner in details
                                    if d["examples"]), "")
            unlinked = self.not_linked(issue, other)
            if kind is None and len(found) == 1:
                return (f"One fix covers this and issue {other}{example}" if evidence == "yes" else
                        f"A fix covers part of this and issue {other}") + f" (measured; {unlinked})"
            how = (f"one fix covers both; measured, {unlinked}" if kind is None and evidence == "yes"
                   else f"a fix covers both in part; measured, {unlinked}" if kind is None
                   else self.contradicted_tip(issue, other) if kind == "contradicted"
                   else PARTIAL_TIP.get(kind, "") + self.judgement(self.claimants(issue, other))
                   + {"yes": "; a fix confirms it", "part": "; a fix confirms it in part", "no": ""}[evidence])
            phrases.append(f"issue {other}{example} ({how})")
        head = "Likely duplicate of" if key == "dup" else "Same or related root cause as"
        if len(found) == 1:
            return f"{head} {phrases[0]}"
        more = f"; and {len(found) - 3} more" if len(found) > 3 else ""
        return f"{head} {len(found)} issues: " + "; ".join(phrases[:3]) + more

    def not_linked(self, a, b):
        """That neither analysis of the two issues linked them: "Codex did not link them", naming the tool, or
        "neither analysis linked them" when two tools made them."""
        tools = self.tools((a, b))
        return f"{tools[0]} did not link them" if len(tools) == 1 else "neither analysis linked them"

    def contradicted_tip(self, issue, other):
        """A duplicate link that the tests contradict, for a mark's tooltip: what the tests say, then, as a separate
        matter, a fix measured to work across the two (which does not confirm the judgement)."""
        if self.reproduces(issue) == "no-longer":
            sides = f"every test of this issue passes on SymPy master while at least one test of issue {other} fails"
        else:
            sides = f"at least one test of this issue fails on SymPy master while every test of issue {other} passes"
        fixes = []
        for fixer, target, subject, whose in ((issue, other, "this issue's fix", f"issue {other}"),
                                              (other, issue, f"the fix for issue {other}", "this issue")):
            d = self.cover_detail(fixer, target)
            if d:
                which = ("all failing tests of" if d["full"] else "all failing tests of an example of"
                         if d["examples"] else "some failing tests of")
                fixes.append((not d["full"], not d["examples"], f"{subject} makes {which} {whose} pass"))
        tip = f"{' and '.join(self.tools(self.claimants(issue, other, 'duplicate')))} judged a duplicate, but {sides}"
        return tip + (f"; separately, measured: {min(fixes)[2]}" if fixes else "")

    def linked(self, issue):
        """The issues linked with this one: named by it, naming it, or measured either way."""
        out = {b for b, _ in self.claims.get(issue, [])} | {a for a, _ in self.named_by.get(issue, [])}
        out |= {int(m["check"].split("/")[0]) for m in self.shared_effects(fix_issue=issue)}
        out |= {int(m["with_fix"].split("/")[0]) for m in self.shared_effects(check_issue=issue)}
        return out

    def statuses(self, a, b):
        """The status of entry a's claim that issue b shares its cause."""
        out = [CLAIM_CHIPS[kind] for kind in self.link_kinds(a, b)]
        if self.evidence(a, b) != "no":
            out.append(FIX_CHIPS[self.evidence(a, b)])
        if self.names(b, a):
            out.append("linked back")
        elif b in self.entries:
            out.append("analysed, not linked back")
        else:
            out.append("not analysed yet")
        return out

    def mutual(self):
        """Pairs (a, b), a < b, of entries that name each other."""
        return sorted({(min(a, b), max(a, b)) for a, named in self.claims.items() for b, _ in named
                       if self.names(b, a)})

    def named_by_several(self):
        """Issues named by more than one entry, most named first, with the entries and their parts."""
        several = {b: by for b, by in self.named_by.items() if len({a for a, _ in by}) > 1}
        return sorted(several.items(), key=lambda item: (-len(item[1]), item[0]))

    def summary(self):
        links = [(a, b) for a, named in self.claims.items() for b, _ in named]
        return {
            "confirmed": sum(self.verdict(i) == "confirmed" for i in self.entries),
            "naming": sum(self.verdict(a) == "confirmed" for a in self.claims),
            "links": len(links),
            "issues": len(self.named_by),
            "untriaged": sum(b not in self.entries for b in self.named_by),
            "measured": sum(self.supported(a, b) for a, b in links),
            "duplicate": len(self.claim_pairs("duplicate")),
            "closable": len(self.closable()),
            "same-cause": len(self.claim_pairs("same-cause")),
            "samefix": sum(self.evidence(*pair) == "yes" for pair in self.measured_pairs()),
            "part": sum(self.evidence(*pair) == "part" for pair in self.measured_pairs()),
            "mutual": len(self.mutual()),
            "several": len(self.named_by_several()),
        }

    def closable(self):
        """The issues with the duplicate mark: a duplicate link covers the whole issue."""
        return [i for i in sorted(set(self.entries) | set(self.named_by), reverse=True) if self.link_marks(i)["dup"]]

    def measured_pairs(self):
        """Every pair (a, b), a < b, where a fix of one makes a currently failing test of the other pass."""
        return sorted({tuple(sorted((int(m["with_fix"].split("/")[0]), int(m["check"].split("/")[0]))))
                       for m in self.shared_effects()})

    def claim_pairs(self, kind):
        """Every pair (a, b), a < b, where an entry links the other with this kind (a pair can have both)."""
        pairs = {tuple(sorted((a, b))) for a, named in self.claims.items() for b, _ in named}
        return sorted(p for p in pairs if kind in self.kinds_between(*p))

    def waiting(self):
        """(runs not cross-checked yet, current runs)."""
        current = set(self.current.values())
        return len(current - set(self.state["cross_checked_runs"])), len(current)

    def closed(self, issue):
        """Whether the tracker data says the issue is closed (an issue it lacks counts as open)."""
        return self.states.get(issue) == "closed"

    def suggested(self, r):
        """What the first model suggested: (the issues to close, the issue to keep or None)."""
        first = r["found"]["suggested"]
        return first["close"], first.get("keep", r.get("keep"))

    def front(self):
        """What the front page shows, from the suggestion records and the issues' states now:

        - "agreed": {action: [(record, issues still open in its close list, those closed)]};
        - "another_look": [(record, issues still open in its close list)]: a group whose issue to keep was closed;
        - "unchecked": [(record, open, closed)], as "agreed" but not checked by a second model yet;
        - "not_agreed": [(record, None, open issues)] for a disputed record, and [(record, keep_open item, None)]
          for each issue the second model kept open in an agreed record, while that issue is open, unless it is
          the record's issue to keep (the second model chose it as the issue to keep instead);
        - "closed": {issue: [record, ...]}: each issue suggested for closing in any record that is closed now,
          with every record that suggests it;
        - "unknown": the issues the records name that the tracker data has no state for (all of them when there
          is no tracker data).
        """
        out = {"agreed": {a: [] for a in ("duplicate", "fixed", "not-a-bug")}, "another_look": [], "unchecked": [],
               "not_agreed": [], "closed": {},
               "unknown": sorted({n for r in self.suggestions for n in named_issues(r)} - set(self.states))}
        for r in self.suggestions:
            for issue in dict.fromkeys([*r["close"], *self.suggested(r)[0]]):
                if self.closed(issue):
                    out["closed"].setdefault(issue, []).append(r)
            still = [i for i in r["close"] if not self.closed(i)]
            done = [i for i in r["close"] if self.closed(i)]
            if r["status"] == "disputed":
                if still:
                    out["not_agreed"].append((r, None, still))
                continue
            if r["status"] == "agreed":
                for item in r["checked"]["keep_open"]:
                    if not self.closed(item["issue"]) and item["issue"] != r.get("keep"):
                        out["not_agreed"].append((r, item, None))
            if not still:
                continue
            if r["action"] == "duplicate" and self.closed(r["keep"]):
                out["another_look"].append((r, still))
            elif r["status"] == "agreed":
                out["agreed"][r["action"]].append((r, still, done))
            else:
                out["unchecked"].append((r, still, done))
        return out


class Site:
    def __init__(self, catalogue, out):
        self.c, self.out = catalogue, Path(out)
        self.fixes = catalogue.fix_records()

    def title(self, issue):
        return self.c.titles.get(issue)

    def label(self, issue):
        return f"Issue {issue}" + (f": {self.title(issue)}" if self.title(issue) else "")

    def link(self, issue, text=None, closed=False):
        """Another issue: a link to the SymPy issue, "(closed)" when asked and it is, then a small link to its
        analysis here when there is one."""
        return self.c.ref(issue, text, closed)

    def named_issue(self, issue):
        """A named issue: link, title when known, and open or closed when known."""
        state = self.c.states.get(issue)
        return self.link(issue, self.label(issue)) + (f' <span class="muted">({e(state)})</span>' if state else "")

    def summary_table(self):
        n = self.c.summary()
        rows = [
            ['<a href="#closable">Issues that could be closed as duplicates</a> (the analyses\' judgement)',
             n["closable"]],
            ['<a href="#duplicates">Matches between parts of two issues</a> (the analyses\' judgement), pairs of '
             'issues', n["duplicate"]],
            ['<a href="#same-cause">Same or related root cause</a> (the analyses\' judgement), pairs of issues',
             n["same-cause"]],
            ['<a href="#same-fix">Same fix</a> (measured), pairs of issues', n["samefix"]],
            ['<a href="#same-fix">Same fix, in part</a> (measured), pairs of issues', n["part"]],
            ['<a href="#several">Issues listed in more than one report</a>', n["several"]],
            ["Confirmed bugs whose report lists other issues",
             f'<a href="issues.html?q=shares:names">{n["naming"]}</a> of {n["confirmed"]}'],
            ["Issues those reports list",
             f'<a href="issues.html?q=shares:named-by">{n["issues"]}</a>, of which {n["untriaged"]} not analysed yet'],
        ]
        return table(None, rows, num=(1,))

    def measured_rows(self, lines):
        """One row per fix and other issue: which of the other issue's failing checks the fix makes pass, the
        fixes that make all of them pass first."""
        groups = {}
        for line in lines:
            groups.setdefault((line["with_fix"], int(line["check"].split("/")[0])), []).append(line)
        rows = []
        for (fix, other), found in groups.items():
            fix_issue, fix_name = fix.split("/", 1)
            checks = sorted({m["check"] for m in found})
            target = self.c.target_checks(other)
            k, m = len(target & set(checks)), len(target)
            rows.append(((k != m or not m), fix, other, [
                f'<a href="{e(fix_page_name(int(fix_issue), fix_name))}"><code>{e(fix)}</code></a>',
                self.link(other, f"issue {other}"),
                f'<span class="nowrap">{"all " if k == m and m else ""}{k} of {m}</span>',
                e(", ".join(c.split("/", 1)[1] for c in checks)),
                commit_link(max(found, key=lambda line: line["date"])["commit"]),
                e(self.c.claimed_by_model(int(fix_issue), other))]))
        return table(["Fix", "Other issue", "Its failing tests this fix makes pass", "Tests", "SymPy commit",
                      "Did the analyses also link them?"], [row for *_, row in sorted(rows)])

    def measured_on(self):
        fetched = (f" Issue states, titles and labels as of {self.c.fetched[:10]} {self.c.fetched[11:16]} UTC."
                   if self.c.fetched else " The issues' states, titles and labels could not be fetched for this build.")
        if not self.c.log:
            return "No measurements yet." + fetched
        last = self.c.log[-1]
        return (f"The catalogue's latest measurement: SymPy master {commit_link(last['commit'])}, "
                f"{e(last['date'])}.{fetched}")

    def page(self, name, title, header, body, head="", who="Written by an AI model and checked by scripts"):
        html = (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{e(title)}</title>\n{FAVICON}\n<link rel="stylesheet" href="style.css">\n'
                + ('<script src="app.js"></script>\n' if name in LISTS else "") + (f"{head}\n" if head else "")
                + f'</head>\n<body>\n{header}{body}'
                f'<footer class="wrap">{self.measured_on()} Unofficial. {who}; not reviewed by a person. Not part '
                f'of the SymPy project. <a href="{REPO_URL}">Repository</a>.</footer>\n</body>\n</html>\n')
        (self.out / name).write_text(html, encoding="utf-8")

    def nav(self):
        return ('<div class="links"><a href="index.html">Suggestions</a><a href="issues.html">All analysed issues</a>'
                '<a href="fixes.html">Fixes</a><a href="about.html">About</a>'
                f'<a href="{REPO_URL}">Repository</a></div>')

    def list_header(self, what, placeholder, help_rows, legend, more=""):
        """The header of a searchable list: title, note, search box and the syntax help behind "?"."""
        return (
            f'<header class="top wrap">\n<div class="title-row"><h1>{e(what)}</h1>'
            '<span class="note">Unofficial. Written by an AI model and checked by scripts, not reviewed by a '
            f'person.{more}</span>{self.nav()}</div>\n'
            '<div class="qrow jsonly"><input id="q" type="search" autocomplete="off" spellcheck="false" '
            f'placeholder="{e(placeholder)}" aria-label="Search"><button type="button" class="btn" id="helpbtn" '
            'aria-expanded="false" aria-controls="help" title="Search syntax">?</button></div>\n'
            '<div id="help" class="jsonly" hidden><dl>'
            + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in help_rows)
            + (f"</dl><p class=muted>{legend}</p><p class=muted>{e(NO_LONGER_HELP)}</p>" if legend else "</dl>")
            + f"<p class=muted>{e(SOURCE)}</p><p class=muted>Keys: <span class=kbd>/</span> search, "
            "<span class=kbd>j</span> <span class=kbd>k</span> next and previous, <span class=kbd>Esc</span> "
            "close.</p></div>\n</header>\n")

    @staticmethod
    def list_app(label, legend, data_id, data):
        """The list's frame, filled in by app.js, and its rows as JSON."""
        return ('<main class="app wrap no-detail jsonly">\n'
                f'<section class="box" aria-label="{e(label)}"><div class="lhead"><div class="tabs" id="tabs"></div>'
                '<div class="fbtns" id="fbtns"></div></div>\n'
                + (f'<details class="legend" id="legend" open><summary>Legend</summary>{legend}</details>\n'
                   if legend else "")
                + '<div class="resbar"><span id="count"></span><span id="hiddenwrap"></span>'
                '<span id="warn" role="status"></span>'
                '<button type="button" class="linkbtn" id="reset" data-reset="1" hidden>Clear the search</button>'
                '</div>\n<ul id="list"></ul></section>\n'
                '<aside class="box" id="detail" aria-label="Details" hidden></aside>\n</main>\n'), \
            f'<script id="{data_id}" type="application/json">{json_for_html(data)}</script>\n'

    def tool(self, issue):
        """The name of the tool that made the issue's default analysis: Codex or Claude Code."""
        return self.c.tool(issue)

    def fix_page(self, r):
        c = self.c
        description, diff = split_fix(dict(c.entries[r["n"]]["fixes"])[r["name"]])
        files = parse_diff(diff)
        title = self.title(r["n"])
        body = (f'<h1>Fix for issue {r["n"]}{": " + title_html(title) if title else ""}</h1>\n'
                f'<p><code>{e(r["name"])}</code> · written by {e(self.tool(r["n"]))}, not reviewed by a person · '
                f'<a href="{r["n"]}.html">the issue\'s page</a> · <a href="{e(issue_url(r["n"]))}">SymPy issue '
                f'{r["n"]}</a> on GitHub</p>\n')
        paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", description) if p.strip()]
        if paragraphs:
            body += ('<div class="fixdesc">' + "".join(f"<p>{c.prose(p, r['n'])}</p>\n" for p in paragraphs)
                     + "</div>\n")
        facts = []
        if r["commit"]:
            facts.append(f"Written for SymPy commit {commit_link(r['commit'])}.")
        if r["tests"]:
            n, m = r["tests"]
            fact = (f"Makes {'the failing test' if m == 1 else f'all {m} failing tests'} of issue {r['n']} pass"
                    if n == m else f"Makes {n} of the {m} failing tests of issue {r['n']} pass" if n else
                    f"Makes none of the {m} failing tests of issue {r['n']} pass")
            if r["measured"]:
                fact += f" (measured on SymPy {commit_link(r['measured'][0])}, {e(r['measured'][1])})"
            fact += "."
            if r["passing"]:
                fact += f" Tests it makes pass: {self.test_names(r['passing'])}."
            if r["still"] and n:
                fact += f" Still failing with it: {self.test_names(r['still'])}."
            facts.append(fact)
        elif r["passes"] == "pending":
            facts.append(f"Test results for issue {r['n']}: pending.")
        for other, _, _, _ in r["others"]:
            detail = c.cover_detail(r["n"], other, r["id"])
            facts.append(f"Also {self.cover_words(detail, 'of ' + self.link(other, f'issue {other}'))} "
                         f"(measured on SymPy {commit_link(detail['measured'][0])}, {e(detail['measured'][1])}). "
                         f"Those tests: {self.test_names(detail['passing'])}.")
        for effect, verb in (("fail", "Makes these tests fail (they pass without it)"),
                             ("changed", "These tests fail differently with this fix")):
            lines = [m for m in c.fix_effects if m["with_fix"] == r["id"] and c.effect(m) == effect]
            if lines:
                facts.append(f"{verb}: " + ", ".join(
                    e(m["check"].split("/", 1)[1]) if m["check"].startswith(f"{r['n']}/") else
                    self.link(int(m["check"].split("/")[0]), f'issue {m["check"].split("/")[0]}: '
                              f'{m["check"].split("/", 1)[1]}') for m in lines) + ".")
        if r["several"] > 1:
            combined = next((x for x in self.fixes if x["n"] == r["n"] and x["combined"]), None)
            if r["combined"]:
                facts.append(f"One of {r['several']} fixes for issue {r['n']}: this one is all of them together.")
            elif combined:
                facts.append(f"One of {r['several']} fixes for issue {r['n']}; "
                             f'<a href="{e(combined["page"])}">combined.diff</a> is all of them together.')
            else:
                facts.append(f"One of {r['several']} fixes for issue {r['n']}.")
        if r["overlap"]:
            facts.append("Shares files with fixes for issue" + ("s " if len(r["overlap"]) > 1 else " ") + ", ".join(
                self.link(o, str(o)) for o in r["overlap"]) + ".")
        body += '<h2 id="facts">What it does</h2>\n<ul>\n' + "".join(f"<li>{f}</li>\n" for f in facts) + "</ul>\n"
        raw = RAW_URL.format(r["n"], r["name"])
        # One command: the patch is applied only if the checkout worked.
        command = (f"git checkout {r['commit']} && " if r["commit"] else "") + f"curl -L {raw} | git apply"
        body += ('<h2 id="use">How to use it</h2>\n'
                 f'<p>The patch as a file: <a href="{e(raw)}">{e(r["name"])}</a>. To apply it to a SymPy checkout'
                 + (f" at commit {commit_link(r['commit'])}" if r["commit"] else "") + ":</p>\n"
                 + '<pre class="cmd"><code>' + e(command) + "</code></pre>\n")
        body += (f'<h2 id="files">Files changed</h2>\n<p>{len(files)} file{"s" if len(files) != 1 else ""}, '
                 f'<span class="dadd">+{r["added"]}</span> <span class="ddel">−{r["removed"]}</span></p>\n'
                 + render_files(files))
        self.page(r["page"], f"Fix for issue {r['n']}: {r['name']} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap fixpage">\n{body}</main>\n')

    def fixes_list(self):
        help_rows = [
            ("words", "the description, file paths, the patch's added and removed lines, issue number and title"),
            ("-word", "leave out fixes that contain the word"),
            ("file:sympy/core/mul.py", "a file the fix changes (the start of its path)"),
            ("module:core", "the SymPy module the fix changes"),
            ("issue:31794", "the fixes for one issue"),
            ("passes:all|some|none|pending", "how many of its own issue's failing tests it makes pass; pending: "
             "no test results yet, or no failing test to measure it on"),
            ("also:yes|no", "it makes some failing tests of another issue pass, or none"),
            ("touches:tests|source-only", "it changes test files, or only source files"),
            ("combined:yes|no", "the fix that is all of an issue's fixes together, or not"),
            ("overlap:yes|no", "it shares files with a fix for another issue, or not"),
            ("sort:newest|smallest|largest|tests|others", "the order of the list (newest issue first)"),
        ]
        records = self.fixes
        header = self.list_header("SymPy issue catalogue: fixes", "Search fixes, for example mul.py, subs or also:yes",
                                  help_rows, "")
        # The rows without the long texts: those are fetched for searching (fixes-diffs.json).
        light = [{k: v for k, v in r.items() if k not in ("description", "search")} for r in records]
        app, script = self.list_app("Fixes", "", "fixdata", light)

        def tests(r):
            if r["tests"]:
                return f'{r["tests"][0]} of {r["tests"][1]}'
            return "pending" if r["passes"] == "pending" else ""

        rows = [[num_html(r["n"]),
                 f'<a href="{e(r["page"])}"><code>{e(r["name"])}</code></a>', e(r["line"]),
                 e(", ".join(r["modules"])),
                 f'<span class="dadd">+{r["added"]}</span> <span class="ddel">−{r["removed"]}</span>', e(tests(r)),
                 ", ".join(self.link(o, str(o)) for o, *_ in r["others"])]
                for r in sorted(records, key=lambda r: (-r["n"], r["name"]))]
        static = ('<main class="page wrap nojs">\n<p>Every fix, newest issue first. Searching and filtering need '
                  "JavaScript.</p>\n"
                  + table(["Issue", "Fix", "What it does", "Modules", "Size", "Own failing tests that pass",
                           "Also fixes tests of"], rows) + "</main>\n")
        self.page("fixes.html", "Fixes - SymPy issue catalogue", header, app + static + script)
        diffs = {r["id"]: r["search"] for r in records}
        (self.out / "fixes-diffs.json").write_text(json.dumps(diffs, ensure_ascii=False), encoding="utf-8")

    def small_header(self):
        return (f'<header class="top wrap"><div class="title-row"><a class="home" href="index.html">SymPy issue '
                f'catalogue</a>{self.nav()}</div></header>\n')

    def static_page(self, name, title, body):
        self.page(name, f"{title} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap">\n<h1>{e(title)}</h1>\n{body}</main>\n')

    def build(self):
        self.out.mkdir(parents=True, exist_ok=True)
        for asset in ("style.css", "app.js"):
            shutil.copy(ASSETS / asset, self.out / asset)
        self.front_page()
        self.issues_list()
        self.fixes_list()
        for r in self.fixes:
            self.fix_page(r)
        self.shared_causes()
        self.about()
        for issue in self.c.entries:
            self.entry(issue)
        for name, (title, query) in OLD_PAGES.items():
            target = "shared-causes.html" if query is None else f"issues.html?q={query.replace(' ', '+')}"
            label = "Duplicates and related issues" if query is None else f"the list, searching {query}"
            self.static_page(name, title, f'<p>This page is now part of <a href="{e(target)}">{e(label)}</a>.</p>\n')

    def issues_list(self):
        rows = self.c.records()
        help_rows = [
            ("words", "issue number, title, the reasoning and root cause given by the analysis, test names, "
             "numbers of linked issues"),
            ("-word", "leave out issues that contain the word"),
            ("type:confirmed-bug,needs-decision", "a comma means or; different qualifiers combine with and"),
            ("-type:usage-error", "a leading - excludes"),
            ("type:confirmed-bug|already-fixed|could-not-reproduce|usage-error|works-as-intended|needs-decision|"
             "feature-request|question", "the assessment of the report by its analysis (question: not a bug report)"),
            ("duplicate:yes|confirmed|no", "the duplicate mark: shown (yes), filled (confirmed), or absent (no); "
             "the mark means the issue could be closed as a duplicate: a duplicate link covers the whole issue"),
            ("duplicate:whole|part|unknown|contradicted", "the issue has a duplicate link that covers all of it "
             "(whole), a part of it (part), or does not say how much (unknown); or one that the tests contradict "
             "(every test of one issue passes on SymPy master, a test of the other fails); all but whole count for "
             "the related mark"),
            ("longreport:yes|no", "the issue's whole-issue duplicate links are all matches against reports that "
             "list many separate defects (listed in long_reports.txt); the default view leaves those out"),
            ("related:yes|confirmed|no", "the related mark: shown (yes), filled (confirmed), or absent (no)"),
            ("marks", LINK_STATES),
            ("claim:duplicate|same-cause|none", "the analyses' judgement, the stronger kind of link: a likely "
             "duplicate of "
             "another issue; the same or related root cause as another issue; neither"),
            ("samefix:yes|part|no", "measured: a fix for one issue makes all of another issue's "
             "failing tests pass, or all failing tests of one of its examples (yes); some of them (part); or none "
             "was found after comparing (no)"),
            ("shares:measured|both|names|named-by|named|none", "how the issue is linked: a fix of it or of another "
             "issue makes a failing test of the other pass (measured); its analysis lists an issue whose analysis "
             "lists it back (both); its analysis lists other issues (names); another analysis lists it (named-by); "
             "either of the two (named); no link (none)"),
            ("links:31287", "issues linked with issue 31287, by an analysis or by a fix"),
            ("cites:21634", "issues whose assessment cites issue or pull request 21634"),
            ("quoted part", "a linked issue's part may end with the first words of that passage in quotation marks; "
             "the link opens the issue at that passage where the browser and GitHub allow it; otherwise search "
             "the page for the quoted words"),
            ("columns", "on the right of each row: linked issues; tests fixed (4/4: the issue's fix makes 4 of the "
             "issue's 4 failing tests pass); linked pull requests; comments"),
            ("fix:passes|partial|nothing|none", "the issue's own fix makes every failing test pass, some, none of "
             "them; or there is no fix"),
            ("tests:failing|passing", "the issue's tests on SymPy master now"),
            ("fails:wrong|exception|hang", "how the failing tests fail: a wrong result, an exception, a hang"),
            ('label:"Wrong Result"', "a label on the SymPy issue (quotes for spaces)"),
            ("has:pr, no:pr", "a pull request is linked to the issue, or none"),
            ("state:open|closed", "the issue's state on GitHub"),
            ("module:integrals", "the SymPy module the fix changes"),
            ("show:issues", "all issues (without feature requests and questions); with no query the list opens on "
             "the likely duplicates"),
            ("show:all", "also show feature requests and questions"),
            ("sort:opened|comments|analysed|links|failing|confirmed", "the order of the list (opened: newest first; "
             "confirmed: duplicates confirmed by a fix first)"),
        ]
        header = self.list_header("All analysed issues",
                                  'Search issues, for example 31287, integrate or label:"Wrong Result"', help_rows,
                                  LEGEND, ' Summary: <a href="shared-causes.html">duplicates and related issues</a>.')
        app, script = self.list_app("Issues", LEGEND, "data", rows)
        default = [r for r in rows if r["verdict"] not in HIDDEN]
        # The page opens on the likely duplicates (without matches against reports that list many separate
        # defects), confirmed first.
        marked = sorted((r for r in default if r["dup"]), key=lambda r: (r["dup"] != "confirmed", -r["n"]))
        dups = [r for r in marked if not r["dup_long"]]
        static = '<main class="page wrap nojs">\n<p>Searching and filtering need JavaScript.</p>\n'
        if marked:
            static += ("<h2>Likely duplicates</h2>\n<p>Issues that could be closed as a duplicate: a duplicate link "
                       "covers the whole issue. Confirmed by a fix first, then newest.</p>\n"
                       + (self.static_table(dups, links=True) if dups else ""))
            left = [r for r in marked if r["dup_long"]]
            if left:
                static += (f"<p>Left out: {len(left)} {LONG_TEXT} ("
                           + ", ".join(self.link(r["n"], f'issue {r["n"]}') for r in left) + ").</p>\n")
        else:
            static += f"<p>{e(NO_DUPLICATES)}</p>\n"
        static += ("<h2>All issues</h2>\n<p>Newest first, without feature requests and questions "
                   f"({len(rows) - len(default)} more).</p>\n" + self.static_table(default) + "</main>\n")
        self.page("issues.html", "All analysed issues - SymPy issue catalogue", header, app + static + script)

    def static_table(self, rows, links=False):
        """The list as a table; with `links`, a column saying each row's whole-issue duplicate links, as the row's
        second line in the duplicates view says them."""
        out = []
        for r in rows:
            title = (f'<a href="{r["n"]}.html">{e(r["title"] or "analysis")}</a>' if r["entry"]
                     else f'<span class="muted">{e(r["title"])} (not analysed yet)</span>')
            out.append([num_html(r["n"]), title,
                        {"yes": "yes", "no-longer": "no longer"}.get(r["repro"], ""),
                        day(r["created"][:10]) if r["created"] else "", e(", ".join(name for name, _ in r["labels"])),
                        e(r["state"] or ""), e(VERDICT_TEXT.get(r["verdict"], "")),
                        MARK_TEXT[r["dup"]], MARK_TEXT[r["rel"]],
                        f"{s[0]} of {s[1]}" if (s := r["fix_score"]) else e(r["fix_text"].removeprefix("fix: ")),
                        r["prs"] or "", e(r["cause"])])
            if links:
                out[-1].insert(2, r["dup_line"])
        return table(["Issue", "Title", *(["Duplicate link"] if links else []), "Reproduces", "Opened", "Labels",
                      "State", "Assessment", "Duplicate", "Related", "Tests fixed", "PRs",
                      "Root cause"], out, num=(11 if links else 10,))

    def closable_rows(self):
        c, rows = self.c, []
        for issue in c.closable():
            links = "; ".join(html for _, _, html in c.duplicate_rows(issue)["dup_whole"])
            rows.append([self.named_issue(issue), links])
        return (table(["Issue", "Its duplicate links"], rows) if rows else
                "<p>None: no duplicate link covers a whole issue yet.</p>\n")

    def contradicted_rows(self):
        c, rows = self.c, []
        for a, b in c.contradicted_pairs():
            passing, failing = (a, b) if c.reproduces(a) == "no-longer" else (b, a)
            for x, y in ((a, b), (b, a)):
                for p in c.link_items(x, y).get("duplicate", []):
                    # The claim as written: the whole of issue y is a duplicate, or a part of it matches.
                    claim = "a likely duplicate" if incoming_extent(p["part"]) == "whole" else "matching part"
                    rows.append([self.link(x, self.label(x)), self.named_issue(y), claim,
                                 passages_html([p], False, c.prose), f"issue {passing}", f"issue {failing}"])
        return (table(["The analysis of", "lists", "as", "which part", "every test passes on SymPy master",
                       "a test still fails"], rows) if rows else "<p>None.</p>\n")

    def match_rows(self):
        """Every duplicate-kind link, one row per part, with how much of each issue it covers, and which issue (if
        any) that makes a likely duplicate."""
        c, rows = self.c, []
        for a, b in c.claim_pairs("duplicate"):
            for x, y in ((a, b), (b, a)):
                for p in c.link_items(x, y).get("duplicate", []):
                    own = own_extent(p["own_part"])
                    mine = ("the whole issue" if own == "whole" else "not recorded" if own == "unknown"
                            else c.source_part(x, p["own_part"]))
                    theirs = ("the whole issue" if incoming_extent(p["part"]) == "whole"
                              else passages_html([p], False, c.prose))
                    closable = [n for n, whole in ((x, own == "whole"), (y, incoming_extent(p["part"]) == "whole"))
                                if whole and not c.contradicted(x, y)]
                    rows.append([self.link(x, self.label(x)), mine, self.named_issue(y), theirs,
                                 ", ".join(f"issue {n}" for n in closable) or
                                 ("neither (contradicted by the tests)" if c.contradicted(x, y) else "neither"),
                                 e(FIX_CHIPS.get(c.evidence(a, b), ""))])
        return table(["The analysis of", "its part", "lists as matching", "that issue's part",
                      "Could be closed as a duplicate", "Same fix (measured)"], rows) if rows else "<p>None.</p>\n"

    def claim_rows(self, kind):
        """The pairs linked with this kind: one row per direction an analysis linked so, with the parts of that kind."""
        c, rows = self.c, []
        for a, b in c.claim_pairs(kind):
            for x, y in ((a, b), (b, a)):
                if kind in c.link_kinds(x, y):
                    rows.append([self.link(x, self.label(x)), e(CLAIM_CHIPS[kind]),
                                 self.named_issue(y), passages_html(c.link_items(x, y)[kind], False, c.prose),
                                 e(FIX_CHIPS.get(c.evidence(a, b), ""))])
        return table(["The analysis of", "lists as", "issue", "Which part", "Same fix (measured)"],
                     rows) if rows else "<p>None.</p>\n"

    def shared_causes(self):
        c = self.c
        body = (f"<p>{SOURCE} On the list, outlined marks ({link_icon('dup', 'judged', '')} "
                f"likely duplicate, {link_icon('rel', 'judged', '')} same or related "
                f"root cause; {LINK_STATES}. Judgements are not chained "
                "into groups, since some issues report several unrelated bugs.</p>\n")
        body += '<h2 id="summary">Summary</h2>\n' + self.summary_table()
        body += ('<h2 id="closable">Issues that could be closed as duplicates</h2>\n<p>The analyses\' judgement, not '
                 "measured: a duplicate link covers the whole issue (these issues carry the duplicate mark on the "
                 "list).</p>\n" + self.closable_rows())
        body += ('<h2 id="duplicates">Matches between parts of two issues (the analyses\' judgement)</h2>\n'
                 "<p>The analyses' judgement, not measured: a part of one issue is the same bug as a part of the "
                 "other. Only a match that covers a whole issue makes that issue a likely duplicate.</p>\n"
                 + self.match_rows())
        body += ('<h2 id="contradicted">Duplicate claims contradicted by the tests</h2>\n<p>An analysis judged '
                 "the two issues duplicates, but every test written for one passes on SymPy master while a test "
                 "of the other still fails, so they are not the same bug as it stands; they may share a cause. "
                 "These links count as related, not as duplicates.</p>\n" + self.contradicted_rows())
        body += ('<h2 id="same-cause">Same or related root cause</h2>\n<p>The analyses\' judgement, not measured: '
                 "the same code, or closely related code, fails for the same or a related reason, in a different "
                 "report. A report often lists one example or item of a longer issue (shown under Which part).</p>\n"
                 + self.claim_rows("same-cause"))
        body += ('<h2 id="same-fix">Same fix</h2>\n<p>Measured: a fix written for one issue, applied to SymPy '
                 "master, makes the other issue's currently failing tests pass (all of them first, then some). The "
                 "counts show how many of the other issue's failing tests pass with this patch. The two issues may "
                 "still have different causes.</p>\n")
        if c.shared_effects():
            body += self.measured_rows(c.shared_effects())
        else:
            waiting, total = c.waiting()
            body += (f"<p>None found yet. For {waiting} of {total} issues, the fix has not yet been tried on "
                     "the other issues' tests.</p>\n")
        body += ('<h2 id="several">Issues listed in more than one report</h2>\n<p>The analyses\' judgement, not '
                 "measured: two or more reports list the same issue as a duplicate or as having the same or "
                 "related root cause, so those reports may share it too. An issue that reports several bugs may "
                 "be listed for different ones.</p>\n")
        several = c.named_by_several()
        for issue, by in several:
            where = "" if issue in c.entries else ", not analysed yet"
            body += f"<h3>{self.named_issue(issue)}{e(where)}</h3>\n<ul>\n" + "".join(
                f"<li>listed in the analysis of {self.link(a, self.label(a))}: "
                f"{passages_html([p for ps in c.link_items(a, issue).values() for p in ps], False, c.prose)}"
                "</li>\n"
                for a, _ in by) + "</ul>\n"
        body += "" if several else "<p>None.</p>\n"
        self.static_page("shared-causes.html", "Duplicates and related issues", body)

    def model_said(self, a, b):
        """What the analyses of issues a and b said about each other, for a measured link that neither
        made (a is the page's issue), naming the tool that made each."""
        def report(issue, anchor):  # the word "report" links to the passage of the report
            return f'<a href="{issue}.html#{e(anchor or "report")}">report</a>'

        link_b = self.link(b, f"issue {b}")
        tools = self.c.tools((a, b))
        if len(tools) == 1:
            head, its = f"{e(tools[0])} did not link the two", "its"
        else:
            head = (f"Neither {e(self.tool(a))}, analysing this issue, nor {e(self.tool(b))}, analysing issue {b}, "
                    "linked the two")
            its = "this issue's"
        own, anchor = self.c.model_view(a, b)
        if own == "ruled-out":
            return f"{head}: {its} {report(a, anchor)} discusses {link_b} and rules it out."
        if own == "mentions":
            return (f"{head}: {its} {report(a, anchor)} mentions {link_b} but does not "
                    "list it as sharing a cause.")
        other, anchor = self.c.model_view(b, a) if b in self.c.entries else ("silent", None)
        if other == "ruled-out":
            return (f"{head}: this issue's report does not mention {link_b}, and the "
                    f"{report(b, anchor)} on it discusses this issue and rules it out.")
        if other == "mentions":
            return (f"{head}: this issue's report does not mention {link_b}, and the "
                    f"{report(b, anchor)} on it mentions this issue but does not list it as sharing a cause.")
        return f"{head}: {its} report does not mention {link_b}."

    def measured_sentence(self, issue, fix_issue, check_issue):
        detail = self.c.cover_detail(fix_issue, check_issue)
        if detail is None:
            return ""
        whose = f"of {self.link(check_issue, f'issue {check_issue}')}" if fix_issue == issue else "of this issue"
        subject = ("this issue's fix" if fix_issue == issue else
                   f"the fix for {self.link(fix_issue, f'issue {fix_issue}')}")
        head = "Same fix (measured)" if detail["full"] or detail["examples"] else "Same fix, in part (measured)"
        return f"{head}: {subject} {self.cover_words(detail, whose)}."

    @staticmethod
    def test_names(names):
        """Test names, escaped, grouped by example where they have one: "example 1: a, b; example 2: c"."""
        groups = {}
        for name in names:
            example = example_of(name)
            groups.setdefault(example, []).append(name.split(":", 1)[1].strip() if example else name)
        return "; ".join((f"{e(ex)}: " if ex else "") + ", ".join(e(n) for n in items)
                         for ex, items in sorted(groups.items(), key=lambda kv: natural(kv[0] or "")))

    @staticmethod
    def cover_words(d, whose):
        """"makes all 8 failing tests of issue N pass", per example when that is clearer."""
        k, m, examples, partial = d["k"], d["m"], d["examples"], d.get("partial", [])
        if d["full"]:
            return f"makes {'the failing test' if m == 1 else f'all {m} failing tests'} {whose} pass"
        if examples or partial:
            parts = []
            if len(examples) == 1:
                n = examples[0][1]
                parts.append(f"{'the failing test' if n == 1 else f'all {n} failing tests'} of {e(examples[0][0])}")
            elif examples:
                parts.append(f"all failing tests of {e(examples_text(examples))}")
            parts += [f"{done} of {n} in {e(ex)}" for ex, done, n in partial]
            what = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + ", and " + parts[-1]
            return f"makes {what} {whose} pass ({k} of its {m} failing tests)"
        return f"makes {k} of the {m} failing tests {whose} pass"

    def link_sentences(self, issue, other):
        """Plain sentences on one link: the judgement of either analysis (each naming the tool that made it), then
        what was measured."""
        c, out = self.c, []
        mine, theirs = e(self.tool(issue)), e(self.tool(other))
        measured = c.evidence(issue, other) != "no"
        ref = self.link(other, f"issue {other}", closed=True)
        # A duplicate link that the tests contradict keeps its sentence (direction, parts, extent), followed by
        # what the tests say.
        contrast = c.contradiction(issue, other) if c.contradicted(issue, other) else None

        def duplicate(text):
            return text.removesuffix(".") + contrast if contrast else text

        for kind, items in c.link_items(issue, other).items():
            if kind == "duplicate":
                out += [duplicate(self.duplicate_sentence(ref, p, measured, mine)) for p in items]
            else:
                out.append(f"{e(CLAIM_TEXT[kind])} ({mine}'s judgement{'' if measured else ', not measured'}): "
                           f"{ref}, {passages_html(items, prose=c.prose)}")
        for kind, items in c.link_items(other, issue).items():
            if kind == "duplicate":
                out += [duplicate(c.incoming_sentence(other, p)) for p in items]
            else:
                out.append(f"The analysis of {ref} lists this issue as having the same or related root cause "
                           f"({theirs}'s judgement): {passages_html(items, prose=c.prose)}")
        measured = [self.measured_sentence(issue, issue, other), self.measured_sentence(issue, other, issue)]
        out += [m for m in measured if m]
        if any(measured) and (issue, other) not in c.kinds and (other, issue) not in c.kinds:
            out.append(self.model_said(issue, other))
        return " ".join(out)

    def duplicate_sentence(self, ref, p, measured, who):
        """A duplicate link written by this issue's analysis, by how much of this issue it covers; one sentence,
        ending with a full stop. `who` is the tool that made the analysis (HTML)."""
        prose, extent = self.c.prose, own_extent(p["own_part"])
        there = passages_html([p], False, prose)
        if extent == "whole":
            return (f"Likely duplicate ({who}'s judgement{'' if measured else ', not measured'}): {ref}, "
                    f"{passages_html([p], prose=prose)} It covers the whole of this issue.")
        if extent == "part":
            return (f"Part of this issue duplicates {ref}: {prose(p['own_part'])} is the same bug as {there} there "
                    f"({who}'s judgement).")
        if extent == "side":
            text = p["own_part"][len(NOT_REPORTED):].strip()
            return (f"A failure {who} found while analysing this issue, which the issue does not report "
                    f"({prose(text)}), duplicates {ref}, {passages_html([p], prose=prose)}")
        return (f"{who} judged this a duplicate of {ref}, {there}; whether that covers the whole of this issue is "
                "not recorded.")

    def shared_section(self, issue):
        c = self.c
        marks = c.link_marks(issue)
        icons = "".join(link_icon(k, marks[k], marks[k + "_tip"]) + " " for k in ("dup", "rel") if marks[k])
        body = f'<h2 id="duplicates">{icons}Duplicates and related issues</h2>\n'
        listed = [b for b, _ in c.claims.get(issue, [])]
        others = listed + sorted(c.linked(issue) - set(listed))
        if others:
            body += '<ul class="links">\n' + "".join(
                f"<li>{self.link_sentences(issue, other)}</li>\n" for other in others) + "</ul>\n"
        else:
            body += (f"<p>None: {e(self.tool(issue))} linked no other issue to this one, and "
                     + ("no fix tried between this issue and the others works for both" if c.compared(issue) else
                        "no shared fix recorded yet") + ".</p>\n")
        measured = c.measured_with(issue)
        if measured:
            body += ('<div class="measured"><p>Fixes tried on the other issue\'s tests:</p>\n'
                     + self.measured_rows(measured) + "</div>\n")
        return body

    def tests_table(self, issue):
        """The issue's tests and their latest results; grouped per example when the test names have one."""
        checks = self.c.checks(issue)
        # Tests named as controls (in newer analyses) are tagged; then a test that is not one and passed from its
        # first result is something the issue reports as wrong that worked.
        marked = any(control_name(name.split("/", 1)[1]) is not None for name in checks)
        claimed = [name for name, lines in checks.items() if marked and control_name(name.split("/", 1)[1]) is None
                   and lines[0]["result"] == "ok"]

        def label(name, lines):
            test, last = name.split("/", 1)[1], lines[-1]
            if not marked:
                return e(test), outcome(last)
            if control_name(test) is not None:
                return e(control_name(test)), outcome(last) + ' <span class="ctag">control</span>'
            if name in claimed:
                tag = ("claimed in the issue, did not fail" if last["result"] == "ok" else
                       "did not fail when first analysed")
                return e(test), outcome(last) + f' <span class="ctag warn">{tag}</span>'
            if last["result"] == "ok":
                return e(test), '<span class="ok">passes now</span>'
            return e(test), outcome(last)

        def row(name, lines):
            test, result = label(name, lines)
            return (f"<tr><td>{test}</td><td>{result}</td>"
                    f"<td>{e(lines[-1].get('detail', ''))}</td><td>{commit_link(lines[-1]['commit'])}</td>"
                    f"<td>{day(lines[-1]['date'])}</td></tr>\n")

        head = ("<thead><tr><th>Test</th><th>On SymPy master</th><th>Detail</th><th>Since commit</th><th>Date</th>"
                "</tr></thead>\n")
        if not self.c.has_examples(issue):
            body = "".join(row(name, lines) for name, lines in checks.items())
        else:
            groups = {}
            for name, lines in checks.items():
                groups.setdefault(example_of(name.split("/", 1)[1]) or "other tests", []).append((name, lines))
            body = ""
            for example in sorted(groups, key=lambda x: (x == "other tests", natural(x))):
                tests = groups[example]
                failing = sum(lines[-1]["result"] == "bug" for _, lines in tests)
                body += (f'<tr class="group"><th colspan="5">{e(example)}: {failing} of {len(tests)} '
                         f"{'test fails' if len(tests) == 1 else 'tests fail'}</th></tr>\n")
                body += "".join(row(name, lines) for name, lines in tests)
        passing = any(lines[-1]["result"] == "ok" for lines in checks.values())
        note = f"<p>{e(TESTS_NOTE.format(self.tool(issue)))}</p>\n" if passing else ""
        if claimed:
            n = len(claimed)
            note += (f"<p>{n} thing{'s' if n != 1 else ''} the issue reports as wrong worked when it was analysed: "
                     f"see the tests marked below and {e(self.tool(issue))}'s reason.</p>\n")
        return f'{note}<div class="table"><table>\n{head}<tbody>\n{body}</tbody></table></div>\n'

    def fix_summary(self, r):
        """A fix in a few words: files, size and what it makes pass of its own issue's tests."""
        parts = [f'{len(r["files"])} file{"s" if len(r["files"]) != 1 else ""}',
                 f'<span class="dadd">+{r["added"]}</span> <span class="ddel">−{r["removed"]}</span>']
        if r["tests"]:
            parts.append(f'{r["tests"][0]} of {r["tests"][1]} failing tests pass')
        elif r["passes"] == "pending":
            parts.append("test results pending")
        return " · ".join(parts)

    def entry(self, issue):
        c = self.c
        entry, run = c.entries[issue], c.run(issue)
        state = c.states.get(issue)
        verdict = entry["triage"]["verdict"]
        gone = f" {GONE_NOTE}" if c.reproduces(issue) == "no-longer" else ""
        body = (f'<h1>{e(self.label(issue))}{gone}</h1>\n<p><a href="{e(issue_url(issue))}">SymPy issue {issue}</a> on '
                f'GitHub{f" ({e(state)})" if state else ""}. Assessment: '
                f'<span class="label">{e(VERDICT_TEXT[verdict])}</span></p>\n')
        body += self.shared_section(issue)
        reason = cite_html(entry["triage"]["reason"], issue, c.largest(), c.types, c.entries)
        body += (f'<h2 id="assessment">Assessment</h2>\n<p>{e(VERDICT_TEXT[verdict].capitalize())}, '
                 f'{e(self.tool(issue))} judged: {reason}</p>\n')
        checks = c.checks(issue)
        if entry["script"]:
            body += '<h2 id="tests">Tests</h2>\n' + (self.tests_table(issue) if checks else "<p>Results pending.</p>\n")
        if entry["report"] is not None:
            report = cite_prose(render_markdown(entry["report"]), issue, c.largest(), c.types)
            body += f'<h2 id="report">Report</h2>\n<div class="report">\n{report}\n</div>\n'
        if entry["cause"] is not None:
            where = entry["cause"].get("cause_in", "sympy")  # absent (format 3): in SymPy
            modules = c.areas(issue)
            body += ('<h2 id="cause">Root cause</h2>\n<p>'
                     + ("In SymPy" if where == "sympy" else f"Outside SymPy, in <code>{e(where)}</code>")
                     + (f" (module: {e(', '.join(modules))})" if modules else "") + ".</p>\n")
        if entry["fixes"]:
            body += '<h2 id="fixes">Fixes</h2>\n'
            records = {r["name"]: r for r in self.fixes if r["n"] == issue}
            for name, text in entry["fixes"]:
                full, r = f"{issue}/{name}", records[name]
                body += (f'<div class="fixblock"><h3 id="fix-{e(name)}"><a href="{e(r["page"])}"><code>{e(name)}</code>'
                         f'</a></h3>\n<p>{c.prose(r["line"], issue)}</p>\n<p class="muted">'
                         f'{e(", ".join(r["files"]))} · {self.fix_summary(r)} · '
                         f'<a href="{e(r["page"])}">the patch, file by file</a></p>\n')
                for other, _, _, _ in r["others"]:
                    whose = "of " + self.link(other, f"issue {other}")
                    body += f"<p>Also {self.cover_words(c.cover_detail(issue, other, full), whose)}.</p>\n"
                if r["breaks"]:
                    body += (f'<p>Makes {len(r["breaks"])} test{"s" if len(r["breaks"]) != 1 else ""} fail that pass '
                             f'without it (<a href="{e(r["page"])}#facts">which</a>).</p>\n')
                body += "</div>\n"
        prefix = f"{issue}/"
        log = [m for m in c.log if m["check"].startswith(prefix)]
        if log:
            body += '<h2 id="history">Test results over time</h2>\n'
            body += table(["Date", "SymPy commit", "When", "Test", "With fix", "Result", "Detail"], [
                [day(m["date"]), commit_link(m["commit"]),
                 e(WHEN[m["job"]]) + ("" if m["run"] == (run or {}).get("id") else " (another analysis)"),
                 e(m["check"].split("/", 1)[1]), e(m.get("with_fix", "")), outcome(m), e(m.get("detail", ""))]
                for m in log])
        if run:
            steps = [STEP_LONG.get(step, step) for step in run["steps"]]
            fixes = len(entry["fixes"])
            parts = [name for name, present in (
                ("the assessment", True), ("tests", entry["script"]),
                ("a report on the root cause", entry["report"] is not None),
                (f"{fixes} fix{'es' if fixes != 1 else ''}", bool(fixes))) if present]
            has = (", ".join(parts[:-1]) + " and " if len(parts) > 1 else "") + parts[-1]
            ran = ""
            if entry["script"]:
                ran = " Scripts ran the tests on SymPy master" + (", with and without each fix" if fixes else "") + "."
            tool, agent = ENGINE_TEXT[engine(run)]
            body += ('<details class="produced"><summary>How this was produced</summary>\n'
                     f"<p>{agent} analysed the issue in {len(steps)} step{'s' if len(steps) != 1 else ''} "
                     f"({'; '.join(steps)}). This analysis has {has}.{ran}</p>\n")
            body += table(None, [["Date", e(run["date"])], ["SymPy commit", commit_link(run["sympy_commit"])],
                                 [f"{e(tool)} version", e(run["codex"])]])
            body += table(["Step", "Model", "Reasoning level", "Prompt version", "Time", "Tokens"], [
                [e(STEP_TEXT.get(step, step)), e(s["model"]), e(s["effort"]), e(s["prompt"]), duration(s["seconds"]),
                 tokens(s["tokens"])] for step, s in run["steps"].items()])
            body += f'<p class="muted">Record id: {e(run["id"])}</p>\n'
            # The issue's other analyses, side by side with this one (newest first): linked, not shown.
            others = sorted((r for r in c.runs if r["issue"] == issue and r["id"] != run["id"]),
                            key=lambda r: (r["date"], r["id"]), reverse=True)
            if others:
                body += ("<p>Other analyses of this issue (not shown on this site):</p>\n"
                         "<ul class=\"others\">\n")
                for r in others:
                    url = ANALYSIS_URL.format(int(issue), urllib.parse.quote(r["id"], safe=""))
                    body += (f'<li><a href="{e(url)}">{day(r["date"])}</a>: {e(models_text(r))} '
                             f"({e(ENGINE_TEXT[engine(r)][0])})</li>\n")
                body += "</ul>\n"
            body += "</details>\n"
        self.page(f"{issue}.html", f"{self.label(issue)} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap">\n{body}</main>\n')

    # The front page: the open issues that could probably be closed (suggestions.jsonl), with the reason.

    def issue_line(self, issue):
        """An issue on the front page: its state, then #N and its title as one link to the SymPy issue."""
        state, title = self.c.states.get(issue), self.c.titles.get(issue)
        icon = ICONS[state] + " " if state else ""
        return (f'<span class="iss">{icon}<a href="{e(issue_url(issue))}">#{int(issue)}'
                + (f" {title_html(title)}" if title else "") + "</a></span>")

    def closed_how(self, issue):
        """"closed as a duplicate on 2026-12-16", as far as the tracker data says it."""
        tracker = self.c.tracker.get(issue) or {}
        return (CLOSED_AS.get(tracker.get("reason"), "closed")
                + (f' on {day(tracker["closed"][:10])}' if tracker.get("closed") else ""))

    @staticmethod
    def number(issue):
        return f'<a href="{e(issue_url(issue))}">#{int(issue)}</a>'

    def numbers(self, issues):
        links = [self.number(i) for i in issues]
        return links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]

    def closing(self, action, keep, several=False):
        """"as a duplicate of #N" ("as duplicates of #N" for several issues), "as fixed" or "as not a bug"."""
        if action == "duplicate":
            return f"as {'duplicates' if several else 'a duplicate'} of {self.number(keep)}"
        return ACTION_TEXT[action]

    def keeper_changed(self, r):
        """A sentence for a group whose issue to keep the second model changed, else nothing."""
        first = self.c.suggested(r)[1]
        if r["action"] != "duplicate" or first == r["keep"]:
            return ""
        return f'<p class="muted">The first model had suggested keeping {self.number(first)} instead.</p>\n'

    def record_details(self, r):
        """The collapsed part of a suggestion: what each model said, who and when, and where the evidence is."""
        c, prose = self.c, self.c.prose
        close, keep = c.suggested(r)
        first = r["found"]
        body = f'<p class="who">Proposed by {e(first["by"])} on {day(first["date"])}'
        if (sorted(close), keep) != (sorted(r["close"]), r.get("keep")):
            body += f", first to close {self.numbers(close)} {self.closing(r['action'], keep, len(close) > 1)}"
        body += ".</p>\n<dl>" + "".join(
            f"<dt>{label}</dt><dd>{prose(first[key])}</dd>" for key, label in
            (("reason", "Reason"), ("evidence", "Evidence"), ("doubts", "Doubts")) if first[key].strip()) + "</dl>\n"
        check = r.get("checked")
        if check:
            body += (f'<p class="who">Checked by {e(check["by"])} on {day(check["date"])}, who reran the examples: '
                     f'{VERDICT_WORDS[check["verdict"]]}.</p>\n<dl><dt>Note</dt><dd>{prose(check["note"])}</dd>')
            if check["keep_open"]:
                body += "<dt>Kept open</dt><dd><ul>" + "".join(
                    f'<li>{self.number(k["issue"])}: {prose(k["why"])}</li>' for k in check["keep_open"]) + "</ul></dd>"
            if check["already_known"]:
                body += "<dt>Already known</dt><dd>The second model found this already said on the tracker.</dd>"
            body += "</dl>\n"
        else:
            body += '<p class="who">Not yet checked by a second model.</p>\n'
        dates = sorted({first["date"], *([check["date"]] if check else [])})
        body += (f"<p>The scripts and logs {'both models' if check else 'the first model'} wrote: " + ", ".join(
            f'<a href="{e(EVIDENCE_URL.format(d))}">suggestions/{e(d)}</a>' for d in dates)
            + " in the repository.</p>\n")
        named = dict.fromkeys([*([r["keep"]] if "keep" in r else []), *r["close"], *([keep] if keep else []), *close,
                               *(k["issue"] for k in (check or {}).get("keep_open", []))])
        analysed = [i for i in named if i in c.entries]
        if analysed:
            body += ("<p>Analyses on this site: " + ", ".join(
                f'<a href="{i}.html">issue {i}</a>' for i in analysed) + ".</p>\n")
        return f'<details class="why"><summary>Why, and how it was checked</summary>\n{body}</details>\n'

    def suggestion_html(self, r, still, done):
        """One suggestion: the issue to keep and those to close, the summary, what to do first, and the details."""
        html = f'<li class="sugg" id="s{int(r["id"])}">\n'
        if r["action"] == "duplicate":
            html += f'<div class="role">keep</div><div class="iss1">{self.issue_line(r["keep"])}</div>\n'
        html += '<div class="role">close</div><ul class="issues">' + "".join(
            f"<li>{self.issue_line(i)}</li>" for i in still) + "</ul>\n"
        if done:
            html += ('<p class="muted">Already closed: ' + "; ".join(
                f"{self.number(i)} ({self.closed_how(i)})" for i in done) + ".</p>\n")
        if r["status"] == "unchecked":
            html += f'<p>Suggested closing {self.closing(r["action"], r.get("keep"), len(still) > 1)}.</p>\n'
        html += self.keeper_changed(r) + f'<p class="said">{self.c.prose(r["summary"])}</p>\n'
        if "before_closing" in r:
            html += f'<p class="before"><b>Before closing:</b> {self.c.prose(r["before_closing"])}</p>\n'
        return html + self.record_details(r) + "</li>\n"

    def front_page(self):
        c, front = self.c, self.c.front()
        shown = [item for action, *_ in FRONT_SECTIONS for item in front["agreed"][action]]
        issues = sum(len(still) for _, still, _ in shown)
        body = ('<h1>SymPy issues that could probably be closed</h1>\n'
                '<p class="lead">Each suggestion was proposed by an AI model that read the whole catalogue of '
                "analysed issues and ran the issues' examples on SymPy master. A different AI model then checked "
                "it independently, running the examples again. A suggestion is listed here only where the second "
                "model agrees. No person has reviewed them: read the issue, and the note before closing, before "
                "acting on one.</p>\n"
                f'<p class="count"><b>{issues} issue{"s" if issues != 1 else ""}</b> in '
                f'<b>{len(shown)} suggestion{"s" if len(shown) != 1 else ""}</b>.</p>\n')
        if not c.fetched:
            body += ('<p class="before">The issues\' states could not be fetched for this build, so some of these '
                     "issues may already be closed.</p>\n")
        elif front["unknown"]:
            several = len(front["unknown"]) > 1
            body += (f'<p class="before">The state{"s" if several else ""} of {self.numbers(front["unknown"])} could '
                     f'not be fetched for this build, so {"they are" if several else "it is"} counted as open and '
                     f'may already be closed.</p>\n')
        for action, anchor, heading, intro in FRONT_SECTIONS:
            items = front["agreed"][action]
            body += f'<h2 id="{anchor}">{e(heading)}</h2>\n<p class="muted">{e(intro)}</p>\n'
            body += ('<ul class="suggs">\n' + "".join(self.suggestion_html(*item) for item in items) + "</ul>\n"
                     if items else "<p>None at the moment.</p>\n")
        if front["another_look"]:
            body += ('<h2 id="another-look">Needs another look</h2>\n<p class="muted">The issue these were to be '
                     "closed against has been closed, so they should not be closed against it.</p>\n"
                     '<ul class="suggs">\n')
            for r, still in front["another_look"]:
                body += (f'<li class="sugg" id="s{int(r["id"])}">\n<ul class="issues">'
                         + "".join(f"<li>{self.issue_line(i)}</li>" for i in still) + "</ul>\n"
                         f'<p>Suggested {self.closing("duplicate", r["keep"], len(still) > 1)}, which is now '
                         f'{self.closed_how(r["keep"])}.</p>\n' + self.keeper_changed(r)
                         + f'<p class="said">{c.prose(r["summary"])}</p>\n'
                         + self.record_details(r) + "</li>\n")
            body += "</ul>\n"
        if front["unchecked"]:
            body += ('<h2 id="unchecked">Not yet checked by a second model</h2>\n<p class="muted">Proposed by the '
                     "first model only.</p>\n<ul class=\"suggs\">\n" + "".join(
                         self.suggestion_html(*item) for item in front["unchecked"]) + "</ul>\n")
        body += ('<h2 id="not-agreed">Suggested by the first model, not agreed by the second</h2>\n<p class="muted">'
                 "The second model reran the examples and did not agree that these issues should be closed. They "
                 "show what the second look catches.</p>\n")
        if front["not_agreed"]:
            body += '<ul class="suggs">\n'
            for r, item, still in front["not_agreed"]:
                keep = c.suggested(r)[1]
                issues_ = still or [item["issue"]]
                why = c.prose(r["summary"]) if item is None else c.prose(item["why"])
                body += (f'<li class="sugg" id="{"s" if item is None else "k"}{int(r["id"])}'
                         f'{"" if item is None else "-" + str(int(item["issue"]))}">\n<ul class="issues">'
                         + "".join(f"<li>{self.issue_line(i)}</li>" for i in issues_) + "</ul>\n"
                         f'<p>Suggested closing {self.closing(r["action"], keep, len(issues_) > 1)}. '
                         f'<span class="said">Not agreed: {why}</span></p>\n' + self.record_details(r) + "</li>\n")
            body += "</ul>\n"
        else:
            body += "<p>None at the moment.</p>\n"
        body += ('<h2 id="closed">Now closed on the tracker</h2>\n<p class="muted">Issues named in the suggestions '
                 "above that are closed on the tracker now. Some may have been closed before they were suggested: "
                 "the first model works from a copy of the tracker that can be some hours old.</p>\n")
        if front["closed"]:
            rows = []
            for issue, records in front["closed"].items():
                said = {}  # each distinct action, issue to keep and verdict, in file order
                for r in records:
                    if r["status"] == "unchecked":
                        how = "not yet checked by a second model"
                    elif r["status"] == "agreed" and issue in r["close"]:
                        how = "both models agreed"
                    else:
                        how = "the second model did not agree"
                    keep = r.get("keep") if issue in r["close"] else c.suggested(r)[1]
                    said.setdefault(f"{self.closing(r['action'], keep)} ({how})", None)
                rows.append(f"<li>{self.issue_line(issue)}: {self.closed_how(issue)}. Suggested "
                            + "; suggested ".join(said) + ".</li>\n")
            body += '<ul class="closed">\n' + "".join(rows) + "</ul>\n"
        else:
            body += "<p>None.</p>\n"
        self.page("index.html", "SymPy issues that could probably be closed", self.small_header(),
                  f'<main class="page wrap front">\n{body}</main>\n', head=REDIRECT,
                  who="Suggested and checked by AI models")

    def about(self):
        # The tools that made the analyses: the sentences on all analyses name each one, and no single one.
        present = {engine(r) for r in self.c.runs} or set(ENGINE_TEXT)
        tools = [ENGINE_TEXT[name][1].rstrip(",") for name in ENGINE_TEXT if name in present]
        made = (f"by {tools[0]}" if len(tools) == 1 else
                "by an AI coding agent: " + ", or ".join(tools) + "; each issue's page says which")
        body = (
            "<p>This site suggests SymPy issues that could probably be closed (the front page), and lists SymPy "
            "issues together with an analysis of each one. It is unofficial: it is not part of the SymPy project, "
            "and nobody reviews the suggestions or the analyses before they appear here. Only some of the listed "
            "issues have an analysis; the others appear because an analysis links to them.</p>\n"
            f"<p>Each analysis is made {e(made)}. First it decides whether the report describes "
            "a bug (the triage; its outcome is the assessment), and for a bug it writes tests that show it. Only for "
            "a confirmed bug does it go on: it looks for the root cause and lists other issues that it judges to be "
            "duplicates or to have the same or a related root cause, and then it writes fixes.</p>\n"
            "<p>Scripts run the tests on SymPy master, with and without each fix, and again when master changes. "
            "Each fix is also tried on the other issues' tests (the cross-check). A log records the first results "
            "and every later change of a result, not every run.</p>\n"
            "<p>\"Measured\" always means that a script ran the tests: for example, a \"same fix\" link means that "
            "a fix written for one issue makes some or all of the other issue's currently failing tests pass. "
            "\"Likely duplicate\" and \"related root cause\" are the judgement of the agent that made the analysis, "
            "and are not measured.</p>\n"
            "<p>Each issue's page ends with a collapsed section on how its analysis was produced: the steps that "
            "were run, the model and reasoning level of each, the tool that ran them and its version, and the SymPy "
            "commit (the provenance).</p>\n"
            f'<p>The analyses, the tests, the fixes and the log of results are in the <a href="{REPO_URL}">'
            "repository</a>.</p>\n"
            '<h2 id="suggestions">The suggestions on the front page</h2>\n'
            "<p>The front page lists open issues that could probably be closed: as a duplicate of another issue, "
            "because what they report no longer goes wrong on SymPy master, or because it is not a bug. These "
            "suggestions come from a separate reading step, not from the analyses directly.</p>\n"
            "<p>First, one AI model (Codex) reads across the whole catalogue: the analyses, the issues and their "
            "discussions. It runs the issues' examples on SymPy master, with and without the fixes, and writes a "
            "suggestion with its reason, its evidence and its doubts. Then a different AI model (Claude Opus) "
            "checks each suggestion on its own: it reruns the examples, reads the issues again, and says whether "
            "it agrees, agrees in part, or does not agree, and why. The scripts and logs of both are in the "
            "repository, under <code>suggestions/</code>.</p>\n"
            "<p>Each suggestion has one of three statuses:</p>\n<ul>\n"
            "<li><b>agreed</b>: both models agree that the issues it lists could be closed. Where the second model "
            "agrees only in part, the suggestion lists only the issues it agrees on, and the others are shown "
            "as not agreed, except one that it chose as the issue to keep instead;</li>\n"
            "<li><b>disputed</b>: the first model suggested it and the second did not agree;</li>\n"
            "<li><b>unchecked</b>: no second model has looked at it yet.</li>\n</ul>\n"
            "<p>Only agreed suggestions are listed as suggestions, and only while their issues are open on the "
            "tracker. An issue that is closed on the tracker is listed at the end of the front page, under "
            "\u201cNow closed on the tracker\u201d, whether it was closed before or after it was suggested: the "
            "first model works from a copy of the tracker that can be some hours old.</p>\n"
            "<p>\u201cAgreed\u201d means that two models, working separately, came to the same conclusion "
            "and that the examples were run twice. It does not mean that a person has checked it, that SymPy's "
            "maintainers agree, or that nothing else in a long discussion is still wanted: read the issue, and "
            "the note before closing, first.</p>\n"
            "<p>The suggestions are kept in <code>suggestions.jsonl</code> in the repository; the issues' states "
            "are fetched from the tracker each time the site is built.</p>\n")
        self.static_page("about.html", "About", body)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", metavar="DIR", required=True, help="the folder to write the site to")
    parser.add_argument("--titles", metavar="FILE", help="JSON object mapping issue numbers to titles")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    titles = {}
    if args.titles:
        try:
            titles = json.loads(Path(args.titles).read_text(encoding="utf-8"))
        except (OSError, ValueError) as err:
            print(f"{args.titles}: {err}; building without titles", file=sys.stderr)
        if not isinstance(titles, dict):
            titles = {}
    catalogue = Catalogue(args.root, titles)
    for problem in catalogue.suggestion_problems:
        print(problem, file=sys.stderr)
    Site(catalogue, args.out).build()
    print(f"site written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
