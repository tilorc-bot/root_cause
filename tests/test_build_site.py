import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest
from catalogue import build, run_id, run_line
from conftest import FIXTURES, TOOLS

import build_site
from build_site import Catalogue, Site, fix_areas, one_line_cause, render_markdown
from fetch_titles import issues

PAGES = ["index.html", "shared-causes.html", "closable.html", "fixes.html", "issues.html", "now-passing.html",
         "cross-fixes.html", "101.html", "102.html", "103.html", "105.html", "108.html", "109.html", "120.html"]
TITLES = {"102": {"title": "add and mul give wrong results", "state": "open"}, "120": "add(1, 1) <b>is</b> 0",
          "99999": {"title": "zero case", "state": "closed"}}
VOID = {"meta", "link", "br", "hr", "img", "input"}


class Page(HTMLParser):
    """Collects links and ids, and checks that every element is closed in order."""

    def __init__(self, text):
        super().__init__()
        self.links, self.ids, self.stack, self.problems, self.tags = [], set(), [], [], []
        self.feed(text)
        self.close()
        if self.stack:
            self.problems.append(f"unclosed: {self.stack}")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if attrs.get(key) is not None:
                self.links.append(attrs[key])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            self.problems.append(f"unexpected </{tag}>")


@pytest.fixture(scope="module")
def site(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("site")
    root, _, c1, c2 = build(tmp)
    out = tmp / "site"
    Site(Catalogue(root), out).build()
    titled = tmp / "titled"
    Site(Catalogue(root, TITLES), titled).build()
    return root, out, titled, c1, c2


def read(out, name):
    return (out / name).read_text(encoding="utf-8")


def text(html):
    return " ".join(re.sub(r"<[^>]+>", " ", html).split())


def data(out):
    """The rows embedded in index.html."""
    raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', read(out, "index.html"), re.S)
    return {r["n"]: r for r in json.loads(raw.group(1).replace("<\\/", "</"))}


def test_every_page_builds_and_parses(site):
    _, out, titled, _, _ = site
    for folder in (out, titled):
        assert sorted(p.name for p in folder.iterdir()) == sorted(PAGES + ["style.css", "app.js"])
        for name in PAGES:
            page = Page(read(folder, name))
            assert page.problems == [], name
            scripts = [attrs for tag, attrs in page.tags if tag == "script"]
            # Only the list has scripts: app.js and its data.
            assert scripts == ([{"src": "app.js"}, {"id": "data", "type": "application/json"}]
                               if name == "index.html" else []), name


def test_internal_links_resolve(site):
    _, out, _, _, _ = site
    pages = {name: Page(read(out, name)) for name in PAGES}
    for name, page in pages.items():
        for link in page.links:
            if re.match(r"https://github\.com/(sympy/sympy/(issues/\d+|commit/[0-9a-f]{40})|tilorc-bot/root_cause)\Z",
                        link):
                continue
            assert not re.match(r"[a-z]+:", link), (name, link)
            target, _, fragment = link.partition("#")
            target = target.split("?")[0] or name
            assert (out / target).is_file(), (name, link)
            if fragment:
                assert fragment in pages[target].ids, (name, link)


def test_raw_html_in_a_report_is_neutralised(site):
    _, out, _, _, _ = site
    html = read(out, "120.html")
    tags = Page(html).tags
    assert not [t for t, _ in tags if t in ("script", "img", "iframe", "style")]
    assert not [a for _, attrs in tags for a in attrs if a.startswith("on")]
    assert "&lt;script&gt;alert" in html and "&lt;img src=x" in html and "javascript:" not in html
    assert '<a href="https://github.com/sympy/sympy/issues/102">issue 102</a>' in html
    assert "<em>emphasis</em>" in html or "*emphasis*" in html
    # The report's headings come below the page's own.
    assert "<h1>" not in html.split('id="report"')[1]


def test_markdown_rendering_and_fallback(monkeypatch):
    pytest.importorskip("markdown")
    html = render_markdown("# Top\n\n<div onclick=x>hi</div> [a](JavaScript:x) [b](https://x.org) ![i](data:x)")
    assert html.startswith("<h3>Top</h3>") and "<div" not in html and 'href="https://x.org"' in html
    assert "JavaScript" not in html and "data:" not in html
    monkeypatch.setitem(sys.modules, "markdown", None)
    assert render_markdown("<b>x</b>") == "<pre>&lt;b&gt;x&lt;/b&gt;</pre>"


def test_titles_are_optional_and_escaped(site):
    _, out, titled, _, _ = site
    assert "<h1>Issue 102</h1>" in read(out, "102.html")
    assert "<h1>Issue 102: add and mul give wrong results</h1>" in read(titled, "102.html")
    assert "add(1, 1) &lt;b&gt;is&lt;/b&gt; 0" in read(titled, "index.html")  # the table without JavaScript
    assert data(titled)[120]["title"] == "add(1, 1) <b>is</b> 0" and data(out)[120]["title"] == ""
    assert data(titled)[102]["state"] == "open" and data(titled)[99999]["state"] == "closed"
    assert data(titled)[120]["state"] is None and data(out)[102]["state"] is None
    assert "Issue 99999: zero case (closed)" in text(read(titled, "shared-causes.html"))
    assert "(closed)" not in read(out, "shared-causes.html")


def test_rows_of_the_list(site):
    _, out, _, c1, _ = site
    rows = data(out)
    assert list(rows) == [99999, 120, 109, 108, 105, 103, 102, 101]  # newest issue first
    r = rows[120]
    assert {k: v for k, v in r.items() if k not in ("reason", "time")} == {
        "n": 120, "entry": True, "title": "", "state": None, "verdict": "confirmed",
        "cause": "add in sympy/adding.py subtracts its second argument instead of adding it.",
        "area": ["sympy"], "symptom": ["wrong-result"], "failing": 1, "checks": 1, "status": "failing",
        "fix": "passes", "fix_text": "fix passes 1 of 1", "date": "2026-12-15", "checknames": ["add 1 1"],
        "names": [[102, "add 2 3", ["measured", "named back"]], [99999, "an issue with no entry", ["not triaged"]]],
        "named_by": [[102, "add(1, 1)"]], "shares": ["measured", "both", "names", "named-by", "named"],
        "shared_text": "names 2 issues, 1 named back; measured: fix makes checks of 102 pass; "
                       "measured: a fix of 102 makes checks pass"}
    assert r["reason"].startswith("add(1, 1) gives 0") and r["time"] == "20261215-120000"
    r = rows[102]
    assert r["names"] == [[109, "mul with a zero argument", ["measured", "has an entry, not named back"]],
                          [120, "add(1, 1)", ["measured", "named back"]]]
    assert (r["failing"], r["checks"], r["status"], r["fix"], r["fix_text"]) == (
        1, 4, "failing", "passes", "fix passes 3 of 3")
    assert r["shared_text"] == ("names 2 issues, 1 named back; measured: fix makes checks of 109, 120 pass; "
                                "measured: a fix of 120 makes checks pass")
    r = rows[109]  # passes on master since mul was fixed; the cause is outside SymPy, so no fix
    assert (r["status"], r["failing"], r["fix"], r["fix_text"], r["area"], r["symptom"]) == (
        "passing", 0, "none", "no fix", [], [])
    assert r["shares"] == ["measured", "names", "named-by", "named"]
    assert r["shared_text"] == "names 1 issue; named by 102; measured: a fix of 102 makes checks pass"
    r = rows[99999]  # named by two entries, with no entry of its own
    assert {k: r[k] for k in ("entry", "verdict", "named_by", "shares", "shared_text", "status", "fix")} == {
        "entry": False, "verdict": None, "named_by": [[109, "the zero case"], [120, "an issue with no entry"]],
        "shares": ["named-by", "named"], "shared_text": "named by 109, 120", "status": None, "fix": None}
    assert (rows[103]["verdict"], rows[103]["status"], rows[103]["fix"], rows[103]["shares"]) == (
        "already-fixed", "passing", None, ["none"])
    assert (rows[101]["verdict"], rows[101]["checks"], rows[101]["status"]) == ("not-a-bug-report", None, None)
    assert rows[101]["cause"] == "a test entry with verdict not-a-bug-report"
    assert rows[108]["verdict"] == "unclear" and rows[105]["verdict"] == "user-error"


def test_the_list_without_javascript(site):
    _, out, _, _, c2 = site
    html = read(out, "index.html")
    page = text(html.split('<main class="page wrap nojs">')[1].split("</main>")[0])
    assert "without the not-a-bug-report and missing-feature entries (1 more)" in page
    numbers = [int(n) for n in re.findall(r'<tr><td><a href="https://github.com/sympy/sympy/issues/\d+">(\d+)</a>',
                                          html)]
    assert numbers == [99999, 120, 109, 108, 105, 103, 102]
    assert "99999 (not triaged) named by 109, 120" in page
    assert ("120 entry confirmed wrong-result sympy names 2 issues, 1 named back; measured: fix makes checks of "
            "102 pass; measured: a fix of 120") not in page
    assert "120 entry confirmed wrong-result sympy names 2 issues, 1 named back" in page
    assert "fix passes 1 of 1 2026-12-15" in page
    assert '<a href="120.html">entry</a>' in html
    header = text(html.split("</header>")[0])
    assert "Unofficial. SymPy issues triaged by an AI model and checked by scripts; no person reviews" in header
    assert f"Measured on SymPy master {c2[:10]} , 2026-12-16." in header
    assert 'href="https://github.com/tilorc-bot/root_cause"' in html.split("</header>")[0]
    assert "is:all" in header and "names:31287" in header  # the search syntax


SUMMARY = ("Confirmed bugs that name another issue as sharing their cause 3 of 3 "
           "Links they name (each pair of entry and named issue once) 5, to 4 issues (1 not triaged) "
           "Links confirmed by a measurement 3 "
           "Pairs of entries that name each other 1 Issues named by more than one entry 1")


def test_shared_causes(site):
    _, out, _, c1, _ = site
    html = read(out, "shared-causes.html")
    page = text(html)
    summary, measured, mutual, several = (text(part) for part in html.split("<h2")[1:])
    assert summary.startswith('id="summary">Summary') and SUMMARY in summary
    assert '<a href="index.html?q=shares:names">3</a> of 3' in html
    assert '<a href="index.html?q=shares:named-by">4 issues</a>' in html
    assert measured.startswith('id="measured">Confirmed by measurement')
    assert mutual.startswith('id="mutual">Named by both sides')
    assert several.startswith('id="several">Issues named by more than one entry')
    for row in ["102/add.diff issue 120 add 1 1", "102/combined.diff issue 109 mul 0 3",
                "102/mul.diff issue 109 mul 0 3", "120/add-sign.diff issue 102 add 2 3"]:
        assert f"{row} {c1[:10]} yes" in measured
    assert "102/add.diff issue 102" not in measured  # a fix of the same entry is not listed here
    assert "written without seeing the other" in mutual
    assert "Issue 102 and Issue 120 measured 102 names 120: add(1, 1) 120 names 102: add 2 3" in mutual
    assert "it is not measured" in several
    assert ("Issue 99999 , not triaged named by Issue 109 : the zero case named by Issue 120 : an issue with no "
            "entry") in several
    assert "duplicate of" not in page


def test_nothing_measured_yet(tmp_path):
    root = tmp_path / "cat"
    for issue in (102, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    (root / "runs.jsonl").write_text("".join(json.dumps(run_line(i, "c" * 40)) + "\n" for i in (102, 120)))
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [run_id(102)], "rerun_commit": None}))
    Site(Catalogue(root), tmp_path / "site").build()
    page = text(read(tmp_path / "site", "shared-causes.html"))
    assert "The cross-check has not found any yet. 1 of 2 current runs are still waiting to be cross-checked." in page
    assert "Links confirmed by a measurement 0" in page
    assert data(tmp_path / "site")[120]["names"][0] == [102, "add 2 3", ["named back"]]


