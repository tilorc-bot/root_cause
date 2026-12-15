#!/usr/bin/env python3
"""Build the static site of the catalogue from the entries and the two tables.

    python build_site.py --out DIR [--titles FILE] [--root DIR]

Everything on the site is derived at build time from entries/, runs.jsonl
and measurements.jsonl (and state.json for the last re-run). Pages:

  index.html          what this is, counts by verdict, when the log was last updated
  now-passing.html    checks that were BUG when published and are OK on master now
  cross-fixes.html    fixes that make another entry's check pass; the model's
                      same_cause_as claims and whether a measurement supports them
  issues.html         every entry, one section per verdict
  <issue>.html        one page per entry
  style.css

--titles is a JSON object mapping issue numbers to titles; without it (or
for issues it lacks) the pages have no titles. report.md is rendered with
the `markdown` package when it is installed (raw HTML in it is shown as
text, and only http(s) and mailto links are kept), else shown as plain
text. No JavaScript.

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import VERDICTS  # noqa: E402
from tables import KINDS, ROOT, current_runs, read_jsonl, read_state  # noqa: E402

ISSUE_URL = "https://github.com/sympy/sympy/issues/{}"
COMMIT_URL = "https://github.com/sympy/sympy/commit/{}"
SAFE_URL = re.compile(r"(https?://|mailto:)", re.IGNORECASE)
PAGES = (("index.html", "Catalogue"), ("now-passing.html", "Now passing on master"),
         ("cross-fixes.html", "Fixes that fix other issues"), ("issues.html", "All issues"))

CSS = """\
:root { color-scheme: light dark; --fg: #1d1f23; --bg: #fdfdfc; --muted: #5c6370; --line: #d8dadf;
  --code: #f1f2f4; --link: #1f5fbf; --ok: #1c6b34; --bug: #a8261c; }
@media (prefers-color-scheme: dark) {
  :root { --fg: #e3e5e8; --bg: #16181c; --muted: #9aa1ad; --line: #353a42; --code: #22262c;
    --link: #8ab4f8; --ok: #6fcf8a; --bug: #f28b82; }
}
* { box-sizing: border-box; }
body { margin: 0 auto; max-width: 62rem; padding: 0 1rem 3rem; font: 16px/1.5 system-ui, sans-serif;
  color: var(--fg); background: var(--bg); overflow-wrap: break-word; }
a { color: var(--link); }
nav { display: flex; flex-wrap: wrap; gap: .3rem 1.2rem; padding: .8rem 0; border-bottom: 1px solid var(--line); }
nav a { text-decoration: none; }
nav a[aria-current] { color: var(--fg); font-weight: 600; }
h1 { font-size: 1.6rem; line-height: 1.25; margin: 1.2rem 0 .6rem; }
h2 { font-size: 1.25rem; margin: 2rem 0 .5rem; padding-top: .3rem; border-top: 1px solid var(--line); }
h3 { font-size: 1.05rem; margin: 1.4rem 0 .4rem; }
h4, h5, h6 { font-size: 1rem; margin: 1rem 0 .3rem; }
code, pre { font: .88em/1.45 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background: var(--code); }
code { padding: 0 .2em; border-radius: 3px; }
pre { padding: .6rem .8rem; overflow-x: auto; border-radius: 4px; }
pre code { padding: 0; background: none; }
.table { overflow-x: auto; margin: .6rem 0 1rem; }
table { border-collapse: collapse; font-size: .92rem; }
th, td { text-align: left; vertical-align: top; padding: .3rem .6rem .3rem 0; border-bottom: 1px solid var(--line); }
th { font-weight: 600; }
.nowrap { white-space: nowrap; }
a:not([href]) { color: inherit; }
.description { white-space: pre-line; }
td.num, th.num { text-align: right; }
.muted, footer { color: var(--muted); }
.ok { color: var(--ok); font-weight: 600; }
.bug { color: var(--bug); font-weight: 600; }
.label { display: inline-block; font-size: .8rem; padding: 0 .4em; border: 1px solid var(--line); border-radius: 3px; }
details { margin: .4rem 0 1rem; }
summary { cursor: pointer; color: var(--link); }
.report { border-left: 3px solid var(--line); padding-left: 1rem; }
.notice { border: 1px solid var(--line); padding: .6rem .8rem; border-radius: 4px; }
@media (max-width: 40rem) { table { font-size: .85rem; } th, td { padding-right: .4rem; } }
footer { margin-top: 3rem; font-size: .85rem; border-top: 1px solid var(--line); padding-top: .6rem; }
"""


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


def table(headers, rows, num=()):
    """An HTML table in a horizontally scrolling box; `headers` None for a table without a header row."""
    head = "".join(f'<th{" class=num" if i in num else ""}>{h}</th>' for i, h in enumerate(headers or []))
    head = f"<thead><tr>{head}</tr></thead>\n" if headers else ""
    body = "".join("<tr>" + "".join(f'<td{" class=num" if i in num else ""}>{c}</td>' for i, c in enumerate(row))
                   + "</tr>\n" for row in rows)
    return f'<div class="table"><table>\n{head}<tbody>\n{body}</tbody></table></div>\n'


def render_markdown(text):
    """Render a model-written report: raw HTML is shown as text, unsafe links are dropped, headings start at h3."""
    try:
        import markdown
        from markdown.treeprocessors import Treeprocessor
    except ImportError:
        return f"<pre>{e(text)}</pre>"

    class Clean(Treeprocessor):
        def run(self, root):
            for el in root.iter():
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
        self.titles = {int(k): v for k, v in (titles or {}).items() if str(k).isdigit() and isinstance(v, str)}
        self.runs = read_jsonl(root / "runs.jsonl")
        self.log = read_jsonl(root / "measurements.jsonl")
        self.state = read_state(root)
        self.run_by_id = {r["id"]: r for r in self.runs}
        self.current = current_runs(self.runs)
        self.entries = {}
        folders = (root / "entries").iterdir() if (root / "entries").is_dir() else []
        for folder in sorted((p for p in folders if p.is_dir() and p.name.isdigit()), key=lambda p: int(p.name)):
            self.entries[int(folder.name)] = self.read_entry(folder)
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
            elif line["run"] in current and line["fix_run"] in current:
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


class Site:
    def __init__(self, catalogue, out):
        self.c, self.out = catalogue, Path(out)

    def title(self, issue):
        return self.c.titles.get(issue)

    def link(self, issue, text=None):
        """A link to the entry page when there is an entry, else to the SymPy issue."""
        href = f"{issue}.html" if issue in self.c.entries else issue_url(issue)
        return f'<a href="{e(href)}">{e(text or f"issue {issue}")}</a>'

    def write(self, name, heading, body, current=None):
        nav = "".join(f'<a href="{href}"{" aria-current=page" if href == current else ""}>{e(label)}</a>'
                      for href, label in PAGES)
        html = (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                f'<title>{e(heading)} - SymPy issue catalogue</title>\n<link rel="stylesheet" href="style.css">\n'
                f'</head>\n<body>\n<nav>{nav}</nav>\n<main>\n<h1>{e(heading)}</h1>\n{body}</main>\n'
                f'<footer>Unofficial. Written by an AI model and checked by scripts; not reviewed by a person. '
                f'Not part of the SymPy project.</footer>\n</body>\n</html>\n')
        (self.out / name).write_text(html, encoding="utf-8")

    def build(self):
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / "style.css").write_text(CSS, encoding="utf-8")
        self.index()
        self.now_passing()
        self.cross_fixes()
        self.issues()
        for issue in self.c.entries:
            self.entry(issue)

    def index(self):
        c = self.c
        counts = {v: sum(c.verdict(i) == v for i in c.entries) for v in VERDICTS}
        rows = [[f'<a href="issues.html#{v}">{e(v)}</a>', counts[v]] for v in VERDICTS if counts[v]]
        body = ("<p>This is an unofficial catalogue of triaged SymPy issues. For each issue, an AI model gives a "
                "verdict; for a confirmed bug it also writes a script of checks that shows the bug, a report on "
                "the cause, and fixes. The entries are written by the model and checked by scripts. No person "
                "reviews them: read a report as a model's account, and a check result as a measurement. The "
                "scripts are run again when SymPy's master branch changes, and each fix is tried on the other "
                "entries' checks. This catalogue is not part of the SymPy project.</p>\n")
        body += f"<h2>Entries by verdict</h2>\n<p>{len(c.entries)} entries.</p>\n"
        body += table(["Verdict", "Entries"], rows, num=(1,)) if rows else ""
        body += "<h2>Measurements</h2>\n"
        if c.log:
            last = c.log[-1]
            body += (f"<p>The log was last updated on {e(last['date'])}, with a measurement on SymPy commit "
                     f"{commit_link(last['commit'])}. It has {len(c.log):,} lines.")
            if c.state["rerun_commit"]:
                body += f" The scripts were last re-run on SymPy commit {commit_link(c.state['rerun_commit'])}."
            body += "</p>\n"
        else:
            body += "<p>The log has no measurements yet.</p>\n"
        body += "<h2>Pages</h2>\n<ul>\n" + "".join(
            f'<li><a href="{href}">{e(label)}</a></li>\n' for href, label in PAGES[1:]) + "</ul>\n"
        self.write("index.html", "SymPy issue catalogue", body, "index.html")

    def now_passing(self):
        c = self.c
        groups = []
        for issue in c.entries:
            lines = c.now_passing(issue)
            if lines:
                total = len(c.checks(issue))
                passing = total - len(c.failing(issue))
                groups.append((passing != total, issue, lines, passing, total))
        body = ("<p>Checks that printed BUG when their entry was published and print OK in their latest run on "
                "SymPy master, by issue, with the commit at which the change was first measured. Issues where "
                "every check now passes come first.</p>\n")
        if not groups:
            body += "<p>None yet.</p>\n"
        for partial, issue, lines, passing, total in sorted(groups):
            heading = f"Issue {issue}" + (f": {self.title(issue)}" if self.title(issue) else "")
            body += (f'<h3 id="i{issue}">{self.link(issue, heading)}</h3>\n<p>{passing} of {total} checks now '
                     f"pass{' (all)' if not partial else ''}. Verdict: {e(c.verdict(issue))}.</p>\n")
            body += table(["Check", "Passing since", "Date"],
                          [[e(line["check"].split("/", 1)[1]), commit_link(line["commit"]), day(line["date"])]
                           for line in lines])
        fixed = [i for i in c.entries if c.verdict(i) == "already-fixed"]
        body += ("<h2>Already fixed when triaged</h2>\n<p>Entries whose verdict is already-fixed: the issue "
                 "reports a failure that no longer happened on master when it was triaged.</p>\n")
        body += ("<ul>\n" + "".join(f"<li>{self.link(i, self.label(i))}</li>\n" for i in fixed) + "</ul>\n"
                 if fixed else "<p>None.</p>\n")
        self.write("now-passing.html", "Now passing on master", body, "now-passing.html")

    def label(self, issue):
        return f"Issue {issue}" + (f": {self.title(issue)}" if self.title(issue) else "")

    def cross_fixes(self):
        c = self.c
        body = ("<h2>Measured</h2>\n<p>Fixes that make a check of another entry go from BUG to OK, measured with "
                "the fix applied to SymPy master, on the commit shown.</p>\n")
        rows = []
        for line in sorted(c.effects(), key=lambda m: (m["with_fix"], m["check"])):
            fix_issue = int(line["with_fix"].split("/")[0])
            other = int(line["check"].split("/")[0])
            fix_name = line["with_fix"].split("/", 1)[1]
            rows.append([f'<a href="{fix_issue}.html#fix-{e(fix_name)}"><code>{e(line["with_fix"])}</code></a>',
                         self.link(other, f"issue {other}"), e(line["check"].split("/", 1)[1]),
                         commit_link(line["commit"])])
        body += table(["Fix", "Other issue", "Check made to pass", "SymPy commit"], rows) if rows else \
            "<p>None measured yet.</p>\n"
        body += ("<h2>Claimed by the model</h2>\n<p class=notice>The issues each entry's model says share its "
                 "cause (<code>same_cause_as</code>). This is the model's opinion, not a measurement. Each claim "
                 "is marked <em>supported</em> when a fix of one issue makes a check of the other pass (in either "
                 "direction).</p>\n")
        rows = []
        for issue, entry in c.entries.items():
            for claim in (entry["cause"] or {}).get("same_cause_as", []):
                other = claim["issue"]
                if other not in c.entries:
                    status = "the other issue has no entry"
                elif c.supported(issue, other):
                    status = '<span class="ok">supported</span> by a measurement'
                else:
                    status = "no measurement supports it; none contradicts it"
                rows.append([self.link(issue, f"issue {issue}"), self.link(other, f"issue {other}"),
                             e(claim["part"]), status])
        body += table(["Entry", "Same cause as", "Part", "Measurement"], rows) if rows else "<p>No claims.</p>\n"
        self.write("cross-fixes.html", "Fixes that fix other issues", body, "cross-fixes.html")

    def issues(self):
        c = self.c
        present = [v for v in VERDICTS if any(c.verdict(i) == v for i in c.entries)]
        body = "<p>Every entry, one section per verdict: " + ", ".join(
            f'<a href="#{v}">{e(v)}</a>' for v in present) + ".</p>\n" if present else "<p>No entries yet.</p>\n"
        for verdict in present:
            rows = []
            for issue in (i for i in c.entries if c.verdict(i) == verdict):
                run = c.run(issue)
                checks = c.checks(issue)
                rows.append([
                    f'<a href="{e(issue_url(issue))}">{issue}</a>',
                    f'<a href="{issue}.html">{e(self.title(issue) or "entry")}</a>',
                    e(c.symptom(issue)),
                    f"{len(c.failing(issue))} / {len(checks)}" if checks else "",
                    len(c.entries[issue]["fixes"]) or "",
                    day(run["date"]) if run else "",
                ])
            body += f'<h2 id="{verdict}">{e(verdict)} ({len(rows)})</h2>\n'
            body += table(["Issue", "Title", "Symptom", "Failing", "Fixes", "Triaged"], rows, num=(3, 4))
        self.write("issues.html", "All issues", body, "issues.html")

    def entry(self, issue):
        c = self.c
        entry, run = c.entries[issue], c.run(issue)
        heading = self.label(issue)
        body = (f'<p><a href="{e(issue_url(issue))}">SymPy issue {issue}</a> on GitHub. '
                f'Verdict: <span class="label">{e(entry["triage"]["verdict"])}</span></p>\n'
                f'<p>{e(entry["triage"]["reason"])}</p>\n')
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
            body += f'<h2 id="cause">Cause</h2>\n<p>The cause is in: <code>{e(cause["cause_in"])}</code></p>\n'
            if cause["same_cause_as"]:
                body += "<p>The model says these issues share the cause (its opinion, not a measurement):</p>\n<ul>\n"
                for claim in cause["same_cause_as"]:
                    other = claim["issue"]
                    mark = " (supported by a measurement)" if c.supported(issue, other) else ""
                    body += f"<li>{self.link(other, f'issue {other}')}: {e(claim['part'])}{e(mark)}</li>\n"
                body += "</ul>\n"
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
        self.write(f"{issue}.html", heading, body)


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
