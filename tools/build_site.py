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
  shared-causes.html  the shared-cause numbers, fixes measured to fix another
                      entry's check, pairs of entries that name each other,
                      issues named by more than one entry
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
OLD_PAGES = {
    "closable.html": ("Probably closable", "status:passing verdict:confirmed,already-fixed"),
    "now-passing.html": ("Now passing on master", "status:passing verdict:confirmed,already-fixed"),
    "fixes.html": ("Bugs with a fix", "fix:passes"),
    "issues.html": ("All issues", "is:all"),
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
        return '<span class="ok">OK</span>'
    return f'<span class="bug">BUG</span> {e(line["kind"])}'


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
                for attr in ("href", "src"):
                    if el.get(attr) is not None and not SAFE_URL.match(el.get(attr)):
                        del el.attrib[attr]

    md = markdown.Markdown(extensions=["fenced_code", "tables"])
    md.preprocessors.deregister("html_block")
    md.inlinePatterns.deregister("html")
    md.treeprocessors.register(Clean(md), "clean", 5)
    return md.convert(text)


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


class Catalogue:
    """The entries and both tables, with what the pages derive from them."""

    def __init__(self, root, titles=None):
        root = Path(root)
        self.titles, self.states = {}, {}
        for key, value in (titles or {}).items():
            if not str(key).isdigit():
                continue
            if isinstance(value, str):
                value = {"title": value}
            if isinstance(value, dict) and isinstance(value.get("title"), str):
                self.titles[int(key)] = value["title"]
            if isinstance(value, dict) and value.get("state") in ("open", "closed"):
                self.states[int(key)] = value["state"]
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
        self.claims, self.named_by = {}, {}
        for issue, entry in self.entries.items():
            # One claim per named issue: the parts of an issue named more than once are joined.
            parts = {}
            for claim in (entry["cause"] or {}).get("same_cause_as", []):
                parts.setdefault(claim["issue"], []).append(claim["part"])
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

    def supported(self, a, b):
        """Whether a fix of one of the two issues makes a check of the other pass."""
        return bool(self.effects(a, b) or self.effects(b, a))

    def one_line(self, issue):
        """One line on the entry: the start of the report for a confirmed bug, else of the reason."""
        entry = self.entries[issue]
        if entry["report"] and one_line_cause(entry["report"]):
            return one_line_cause(entry["report"])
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
        return self.effects(fix_issue=issue) + self.effects(check_issue=issue)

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
        fixes_others = sorted({int(m["check"].split("/")[0]) for m in self.effects(fix_issue=issue)})
        if fixes_others:
            parts.append("measured: fix makes checks of " + ", ".join(map(str, fixes_others)) + " pass")
        fixed_by = sorted({int(m["with_fix"].split("/")[0]) for m in self.effects(check_issue=issue)})
        if fixed_by:
            parts.append("measured: a fix of " + ", ".join(map(str, fixed_by)) + " makes checks pass")
        return "; ".join(parts)

    def fix_text(self, issue):
        state = self.fix_state(issue)
        if state is None:
            return "not measured yet" if self.verdict(issue) == "confirmed" else ""
        if state == "none":
            return "no fix"
        n, m, _ = self.best_fix(issue)
        return f"best fix passes {n} of {m}" if state == "partial" else f"fix passes {n} of {m}"

    def record(self, issue):
        """The row of the list for an entry, or for an issue that is only named by entries."""
        row = {"n": issue, "title": self.titles.get(issue, ""), "state": self.states.get(issue),
               "names": [[b, part, self.statuses(issue, b)] for b, part in self.claims.get(issue, [])],
               "named_by": [[a, part] for a, part in self.named_by.get(issue, [])],
               "shares": self.shares(issue), "shared_text": self.shared_text(issue)}
        if issue not in self.entries:
            return dict(row, entry=False, verdict=None, reason="", cause="", area=[], symptom=[], failing=None,
                        checks=None, status=None, fix=None, fix_text="", date=None, time=None, checknames=[])
        checks = self.checks(issue)
        failing = self.failing(issue)
        run = self.run(issue)
        return dict(row, entry=True, verdict=self.verdict(issue), reason=self.entries[issue]["triage"]["reason"],
                    cause=self.one_line(issue), area=self.areas(issue),
                    symptom=[k for k in KINDS if k in {m["kind"] for m in failing}],
                    failing=len(failing) if checks else None, checks=len(checks) or None,
                    status=("failing" if failing else "passing") if checks else None,
                    fix=self.fix_state(issue), fix_text=self.fix_text(issue),
                    date=run["date"] if run else None, time=run["id"].split("-", 1)[1] if run else None,
                    checknames=[c.split("/", 1)[1] for c in checks])

    def records(self):
        """Every entry, and every issue an entry names that has no entry, newest issue first."""
        return [self.record(i) for i in sorted(set(self.entries) | set(self.named_by), reverse=True)]

    def names(self, a, b):
        return any(other == b for other, _ in self.claims.get(a, []))

    def part(self, a, b):
        return next(part for other, part in self.claims[a] if other == b)

    def statuses(self, a, b):
        """The status of entry a's claim that issue b shares its cause."""
        out = ["measured"] if self.supported(a, b) else []
        if self.names(b, a):
            out.append("named back")
        elif b in self.entries:
            out.append("has an entry, not named back")
        else:
            out.append("not triaged")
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
            "mutual": len(self.mutual()),
            "several": len(self.named_by_several()),
        }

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

    def status(self, a, b):
        """The status of a's claim about b; "measured" links to the measurements."""
        return ", ".join('<a href="shared-causes.html#measured">measured</a>' if s == "measured" else e(s)
                         for s in self.c.statuses(a, b))

    def summary_table(self):
        n = self.c.summary()
        rows = [
            ["Confirmed bugs that name another issue as sharing their cause",
             f'<a href="index.html?q=shares:names">{n["naming"]}</a> of {n["confirmed"]}'],
            ["Links they name (each pair of entry and named issue once)",
             f'{n["links"]}, to <a href="index.html?q=shares:named-by">{n["issues"]} issues</a> '
             f'({n["untriaged"]} not triaged)'],
            ['<a href="#measured">Links confirmed by a measurement</a>', n["measured"]],
            ['<a href="#mutual">Pairs of entries that name each other</a>', n["mutual"]],
            ['<a href="#several">Issues named by more than one entry</a>', n["several"]],
        ]
        return table(None, rows, num=(1,))

    def measured_rows(self, lines):
        rows = []
        for line in sorted(lines, key=lambda m: (m["with_fix"], m["check"])):
            fix_issue, fix_name = line["with_fix"].split("/", 1)
            other = int(line["check"].split("/")[0])
            named = self.c.names(int(fix_issue), other) or self.c.names(other, int(fix_issue))
            rows.append([f'<a href="{fix_issue}.html#fix-{e(fix_name)}"><code>{e(line["with_fix"])}</code></a>',
                         self.link(other, f"issue {other}"), e(line["check"].split("/", 1)[1]),
                         commit_link(line["commit"]), "yes" if named else "no"])
        return table(["Fix", "Makes pass a check of", "Check", "SymPy commit", "Named by the model"], rows)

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
                f'<footer class="wrap">Unofficial. Written by an AI model and checked by scripts; not reviewed by a '
                f'person. Not part of the SymPy project. <a href="{REPO_URL}">Repository</a>.</footer>\n'
                f'</body>\n</html>\n')
        (self.out / name).write_text(html, encoding="utf-8")

    def small_header(self):
        return (f'<header class="top wrap"><div class="title-row"><a class="home" href="index.html">SymPy issue '
                f'catalogue</a><div class="links"><a href="shared-causes.html">Duplicates and shared causes</a>'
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
        for issue in self.c.entries:
            self.entry(issue)
        for name, (title, query) in OLD_PAGES.items():
            target = "shared-causes.html" if query is None else f"index.html?q={query.replace(' ', '+')}"
            label = "Duplicates and shared causes" if query is None else f"the list, searching {query}"
            self.static_page(name, title, f'<p>This page is now part of <a href="{e(target)}">{e(label)}</a>.</p>\n')

    def index(self):
        rows = self.c.records()
        # Characters the HTML parser would act on inside the script element are written as JSON escapes.
        data = json.dumps(rows, ensure_ascii=False, separators=(",", ":"))
        data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
        help_rows = [
            ("words", "number, title, reason, cause, check names, numbers of named issues"),
            ("-word", "leave out rows that contain the word"),
            ("verdict:confirmed,unclear", "a comma means or; different qualifiers combine with and"),
            ("-verdict:user-error", "a leading - excludes"),
            ("shares:measured|both|named|none", "measured link, named by both sides, any claim, none"),
            ("shares:names|named-by", "entries that name another issue; issues that an entry names"),
            ("fix:passes|partial|nothing|none", "a fix makes every failing check pass, some, none of them; "
             "or there is no fix"),
            ("area:integrals", "the SymPy subpackage the fixes change"),
            ("symptom:wrong-result|exception|timeout", "how the failing checks fail"),
            ("state:open|closed", "the issue's state on GitHub"),
            ("status:failing|passing", "the checks on SymPy master now"),
            ("names:31287", "entries that say issue 31287 shares their cause"),
            ("is:all", "also show not-a-bug-report and missing-feature"),
            ("sort:newest|triaged|shared|failing", "the order of the list"),
        ]
        header = (
            f'<header class="top wrap">\n<div class="title-row"><h1>SymPy issue catalogue</h1><div class="links">'
            f'<a href="shared-causes.html">Duplicates and shared causes</a><a href="{REPO_URL}">Repository</a>'
            f'</div></div>\n<p class="sub">Unofficial. SymPy issues triaged by an AI model and checked by scripts; '
            f'no person reviews the entries, and this is not part of the SymPy project. {self.measured_on()}</p>\n'
            '<div class="qrow jsonly"><input id="q" type="search" autocomplete="off" spellcheck="false" '
            'placeholder="Search issues, for example 31287 or verdict:confirmed shares:named" '
            'aria-label="Search issues">'
            '<span class="kbd" title="Press / to search">/</span></div>\n'
            '<details id="help" class="jsonly"><summary>Search syntax</summary><dl>'
            + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in help_rows)
            + "</dl><p class=muted>Keys: <span class=kbd>/</span> search, <span class=kbd>j</span> "
            "<span class=kbd>k</span> next and previous, <span class=kbd>Esc</span> close.</p></details>\n</header>\n")
        app = ('<main class="app wrap no-detail jsonly">\n<div class="resbar"><span id="count"></span>'
               '<span id="hiddenwrap"></span><span id="warn" role="status"></span>'
               '<button type="button" class="linkbtn" id="reset" data-reset="1" hidden>Clear the search</button>'
               '</div>\n'
               '<section class="box" aria-label="Issues"><div class="lhead"><div class="tabs" id="tabs"></div>'
               '<div class="fbtns" id="fbtns"></div></div><ul id="list"></ul></section>\n'
               '<aside class="box" id="detail" aria-label="Details" hidden></aside>\n</main>\n')
        default = [r for r in rows if r["verdict"] not in HIDDEN]
        static = ('<main class="page wrap nojs">\n<p>Issues newest first, without the not-a-bug-report and '
                  f"missing-feature entries ({len(rows) - len(default)} more). Searching and filtering need "
                  "JavaScript.</p>\n" + self.static_table(default) + "</main>\n")
        script = f'<script id="data" type="application/json">{data}</script>\n'
        self.page("index.html", "SymPy issue catalogue", header, app + static + script)

    def static_table(self, rows):
        out = []
        for r in rows:
            title = (f'<a href="{r["n"]}.html">{e(r["title"] or "entry")}</a>' if r["entry"]
                     else f'<span class="muted">{e(r["title"])} (not triaged)</span>')
            out.append([f'<a href="{e(issue_url(r["n"]))}">{r["n"]}</a>', title, e(r["verdict"] or ""),
                        e(", ".join(r["symptom"])), e(", ".join(r["area"])), e(r["shared_text"]), e(r["fix_text"]),
                        e(r["state"] or ""), day(r["date"]) if r["date"] else ""])
        return table(["Issue", "Title", "Verdict", "Symptom", "Area", "Shared cause", "Fix", "State", "Triaged"], out)

    def shared_causes(self):
        c = self.c
        body = ("<p>For each confirmed bug, the model names other issues that it says share its cause "
                "(<code>same_cause_as</code>). Those are its claims, not measurements. A link is measured when "
                "a fix written for one entry makes a failing check of another entry pass. Claims are not "
                "chained into groups: some named issues report several unrelated bugs. Every claim is on the "
                '<a href="index.html?q=shares:named,measured">list</a>, under Shares a cause.</p>\n')
        body += '<h2 id="summary">Summary</h2>\n' + self.summary_table()

        body += ('<h2 id="measured">Confirmed by measurement</h2>\n<p>Measured: a fix written for one issue, '
                 "applied to SymPy master, makes a failing check of another issue pass, on the commit shown.</p>\n")
        measured = c.effects()
        if measured:
            body += self.measured_rows(measured)
        else:
            waiting, total = c.waiting()
            body += (f"<p>The cross-check has not found any yet. {waiting} of {total} current runs are still "
                     "waiting to be cross-checked.</p>\n")

        body += ('<h2 id="mutual">Named by both sides</h2>\n<p>The model\'s claims, made twice: pairs of entries '
                 "where each says the other issue shares its cause. Each entry was written without seeing the "
                 "other (a run sees the issue tracker and the code, not earlier entries). Not measured unless "
                 "marked.</p>\n")
        pairs = c.mutual()
        for a, b in pairs:
            mark = ' <a href="#measured">measured</a>' if c.supported(a, b) else ""
            body += (f"<h3>{self.link(a, self.label(a))} and {self.link(b, self.label(b))}{mark}</h3>\n<ul>\n"
                     f"<li>{e(a)} names {e(b)}: {e(c.part(a, b))}</li>\n"
                     f"<li>{e(b)} names {e(a)}: {e(c.part(b, a))}</li>\n</ul>\n")
        body += "" if pairs else "<p>None.</p>\n"

        body += ('<h2 id="several">Issues named by more than one entry</h2>\n<p>The model\'s claims: issues '
                 "that two or more entries say share their cause. This suggests that those entries may share a "
                 "cause with each other; it is not measured, and an issue that reports several bugs may be named "
                 "for different ones.</p>\n")
        several = c.named_by_several()
        for issue, by in several:
            where = "has an entry" if issue in c.entries else "not triaged"
            body += f"<h3>{self.named_issue(issue)}, {e(where)}</h3>\n<ul>\n" + "".join(
                f"<li>named by {self.link(a, self.label(a))}: {e(part)}</li>\n" for a, part in by) + "</ul>\n"
        body += "" if several else "<p>None.</p>\n"
        self.static_page("shared-causes.html", "Duplicates and shared causes", body)

    def shared_section(self, issue):
        c = self.c
        body = '<h2 id="shared-cause">Shared cause</h2>\n'
        named = c.claims.get(issue, [])
        if named:
            body += "<p>This entry says these issues share its cause (the model's claims):</p>\n<ul>\n" + "".join(
                f'<li>{self.named_issue(b)}: {e(sentence(part))} <span class="label">{self.status(issue, b)}'
                f"</span></li>\n" for b, part in named) + "</ul>\n"
        else:
            body += "<p>This entry names no other issue.</p>\n"
        by = c.named_by.get(issue, [])
        if by:
            body += "<p>Entries that say this issue shares their cause:</p>\n<ul>\n" + "".join(
                f"<li>{self.link(a, self.label(a))}: {e(part)}"
                f"{' (named back)' if c.names(issue, a) else ''}</li>\n" for a, part in by) + "</ul>\n"
        measured = c.measured_with(issue)
        if measured:
            body += "<p>Measured: fixes that make a failing check of the other issue pass.</p>\n"
            body += self.measured_rows(measured)
        return body

    def entry(self, issue):
        c = self.c
        entry, run = c.entries[issue], c.run(issue)
        state = c.states.get(issue)
        body = (f'<h1>{e(self.label(issue))}</h1>\n<p><a href="{e(issue_url(issue))}">SymPy issue {issue}</a> on '
                f'GitHub{f" ({e(state)})" if state else ""}. Verdict: '
                f'<span class="label">{e(entry["triage"]["verdict"])}</span></p>\n')
        body += self.shared_section(issue)
        triage = entry["triage"]
        body += f'<h2 id="verdict">Verdict</h2>\n<p>{e(triage["verdict"])}: {e(triage["reason"])}</p>\n'
        checks = c.checks(issue)
        if entry["script"]:
            body += '<h2 id="checks">Checks</h2>\n'
            rows = [[e(name.split("/", 1)[1]), outcome(lines[-1]), e(lines[-1].get("detail", "")),
                     commit_link(lines[-1]["commit"]), day(lines[-1]["date"])] for name, lines in checks.items()]
            body += (table(["Check", "Now", "Detail", "Since commit", "Date"], rows) if rows else
                     "<p>No measurements yet.</p>\n")
        if entry["report"] is not None:
            body += f'<h2 id="report">Report</h2>\n<div class="report">\n{render_markdown(entry["report"])}\n</div>\n'
        if entry["cause"] is not None:
            cause = entry["cause"]
            areas = c.areas(issue)
            body += (f'<h2 id="cause">Cause</h2>\n<p>The cause is in: <code>{e(cause["cause_in"])}</code>'
                     + (f'. Area (from the fixes): {e(", ".join(areas))}' if areas else "") + ".</p>\n")
        if entry["fixes"]:
            body += '<h2 id="fixes">Fixes</h2>\n'
            for name, text in entry["fixes"]:
                full = f"{issue}/{name}"
                body += f'<h3 id="fix-{e(name)}"><code>{e(name)}</code></h3>\n'
                description = fix_description(text)
                body += f'<p class="description">{e(description)}</p>\n' if description else ""
                for effect, verb in (("pass", "Makes pass"), ("fail", "Makes fail (OK without it)"),
                                     ("changed", "Fails differently with this fix")):
                    lines = [m for m in c.fix_effects if m["with_fix"] == full and c.effect(m) == effect]
                    if lines:
                        items = ", ".join(
                            e(m["check"].split("/", 1)[1]) if m["check"].startswith(f"{issue}/") else
                            f'{self.link(int(m["check"].split("/")[0]), m["check"])}' for m in lines)
                        body += f"<p>{verb}: {items}.</p>\n"
                    elif effect == "pass":
                        body += "<p>Makes pass: no check measured.</p>\n"
                body += f"<details><summary>The diff</summary>\n<pre><code>{e(text)}</code></pre>\n</details>\n"
        if run:
            body += '<h2 id="provenance">Provenance</h2>\n'
            body += table(None, [
                ["Run", f"<code>{e(run['id'])}</code>"], ["Date", e(run["date"])],
                ["SymPy commit", commit_link(run["sympy_commit"])], ["Codex", e(run["codex"])]])
            body += table(["Step", "Model", "Effort", "Prompt", "Time", "Tokens"], [
                [e(step), e(s["model"]), e(s["effort"]), e(s["prompt"]), duration(s["seconds"]), tokens(s["tokens"])]
                for step, s in run["steps"].items()])
        prefix = f"{issue}/"
        log = [m for m in c.log if m["check"].startswith(prefix)]
        if log:
            body += '<h2 id="history">History</h2>\n<p>Every line of the log for this issue\'s checks.</p>\n'
            body += table(["Date", "SymPy commit", "Job", "Check", "With fix", "Result", "Detail"], [
                [day(m["date"]), commit_link(m["commit"]),
                 e(m["job"]) + ("" if m["run"] == (run or {}).get("id") else " (earlier entry)"),
                 e(m["check"].split("/", 1)[1]), e(m.get("with_fix", "")), outcome(m), e(m.get("detail", ""))]
                for m in log])
        self.page(f"{issue}.html", f"{self.label(issue)} - SymPy issue catalogue", self.small_header(),
                  f'<main class="page wrap">\n{body}</main>\n')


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