def test_old_pages_link_to_the_list(site):
    _, out, _, _, _ = site
    assert 'href="index.html?q=status:passing+verdict:confirmed,already-fixed"' in read(out, "closable.html")
    assert 'href="index.html?q=status:passing+verdict:confirmed,already-fixed"' in read(out, "now-passing.html")
    assert 'href="index.html?q=fix:passes"' in read(out, "fixes.html")
    assert 'href="index.html?q=is:all"' in read(out, "issues.html")
    assert 'href="shared-causes.html"' in read(out, "cross-fixes.html")


def test_entry_page(site):
    _, out, _, c1, c2 = site
    html = read(out, "102.html")
    page = text(html)
    assert "<h1>Issue 102</h1>\n<p><a" in html
    sections = re.findall(r'<h2 id="([a-z-]+)">', html)
    assert sections == ["shared-cause", "verdict", "checks", "report", "cause", "fixes", "provenance", "history"]
    shared = page.split("Shared cause")[1].split("Verdict confirmed")[0]
    assert "This entry says these issues share its cause (the model's claims): Issue 109 : mul with a zero " \
        "argument. measured , has an entry, not named back Issue 120 : add(1, 1). measured , named back" in shared
    assert "Entries that say this issue shares their cause: Issue 120 : add 2 3 (named back)" in shared
    assert f"120/add-sign.diff issue 102 add 2 3 {c1[:10]} yes" in shared
    assert f"102/mul.diff issue 109 mul 0 3 {c1[:10]} yes" in shared
    assert "Verdict confirmed: add subtracts and mul adds; 3 of 4 checks fail" in page
    assert f"add 2 3 BUG wrong-result gave -1, expected 5 {c1[:10]}" in page
    assert f"mul 0 3 OK {c2[:10]}" in page
    assert "The cause is in: sympy . Area (from the fixes): sympy." in page
    assert "Make mul multiply. mul added its arguments" in page  # the description of mul.diff
    assert "Makes pass: add 2 3, 120/add 1 1 ." in page
    assert "Makes pass: mul 2 3, mul 0 3, 109/mul 0 3 ." in page
    assert html.count("<details>") == 3 and "-    return a - b" in html
    assert ("triage gpt-test high triage-v1 4 min 39 s input 10,000 (of which cached 8,000), "
            "output 2,345 (of which reasoning 1,000)") in page
    assert "cause gpt-test high cause-v1 not recorded not recorded" in page
    assert f"2026-12-16 {c2[:10]} rerun mul 2 3 OK" in page
    assert "Checks" not in text(read(out, "101.html"))
    assert "Shared cause This entry names no other issue. Verdict" in text(read(out, "103.html"))
    assert "Entries that say this issue shares their cause: Issue 102 : mul with a zero argument" in \
        text(read(out, "109.html"))


