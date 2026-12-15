#!/usr/bin/env python3
"""Build the static site of the catalogue from the entries and the two tables.

    python build_site.py --out DIR [--titles FILE] [--root DIR]

Everything on the site is derived at build time from entries/, runs.jsonl
and measurements.jsonl (and state.json for the cross-check's progress).
Files:

  index.html          the list of issues, newest first: every entry, and every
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
  closable.html, fixes.html, issues.html, now-passing.html, cross-fixes.html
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
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import KINDS, ROOT, current_runs, read_jsonl, read_state  # noqa: E402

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
    "no-longer": '<svg class="icon fixed" viewBox="0 0 16 16" width="16" height="16" role="img" '
                 'aria-label="No longer reproduces on SymPy master"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" '
                 'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
                 '<path d="M2.5 13.5l11-11" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
}
TAG_ICON = ('<svg class="tag" viewBox="0 0 16 16" width="10" height="10" aria-hidden="true"><path d="M2 2h5.5L14 8.5 '
            '8.5 14 2 7.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
            '<circle cx="5" cy="5" r="1.2" fill="currentColor"/></svg>')
LEGEND = (f'{ICONS["open"]} open {ICONS["closed"]} closed {ICONS["yes"]} reproduces on SymPy master '
          f'{ICONS["no-longer"]} no longer reproduces <span class="lbl claim">outlined</span> Codex\'s judgement '
          '<span class="lbl measured">same fix</span> measured by running the tests '
          f'<span class="lbl tracker">{TAG_ICON}label</span> a label on the SymPy issue')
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
SOURCE = ("Where these come from: some of the listed issues are analysed by Codex, OpenAI's coding agent (which "
          "model and which version, at the bottom of each issue's page); only confirmed bugs get a root cause and "
          "fixes. \"Measured\" always means that a script ran the tests; the results record the first results and "
          "later changes.")
OLD_PAGES = {
    "closable.html": ("Probably closable", "tests:passing type:confirmed-bug,already-fixed"),
    "now-passing.html": ("Now passing on master", "tests:passing type:confirmed-bug,already-fixed"),
    "fixes.html": ("Bugs with a fix", "fix:passes"),
    "issues.html": ("All issues", "show:all"),
    "cross-fixes.html": ("Fixes that fix other issues", None),
}


def e(value):
    return escape(str(value), quote=True)


def issue_url(issue):
    return ISSUE_URL.format(int(issue))


def commit_link(commit):
    return f'<a class="nowrap" href="{e(COMMIT_URL.format(commit))}"><code>{e(commit[:10])}</code></a>'


def day(date):
    return f'<span class="nowrap">{e(date)}</span>'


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


def fix_description(text):
    """The text of a fix before its first `diff --git` line."""
    lines = text.split("\n")
    for n, line in enumerate(lines):
        if line.startswith("diff --git "):
            return "\n".join(lines[:n]).strip()
    return ""


def shorten(text, limit=200):
    """Text on one line, cut at about `limit` characters on a word boundary."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit - 3].rsplit(" ", 1)[0].rstrip(",;:") + "..."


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


def fix_areas(diff):
    """The SymPy subpackages a fix changes, from its paths ("sympy" for a file directly in sympy/);
    files in tests/ folders and outside sympy/ (such as doc/) are ignored."""
    areas = set()
    for line in diff.split("\n"):
        m = re.match(r"(?:--- a/|\+\+\+ b/)(\S+)", line)
        if not m:
            continue
        parts = m.group(1).split("/")
        if parts[0] != "sympy" or "tests" in parts[:-1]:
            continue
        areas.add(parts[1] if len(parts) > 2 else "sympy")
    return areas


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