def test_fix_states(tmp_path):
    """A fix makes every failing check pass, some of them (the best fix counts), or there is no fix."""
    root = tmp_path / "cat"
    for issue in (102, 109, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    c = "c" * 40
    (root / "runs.jsonl").write_text("".join(json.dumps(run_line(i, c)) + "\n" for i in (102, 109, 120)))
    base = {"commit": c, "date": "2026-12-15", "job": "check"}

    def bug(check, run, **fix):
        return dict(base, check=check, run=run, **fix, result="bug", kind="wrong-result", detail="x")

    def ok(check, run, **fix):
        return dict(base, check=check, run=run, **fix, result="ok")

    r102, r109, r120 = run_id(102), run_id(109), run_id(120)
    log = [bug("102/add 2 3", r102), bug("102/mul 2 3", r102), ok("102/add 0 0", r102),
           ok("102/add 2 3", r102, with_fix="102/add.diff", fix_run=r102),
           ok("102/add 2 3", r102, with_fix="102/combined.diff", fix_run=r102),
           ok("102/mul 2 3", r102, with_fix="102/mul.diff", fix_run=r102),
           bug("109/mul 0 3", r109), bug("120/add 1 1", r120),
           ok("120/add 1 1", r120, with_fix="120/add-sign.diff", fix_run=r120)]
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log))
    c = Catalogue(root)
    assert (c.fix_state(120), c.fix_state(102), c.fix_state(109)) == ("passes", "partial", "none")
    assert c.best_fix(102) == (1, 2, "combined.diff")  # a tie between add.diff and combined.diff
    assert c.fix_text(102) == "best fix passes 1 of 2" and c.fix_text(109) == "no fix"
    # A fix that makes none of the failing checks pass; and an entry whose lines have not arrived yet.
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log[6:8]))
    c = Catalogue(root)
    assert (c.fix_state(120), c.fix_text(120)) == ("nothing", "fix passes 0 of 1")
    assert (c.fix_state(102), c.fix_text(102)) == (None, "not measured yet")
    assert c.record(102)["fix"] is None


def test_empty_catalogue_and_command_line(tmp_path):
    root = tmp_path / "empty"
    (root / "entries").mkdir(parents=True)
    out = tmp_path / "out"
    titles = tmp_path / "titles.json"
    titles.write_text("not json")
    tool = [sys.executable, str(TOOLS / "build_site.py"), "--root", str(root), "--out", str(out)]
    run = subprocess.run([*tool, "--titles", str(titles)], capture_output=True, text=True)
    assert run.returncode == 0 and "building without titles" in run.stderr
    assert "No measurements yet." in read(out, "index.html")
    assert '<script id="data" type="application/json">[]</script>' in read(out, "index.html")
    titles.write_text(json.dumps(["not", "a", "map"]))
    assert subprocess.run([*tool, "--titles", str(titles)], capture_output=True).returncode == 0
    assert subprocess.run([*tool[:2], "--help"], capture_output=True).returncode == 0


def test_repository_site_builds(tmp_path):
    Site(Catalogue(Path(build_site.ROOT)), tmp_path / "site").build()
    assert (tmp_path / "site" / "index.html").is_file()


def test_what_a_fix_does_to_other_checks(tmp_path):
    """A with-fix BUG line is "makes fail" only when the check passed without the fix."""
    root = tmp_path / "cat"
    for issue in (102, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    c = "c" * 40
    (root / "runs.jsonl").write_text("".join(json.dumps(run_line(i, c)) + "\n" for i in (102, 120)))
    base = {"commit": c, "date": "2026-12-16", "job": "cross-check", "run": run_id(102)}
    fix = {"with_fix": "120/add-sign.diff", "fix_run": run_id(120)}
    log = [dict(base, check="102/add 2 3", result="bug", kind="wrong-result", detail="gave -1"),
           dict(base, check="102/add 0 0", result="ok"),
           dict(base, check="102/mul 2 3", result="bug", kind="wrong-result", detail="gave 5"),
           dict(base, check="102/add 2 3", **fix, result="bug", kind="exception", detail="E"),
           dict(base, check="102/add 0 0", **fix, result="bug", kind="wrong-result", detail="gave 7"),
           dict(base, check="102/mul 2 3", **fix, result="ok")]
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log))
    Site(Catalogue(root), tmp_path / "site").build()
    page = text(read(tmp_path / "site", "120.html"))
    assert "Makes pass: 102/mul 2 3 ." in page
    assert "Makes fail (OK without it): 102/add 0 0 ." in page
    assert "Fails differently with this fix: 102/add 2 3 ." in page