def tracker_data(value):
    """The opening date, labels, comment count and linked pull requests of one issue, checked."""
    created = value.get("created")
    labels = value.get("labels") if isinstance(value.get("labels"), list) else []
    prs = value.get("prs") if isinstance(value.get("prs"), list) else [] if "prs" in value else None
    comments = value.get("comments")
    return {
        "created": created if isinstance(created, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T[\d:.]+Z", created)
        else None,
        "labels": [[label["name"], label_color(label.get("color"))] for label in labels
                   if isinstance(label, dict) and isinstance(label.get("name"), str)],
        "comments": comments if type(comments) is int and comments >= 0 else None,
        "prs": None if prs is None else [pr["number"] for pr in prs
                                         if isinstance(pr, dict) and type(pr.get("number")) is int],
        "prs_open": sum(1 for pr in prs or [] if isinstance(pr, dict) and pr.get("state") == "open"),
    }


class Catalogue:
    """The entries and both tables, with what the pages derive from them."""

    def __init__(self, root, titles=None):
        root = Path(root)
        self.titles, self.states, self.tracker = {}, {}, {}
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
        self.runs = read_jsonl(root / "runs.jsonl")
        self.log = read_jsonl(root / "measurements.jsonl")
        self.state = read_state(root)
        self.run_by_id = {r["id"]: r for r in self.runs}
        self.current = current_runs(self.runs)
        self.entries = {}
        folders = (root / "entries").iterdir() if (root / "entries").is_dir() else []
        for folder in sorted((p for p in folders if p.is_dir() and p.name.isdigit()), key=lambda p: int(p.name)):
            self.entries[int(folder.name)] = self.read_entry(folder)
        # The model's claims: the issues each entry names in same_cause_as, and who names each issue.
        # Each claim has a kind: "duplicate" or "same-cause" (entry format 2); a claim without one (format 1)
        # is "same-cause". An issue named more than once is one claim, with the parts joined and the stronger
        # kind.
        self.claims, self.named_by, self.kinds = {}, {}, {}
        for issue, entry in self.entries.items():
            parts = {}
            for claim in (entry["cause"] or {}).get("same_cause_as", []):
                parts.setdefault(claim["issue"], []).append(claim["part"])
                kind = "duplicate" if claim.get("kind") == "duplicate" else "same-cause"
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
               "named_by": [[a, part, self.kinds[a, issue]] for a, part in self.named_by.get(issue, [])],
               "linked": sorted(self.linked(issue)),
               "shares": self.shares(issue), "shared_text": self.shared_text(issue)}
        if issue not in self.entries:
            return dict(row, entry=False, verdict=None, reason="", cause="", area=[], symptom=[], failing=None,
                        checks=None, status=None, fix=None, fix_text="", fix_score=None, date=None, time=None,
                        checknames=[])
        checks = self.checks(issue)
        failing = self.failing(issue)
        run = self.run(issue)
        return dict(row, entry=True, verdict=self.verdict(issue), reason=self.entries[issue]["triage"]["reason"],
                    cause=self.one_line(issue), area=self.areas(issue),
                    symptom=[k for k in KINDS if k in {m["kind"] for m in failing}],
                    failing=len(failing) if checks else None, checks=len(checks) or None,
                    status=("failing" if failing else "passing") if checks else None,
                    fix=self.fix_state(issue), fix_text=self.fix_text(issue), fix_score=self.fix_score(issue),
                    date=run["date"] if run else None, time=run["id"].split("-", 1)[1] if run else None,
                    checknames=[c.split("/", 1)[1] for c in checks])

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
        makes all of them pass, "part" when some, else None (also when it makes none of them pass)."""
        cover = self.fix_cover(fix_issue, check_issue)
        if cover is None:
            return None
        k, m, _ = cover
        return "full" if m and k == m else "part"

    def fix_cover(self, fix_issue, check_issue):
        """(k, m, fix): the fix of one issue that makes the most of the other issue's m currently failing tests
        pass makes k of them pass (k > 0); None when no fix of the one makes any of them pass."""
        made = {}
        for line in self.shared_effects(fix_issue, check_issue):
            made.setdefault(line["with_fix"], set()).add(line["check"])
        if not made:
            return None
        target = self.target_checks(check_issue)
        k, fix = max((len(target & checks), name) for name, checks in made.items())
        return k, len(target), fix

    def model_view(self, a, b):
        """What Codex's analysis of issue a said about issue b: ("names", part) when it lists b; ("ruled-out",
        anchor) when its report mentions b among excluded candidates; ("mentions", anchor) when it mentions b
        otherwise; ("silent", None)."""
        if self.names(a, b):
            return "names", self.part(a, b)
        report = (self.entries.get(a) or {}).get("report")
        return (report and report_mention(report, b)) or ("silent", None)

    def claimed_by_model(self, a, b):
        """For a measured link between a and b, what Codex said in either analysis: "yes", "considered and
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

    def linked(self, issue):
        """The issues linked with this one: named by it, naming it, or measured either way."""
        out = {b for b, _ in self.claims.get(issue, [])} | {a for a, _ in self.named_by.get(issue, [])}
        out |= {int(m["check"].split("/")[0]) for m in self.shared_effects(fix_issue=issue)}
        out |= {int(m["with_fix"].split("/")[0]) for m in self.shared_effects(check_issue=issue)}
        return out

    def statuses(self, a, b):
        """The status of entry a's claim that issue b shares its cause."""
        out = [CLAIM_CHIPS[self.kinds[a, b]]] if (a, b) in self.kinds else []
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
            "same-cause": len(self.claim_pairs("same-cause")),
            "samefix": sum(self.evidence(*pair) == "yes" for pair in self.measured_pairs()),
            "part": sum(self.evidence(*pair) == "part" for pair in self.measured_pairs()),
            "mutual": len(self.mutual()),
            "several": len(self.named_by_several()),
        }

    def measured_pairs(self):
        """Every pair (a, b), a < b, where a fix of one makes a currently failing test of the other pass."""
        return sorted({tuple(sorted((int(m["with_fix"].split("/")[0]), int(m["check"].split("/")[0]))))
                       for m in self.shared_effects()})

    def claim_pairs(self, kind):
        """Every pair (a, b), a < b, where an entry names the other and the stronger claim has this kind."""
        pairs = {tuple(sorted((a, b))) for a, named in self.claims.items() for b, _ in named}
        return sorted(p for p in pairs if self.claim_kind(*p) == kind)

    def waiting(self):
        """(runs not cross-checked yet, current runs)."""
        current = set(self.current.values())
        return len(current - set(self.state["cross_checked_runs"])), len(current)