def test_a_time_out_with_a_fix_is_not_its_effect(tmp_path):
    """Even when the log has them, with-fix lines of kind timeout are not shown as what a fix does."""
    root = tmp_path / "cat"
    for issue in (102, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    c = "c" * 40
    (root / "runs.jsonl").write_text("".join(json.dumps(run_line(i, c)) + "\n" for i in (102, 120)))
    base = {"commit": c, "date": "2026-12-16", "job": "cross-check", "run": run_id(102)}
    fix = {"with_fix": "120/add-sign.diff", "fix_run": run_id(120)}
    log = [dict(base, check="102/add 2 3", result="bug", kind="wrong-result", detail="gave -1"),
           dict(base, check="102/add 0 0", result="ok"),
           dict(base, check="102/mul 2 3", result="bug", kind="wrong-result", detail="gave 5"),
           dict(base, check="102/mul 2 3", **fix, result="ok"),  # measured earlier, then a time-out
           dict(base, check="102/add 2 3", **fix, result="bug", kind="timeout", detail="time limit"),
           dict(base, check="102/add 0 0", **fix, result="bug", kind="timeout", detail="time limit"),
           dict(base, check="102/mul 2 3", **fix, result="bug", kind="timeout", detail="time limit")]
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log))
    catalogue = Catalogue(root)
    Site(catalogue, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "120.html"))
    assert "Makes fail" not in page and "Fails differently" not in page
    assert "Makes pass: 102/mul 2 3 ." in page  # the last line that is not a time-out
    assert [m.get("kind") for m in catalogue.fix_effects] == [None]