class Site:
    def __init__(self, catalogue, out):
        self.c, self.out = catalogue, Path(out)

    def title(self, issue):
        return self.c.titles.get(issue)

    def label(self, issue):
        return f"Issue {issue}" + (f": {self.title(issue)}" if self.title(issue) else "")

    def link(self, issue, text=None):
        """A link to the entry page when there is an entry, else to the SymPy issue."""
        href = f"{issue}.html" if issue in self.c.entries else issue_url(issue)
        return f'<a href="{e(href)}">{e(text or f"issue {issue}")}</a>'

    def named_issue(self, issue):
        """A named issue: link, title when known, and open or closed when known."""
        state = self.c.states.get(issue)
        return self.link(issue, self.label(issue)) + (f' <span class="muted">({e(state)})</span>' if state else "")

    def summary_table(self):
        n = self.c.summary()
        rows = [
            ['<a href="#duplicates">Likely duplicates</a> (Codex\'s judgement), pairs of issues', n["duplicate"]],
            ['<a href="#same-cause">Same or related root cause</a> (Codex\'s judgement), pairs of issues',
             n["same-cause"]],
            ['<a href="#same-fix">Same fix</a> (measured), pairs of issues', n["samefix"]],
            ['<a href="#same-fix">Same fix, in part</a> (measured), pairs of issues', n["part"]],
            ['<a href="#several">Issues listed in more than one report</a>', n["several"]],
            ["Confirmed bugs whose report lists other issues",
             f'<a href="index.html?q=shares:names">{n["naming"]}</a> of {n["confirmed"]}'],
            ["Issues those reports list",
             f'<a href="index.html?q=shares:named-by">{n["issues"]}</a>, of which {n["untriaged"]} not analysed yet'],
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
                f'<a href="{fix_issue}.html#fix-{e(fix_name)}"><code>{e(fix)}</code></a>',
                self.link(other, f"issue {other}"),
                f'<span class="nowrap">{"all " if k == m and m else ""}{k} of {m}</span>',
                e(", ".join(c.split("/", 1)[1] for c in checks)),
                commit_link(max(found, key=lambda line: line["date"])["commit"]),
                e(self.c.claimed_by_model(int(fix_issue), other))]))
        return table(["Fix", "Other issue", "Its failing tests this fix makes pass", "Tests", "SymPy commit",
                      "Did Codex also link them?"], [row for *_, row in sorted(rows)])

    def measured_on(self):
        if not self.c.log:
            return "No measurements yet."
        last = self.c.log[-1]
        return f"Measured on SymPy master {commit_link(last['commit'])}, {e(last['date'])}."

    def page(self, name, title, header, body, main_class="page wrap"):
        html = (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{e(title)}</title>\n<link rel="stylesheet" href="style.css">\n'
                + ('<script src="app.js"></script>\n' if name == "index.html" else "")
                + f'</head>\n<body>\n{header}{body}'
                f'<footer class="wrap">{self.measured_on()} Unofficial. Written by an AI model and checked by '
                f'scripts; not reviewed by a person. Not part of the SymPy project. '
                f'<a href="{REPO_URL}">Repository</a>.</footer>\n</body>\n</html>\n')
        (self.out / name).write_text(html, encoding="utf-8")

    def small_header(self):
        return (f'<header class="top wrap"><div class="title-row"><a class="home" href="index.html">SymPy issue '
                f'catalogue</a><div class="links"><a href="shared-causes.html">Duplicates and related issues</a>'
                f'<a href="about.html">About</a>'
                f'<a href="{REPO_URL}">Repository</a></div></div></header>\n')

    def static_page(self, name, title, body):
        self.page(name, f"{title} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap">\n<h1>{e(title)}</h1>\n{body}</main>\n')

    def build(self):
        self.out.mkdir(parents=True, exist_ok=True)
        for asset in ("style.css", "app.js"):
            shutil.copy(ASSETS / asset, self.out / asset)
        self.index()
        self.shared_causes()
        self.about()
        for issue in self.c.entries:
            self.entry(issue)
        for name, (title, query) in OLD_PAGES.items():
            target = "shared-causes.html" if query is None else f"index.html?q={query.replace(' ', '+')}"
            label = "Duplicates and related issues" if query is None else f"the list, searching {query}"
            self.static_page(name, title, f'<p>This page is now part of <a href="{e(target)}">{e(label)}</a>.</p>\n')

    def index(self):
        rows = self.c.records()
        # Characters the HTML parser would act on inside the script element are written as JSON escapes.
        data = json.dumps(rows, ensure_ascii=False, separators=(",", ":"))
        data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
        help_rows = [
            ("words", "issue number, title, Codex's reasoning and root cause, test names, numbers of linked issues"),
            ("-word", "leave out issues that contain the word"),
            ("type:confirmed-bug,needs-decision", "a comma means or; different qualifiers combine with and"),
            ("-type:usage-error", "a leading - excludes"),
            ("type:confirmed-bug|already-fixed|could-not-reproduce|usage-error|works-as-intended|needs-decision|"
             "feature-request|question", "Codex's assessment of the report (question: not a bug report)"),
            ("claim:duplicate|same-cause|none", "Codex's judgement (outlined chips): a likely duplicate of another "
             "issue; the same or related root cause as another issue; neither"),
            ("samefix:yes|part|no", "measured (filled chips): a fix for one issue makes all of another issue's "
             "failing tests pass, some of them, or none"),
            ("links:31287", "issues linked with issue 31287, by Codex or by a fix"),
            ("fix:passes|partial|nothing|none", "the issue's own fix makes every failing test pass, some, none of "
             "them; or there is no fix"),
            ("tests:failing|passing", "the issue's tests on SymPy master now"),
            ("fails:wrong|exception|hang", "how the failing tests fail: a wrong result, an exception, a hang"),
            ('label:"Wrong Result"', "a label on the SymPy issue (quotes for spaces)"),
            ("has:pr, no:pr", "a pull request is linked to the issue, or none"),
            ("state:open|closed", "the issue's state on GitHub"),
            ("module:integrals", "the SymPy module the fix changes"),
            ("show:all", "also show feature requests and questions"),
            ("sort:opened|comments|analysed|links|failing", "the order of the list (opened: newest first)"),
        ]
        header = (
            f'<header class="top wrap">\n<div class="title-row"><h1>SymPy issue catalogue</h1>'
            '<span class="note">Unofficial. Written by an AI model and checked by scripts, not reviewed by a '
            f'person.</span><div class="links"><a href="shared-causes.html">Duplicates and related issues</a>'
            f'<a href="about.html">About</a>'
            f'<a href="{REPO_URL}">Repository</a></div></div>\n'
            '<div class="qrow jsonly"><input id="q" type="search" autocomplete="off" spellcheck="false" '
            'placeholder="Search issues, for example 31287, integrate or label:&quot;Wrong Result&quot;" '
            'aria-label="Search issues"><button type="button" class="btn" id="helpbtn" aria-expanded="false" '
            'aria-controls="help" title="Search syntax">?</button></div>\n'
            '<div id="help" class="jsonly" hidden><dl>'
            + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in help_rows)
            + f"</dl><p class=muted>{LEGEND}</p><p class=muted>{e(SOURCE)}</p><p class=muted>Keys: "
            "<span class=kbd>/</span> search, "
            "<span class=kbd>j</span> "
            "<span class=kbd>k</span> next and previous, <span class=kbd>Esc</span> close.</p></div>\n</header>\n")
        app = ('<main class="app wrap no-detail jsonly">\n'
               '<section class="box" aria-label="Issues"><div class="lhead"><div class="tabs" id="tabs"></div>'
               '<div class="fbtns" id="fbtns"></div></div>\n'
               f'<details class="legend" id="legend" open><summary>Legend</summary>{LEGEND}</details>\n'
               '<div class="resbar"><span id="count"></span><span id="hiddenwrap"></span>'
               '<span id="warn" role="status"></span>'
               '<button type="button" class="linkbtn" id="reset" data-reset="1" hidden>Clear the search</button>'
               '</div>\n<ul id="list"></ul></section>\n'
               '<aside class="box" id="detail" aria-label="Details" hidden></aside>\n</main>\n')
        default = [r for r in rows if r["verdict"] not in HIDDEN]
        static = ('<main class="page wrap nojs">\n<p>Issues newest first, without feature requests and questions '
                  f"({len(rows) - len(default)} more). Searching and filtering need JavaScript.</p>\n"
                  + self.static_table(default) + "</main>\n")
        script = f'<script id="data" type="application/json">{data}</script>\n'
        self.page("index.html", "SymPy issue catalogue", header, app + static + script)

    def static_table(self, rows):
        out = []
        for r in rows:
            title = (f'<a href="{r["n"]}.html">{e(r["title"] or "analysis")}</a>' if r["entry"]
                     else f'<span class="muted">{e(r["title"])} (not analysed yet)</span>')
            chips = [CLAIM_CHIPS[r["claim"]]] if r["claim"] else []
            chips += [FIX_CHIPS[r["samefix"]]] if r["samefix"] in FIX_CHIPS else []
            out.append([f'<a href="{e(issue_url(r["n"]))}">{r["n"]}</a>', title,
                        {"yes": "yes", "no-longer": "no longer"}.get(r["repro"], ""),
                        day(r["created"][:10]) if r["created"] else "", e(", ".join(name for name, _ in r["labels"])),
                        e(r["state"] or ""), e(VERDICT_TEXT.get(r["verdict"], "")), e("; ".join(chips)),
                        e(r["fix_text"]), r["prs"] or "", e(r["cause"])])
        return table(["Issue", "Title", "Reproduces", "Opened", "Labels", "State", "Assessment",
                      "Duplicates and related", "Fix", "PRs", "Root cause"], out, num=(9,))

    def claim_rows(self, kind):
        """The pairs whose stronger link has this kind: one row per direction Codex linked, in that direction's
        own words and part."""
        c, rows = self.c, []
        for a, b in c.claim_pairs(kind):
            for x, y in ((a, b), (b, a)):
                if (x, y) in c.kinds:
                    rows.append([f"{a} and {b}", self.link(x, self.label(x)), e(CLAIM_CHIPS[c.kinds[x, y]]),
                                 self.named_issue(y), e(c.part(x, y)), e(FIX_CHIPS.get(c.evidence(a, b), ""))])
        return table(["Pair", "Codex's analysis of", "lists as", "issue", "Which part", "Same fix (measured)"],
                     rows) if rows else "<p>None.</p>\n"

    def shared_causes(self):
        c = self.c
        body = (f"<p>{SOURCE} Outlined chips on the list (likely duplicate, related root cause) are Codex's "
                "judgements; filled chips (same fix, same fix (in part)) are measured. Judgements are not chained "
                "into groups, since some issues report several unrelated bugs.</p>\n")
        body += '<h2 id="summary">Summary</h2>\n' + self.summary_table()
        body += ('<h2 id="duplicates">Likely duplicates</h2>\n<p>Codex\'s judgement, not measured: the same bug '
                 "is reported again.</p>\n" + self.claim_rows("duplicate"))
        body += ('<h2 id="same-cause">Same or related root cause</h2>\n<p>Codex\'s judgement, not measured: the '
                 "same code, or closely related code, fails for the same or a related reason, in a different report. "
                 "A report often lists one example or item of a "
                 "longer issue (shown under Which part).</p>\n" + self.claim_rows("same-cause"))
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
        body += ('<h2 id="several">Issues listed in more than one report</h2>\n<p>Codex\'s judgement, not '
                 "measured: two or more reports list the same issue as a duplicate or as having the same or "
                 "related root cause, so those reports may share it too. An issue that reports several bugs may "
                 "be listed for different ones.</p>\n")
        several = c.named_by_several()
        for issue, by in several:
            where = "" if issue in c.entries else ", not analysed yet"
            body += f"<h3>{self.named_issue(issue)}{e(where)}</h3>\n<ul>\n" + "".join(
                f"<li>listed in the analysis of {self.link(a, self.label(a))}: {e(part)}</li>\n"
                for a, part in by) + "</ul>\n"
        body += "" if several else "<p>None.</p>\n"
        self.static_page("shared-causes.html", "Duplicates and related issues", body)

    def model_said(self, a, b):
        """What Codex's analyses of issues a and b said about each other, for a measured link that neither
        made (a is the page's issue)."""
        def where(issue, anchor, words):
            return f'<a href="{issue}.html#{e(anchor or "report")}">{words}</a>'

        own, anchor = self.c.model_view(a, b)
        if own == "ruled-out":
            return (f"Codex did not link the two: {where(a, anchor, 'its report')} discusses issue {b} and rules it "
                    "out.")
        if own == "mentions":
            return (f"Codex did not link the two: {where(a, anchor, 'its report')} mentions issue {b} but does not "
                    "list it as sharing a cause.")
        other, anchor = self.c.model_view(b, a) if b in self.c.entries else ("silent", None)
        theirs = f"issue {b}'s report"
        if other == "ruled-out":
            return (f"Codex did not link the two: this issue's report does not mention issue {b}, and "
                    f"{where(b, anchor, theirs)} discusses this issue and rules it out.")
        if other == "mentions":
            return (f"Codex did not link the two: this issue's report does not mention issue {b}, and "
                    f"{where(b, anchor, theirs)} mentions this issue but does not list it as "
                    "sharing a cause.")
        return f"Codex did not link the two: its report does not mention issue {b}."

    def measured_sentence(self, issue, fix_issue, check_issue):
        cover = self.c.fix_cover(fix_issue, check_issue)
        if cover is None:
            return ""
        k, m, _ = cover
        head = "Same fix (measured)" if m and k == m else "Same fix, in part (measured)"
        tests = ("the failing test" if m == 1 else f"all {m} failing tests") if m and k == m else \
            f"{k} of the {m} failing tests"
        if fix_issue == issue:
            return f"{head}: this issue's fix makes {tests} of issue {check_issue} pass."
        return f"{head}: the fix for issue {fix_issue} makes {tests} of this issue pass."

    def link_sentences(self, issue, other):
        """Plain sentences on one link: Codex's judgement either way, then what was measured."""
        c, out = self.c, []
        if (issue, other) in c.kinds:
            label = CLAIM_TEXT[c.kinds[issue, other]]
            measured = c.evidence(issue, other) != "no"
            out.append(f"{e(label)} (Codex's judgement{'' if measured else ', not measured'}): "
                       f"{self.link(other, f'issue {other}')}, {e(sentence(c.part(issue, other)))}")
        if (other, issue) in c.kinds:
            what = ("as a likely duplicate" if c.kinds[other, issue] == "duplicate" else
                    "as having the same or related root cause")
            out.append(f"{self.link(other, f'Issue {other}')}'s analysis lists this issue {what} "
                       f"(Codex's judgement): "
                       f"{e(sentence(c.part(other, issue)))}")
        measured = [self.measured_sentence(issue, issue, other), self.measured_sentence(issue, other, issue)]
        out += [m for m in measured if m]
        if any(measured) and (issue, other) not in c.kinds and (other, issue) not in c.kinds:
            out.append(self.model_said(issue, other))
        return " ".join(out)

    def shared_section(self, issue):
        c = self.c
        body = '<h2 id="duplicates">Duplicates and related issues</h2>\n'
        listed = [b for b, _ in c.claims.get(issue, [])]
        others = listed + sorted(c.linked(issue) - set(listed))
        if others:
            body += '<ul class="links">\n' + "".join(
                f"<li>{self.link_sentences(issue, other)}</li>\n" for other in others) + "</ul>\n"
        else:
            body += ("<p>None: Codex linked no other issue to this one, and "
                     + ("no fix tried between this issue and the others works for both" if c.compared(issue) else
                        "no shared fix recorded yet") + ".</p>\n")
        measured = c.measured_with(issue)
        if measured:
            body += ('<div class="measured"><p>Fixes tried on the other issue\'s tests:</p>\n'
                     + self.measured_rows(measured) + "</div>\n")
        return body

    def entry(self, issue):
        c = self.c
        entry, run = c.entries[issue], c.run(issue)
        state = c.states.get(issue)
        verdict = entry["triage"]["verdict"]
        body = (f'<h1>{e(self.label(issue))}</h1>\n<p><a href="{e(issue_url(issue))}">SymPy issue {issue}</a> on '
                f'GitHub{f" ({e(state)})" if state else ""}. Assessment: '
                f'<span class="label">{e(VERDICT_TEXT[verdict])}</span></p>\n')
        body += self.shared_section(issue)
        body += (f'<h2 id="assessment">Assessment</h2>\n<p>{e(VERDICT_TEXT[verdict].capitalize())}, Codex '
                 f'judged: {e(entry["triage"]["reason"])}</p>\n')
        checks = c.checks(issue)
        if entry["script"]:
            body += '<h2 id="tests">Tests</h2>\n'
            rows = [[e(name.split("/", 1)[1]), outcome(lines[-1]), e(lines[-1].get("detail", "")),
                     commit_link(lines[-1]["commit"]), day(lines[-1]["date"])] for name, lines in checks.items()]
            body += (table(["Test", "On SymPy master", "Detail", "Since commit", "Date"], rows) if rows else
                     "<p>Results pending.</p>\n")
        if entry["report"] is not None:
            body += f'<h2 id="report">Report</h2>\n<div class="report">\n{render_markdown(entry["report"])}\n</div>\n'
        if entry["cause"] is not None:
            where = entry["cause"]["cause_in"]
            modules = c.areas(issue)
            body += ('<h2 id="cause">Root cause</h2>\n<p>'
                     + ("In SymPy" if where == "sympy" else f"Outside SymPy, in <code>{e(where)}</code>")
                     + (f" (module: {e(', '.join(modules))})" if modules else "") + ".</p>\n")
        if entry["fixes"]:
            body += '<h2 id="fixes">Fixes</h2>\n'
            for name, text in entry["fixes"]:
                full = f"{issue}/{name}"
                body += f'<h3 id="fix-{e(name)}"><code>{e(name)}</code></h3>\n'
                description = fix_description(text)
                body += f'<p class="description">{e(description)}</p>\n' if description else ""
                for effect, verb in (("pass", "Makes these tests pass"),
                                     ("fail", "Makes these tests fail (they pass without it)"),
                                     ("changed", "These tests fail differently with this fix")):
                    lines = [m for m in c.fix_effects if m["with_fix"] == full and c.effect(m) == effect
                             and (m["check"].startswith(f"{issue}/") or effect != "pass"
                                  or m in c.shared_effects(fix_issue=issue))]
                    if lines:
                        items = ", ".join(
                            e(m["check"].split("/", 1)[1]) if m["check"].startswith(f"{issue}/") else
                            self.link(int(m["check"].split("/")[0]), f'issue {m["check"].split("/")[0]}: '
                                      f'{m["check"].split("/", 1)[1]}') for m in lines)
                        body += f"<p>{verb}: {items}.</p>\n"
                    elif effect == "pass":
                        body += ("<p>Makes no test pass.</p>\n" if checks else
                                 "<p>Which tests it makes pass: results pending.</p>\n")
                body += f"<details><summary>The patch</summary>\n<pre><code>{e(text)}</code></pre>\n</details>\n"
        prefix = f"{issue}/"
        log = [m for m in c.log if m["check"].startswith(prefix)]
        if log:
            body += '<h2 id="history">Test results over time</h2>\n'
            body += table(["Date", "SymPy commit", "When", "Test", "With fix", "Result", "Detail"], [
                [day(m["date"]), commit_link(m["commit"]),
                 e(WHEN[m["job"]]) + ("" if m["run"] == (run or {}).get("id") else " (an earlier analysis)"),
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
            body += ('<details class="produced"><summary>How this was produced</summary>\n<p>Codex, OpenAI\'s coding '
                     f"agent, analysed the issue in {len(steps)} step{'s' if len(steps) != 1 else ''} "
                     f"({'; '.join(steps)}). This analysis has {has}.{ran}</p>\n")
            body += table(None, [["Date", e(run["date"])], ["SymPy commit", commit_link(run["sympy_commit"])],
                                 ["Codex version", e(run["codex"])]])
            body += table(["Step", "Model", "Reasoning level", "Prompt version", "Time", "Tokens"], [
                [e(STEP_TEXT.get(step, step)), e(s["model"]), e(s["effort"]), e(s["prompt"]), duration(s["seconds"]),
                 tokens(s["tokens"])] for step, s in run["steps"].items()])
            body += f'<p class="muted">Record id: {e(run["id"])}</p>\n</details>\n'
        self.page(f"{issue}.html", f"{self.label(issue)} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap">\n{body}</main>\n')

    def about(self):
        body = (
            "<p>This site lists SymPy issues together with an analysis of each one. It is unofficial: it is not "
            "part of the SymPy project, and nobody reviews the analyses before they appear here. Only some of the "
            "listed issues have an analysis; the others appear because an analysis links to them.</p>\n"
            "<p>Each analysis is made by Codex, OpenAI's coding agent. First it decides whether the report describes "
            "a bug (the triage; its outcome is the assessment), and for a bug it writes tests that show it. Only for "
            "a confirmed bug does it go on: it looks for the root cause and lists other issues that it judges to be "
            "duplicates or to have the same or a related root cause, and then it writes fixes.</p>\n"
            "<p>Scripts run the tests on SymPy master, with and without each fix, and again when master changes. "
            "Each fix is also tried on the other issues' tests (the cross-check). A log records the first results "
            "and every later change of a result, not every run.</p>\n"
            "<p>\"Measured\" always means that a script ran the tests: for example, a \"same fix\" link means that "
            "a fix written for one issue makes some or all of the other issue's currently failing tests pass. "
            "\"Likely duplicate\" and \"related root cause\" are Codex's judgement and are not measured.</p>\n"
            "<p>Each issue's page ends with a collapsed section on how its analysis was produced: the steps that "
            "were run, the model and reasoning level of each, the Codex version, and the SymPy commit (the "
            "provenance).</p>\n"
            f'<p>The analyses, the tests, the fixes and the log of results are in the <a href="{REPO_URL}">'
            "repository</a>.</p>\n")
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
    Site(Catalogue(args.root, titles), args.out).build()
    print(f"site written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