def test_area_and_one_line_cause():
    diff = ("diff --git a/sympy/integrals/meijerint.py b/sympy/integrals/meijerint.py\n"
            "--- a/sympy/integrals/meijerint.py\n+++ b/sympy/integrals/meijerint.py\n"
            "--- a/sympy/core/expr.py\n+++ b/sympy/core/expr.py\n"
            "--- /dev/null\n+++ b/sympy/core/tests/test_expr.py\n--- a/doc/src/x.rst\n+++ b/doc/src/x.rst\n"
            "--- a/sympy/__init__.py\n+++ b/sympy/__init__.py\n")
    assert fix_areas(diff) == {"integrals", "core", "sympy"}  # two packages, and a file directly in sympy/
    assert fix_areas("--- a/sympy/solvers/tests/test_solvers.py\n+++ b/sympy/solvers/tests/test_solvers.py\n") \
        == set()  # only tests
    report = ("# 1: title\n\n> A note.\n\n## What is wrong\n\n```python\nx = 1\n```\n\n"
              "`Expr._eval_interval` in **sympy/core/expr.py** misses a [pole](https://x.org) inside\n"
              "*erf(1/x)*. It checks the denominator only. Then a third sentence.\n\nSecond paragraph.\n")
    assert one_line_cause(report) == ("Expr._eval_interval in sympy/core/expr.py misses a pole inside erf(1/x). "
                                      "It checks the denominator only.")
    long = "word " * 100
    assert one_line_cause(long) == ("word " * 39).strip() + "..." and len(one_line_cause(long)) <= 200
    assert one_line_cause("A list follows:\n\n- one\n") == "A list follows."


def test_fetch_titles_asks_for_entries_and_named_issues(tmp_path):
    root = tmp_path / "cat"
    for issue in (101, 102, 109, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    assert issues(root) == [101, 102, 109, 120, 99999]


def test_untrusted_text_in_the_embedded_data(tmp_path):
    root = tmp_path / "cat"
    shutil.copytree(FIXTURES / "120", root / "entries" / "120")
    (root / "runs.jsonl").write_text(json.dumps(run_line(120, "c" * 40)) + "\n")
    title = "Document the syntax <!-- <script> in code </script> & examples"
    Site(Catalogue(root, {"120": title, "102": "a > b"}), tmp_path / "site").build()
    html = read(tmp_path / "site", "index.html")
    raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1)
    assert "<" not in raw and ">" not in raw and "&" not in raw
    rows = {r["n"]: r for r in json.loads(raw)}
    assert rows[120]["title"] == title and rows[102]["title"] == "a > b"


def test_an_issue_named_twice_is_one_claim(tmp_path):
    root = tmp_path / "cat"
    for issue in (102, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    (root / "entries" / "120" / "cause.json").write_text(json.dumps({"cause_in": "sympy", "same_cause_as": [
        {"issue": 102, "part": "add 2 3"}, {"issue": 99999, "part": "x"}, {"issue": 102, "part": "add 0 0"}]}))
    (root / "runs.jsonl").write_text("".join(json.dumps(run_line(i, "c" * 40)) + "\n" for i in (102, 120)))
    c = Catalogue(root)
    assert c.claims[120] == [(102, "add 2 3; add 0 0"), (99999, "x")]
    assert c.summary()["links"] == 4 and c.shared_text(120) == "names 2 issues, 1 named back"
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "shared-causes.html"))
    assert "120 names 102: add 2 3; add 0 0" in page


def test_report_images_and_inline_code():
    pytest.importorskip("markdown")
    html = render_markdown("See ![a plot](https://example.org/x.png) and [a link](https://example.org).")
    assert "<img" not in html and "example.org/x.png" not in html and "[image: a plot]" in html
    assert '<a href="https://example.org">a link</a>' in html
    assert one_line_cause("`Range.__getitem__` in **range.py** misses __this__.") == \
        "Range.__getitem__ in range.py misses this."
    assert ".report table { display: block; overflow-x: auto; max-width: 100%; }" in \
        (TOOLS / "site" / "style.css").read_text()
