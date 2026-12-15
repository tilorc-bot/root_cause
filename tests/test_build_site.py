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
from build_site import Catalogue, Site, render_markdown

PAGES = ["index.html", "now-passing.html", "cross-fixes.html", "issues.html",
         "101.html", "102.html", "103.html", "109.html", "120.html"]
VOID = {"meta", "link", "br", "hr", "img", "input"}
TITLES = {"102": "add and mul give wrong results", "120": "add(1, 1) <b>is</b> 0"}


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


def test_every_page_builds_and_parses(site):
    _, out, titled, _, _ = site
    for folder in (out, titled):
        assert sorted(p.name for p in folder.iterdir()) == sorted(PAGES + ["style.css"])
        for name in PAGES:
            page = Page(read(folder, name))
            assert page.problems == [], name
            assert "<script" not in read(folder, name)  # no JavaScript anywhere


def test_internal_links_resolve(site):
    _, out, _, _, _ = site
    pages = {name: Page(read(out, name)) for name in PAGES}
    for name, page in pages.items():
        for link in page.links:
            if re.match(r"https://github\.com/sympy/sympy/(issues/\d+|commit/[0-9a-f]{40})\Z", link):
                continue
            assert not re.match(r"[a-z]+:", link), (name, link)
            target, _, fragment = link.partition("#")
            target = target or name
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
    assert "add(1, 1) &lt;b&gt;is&lt;/b&gt; 0" in read(titled, "issues.html")


def test_front_page(site):
    _, out, _, _, c2 = site
    page = text(read(out, "index.html"))
    assert "written by the model and checked by scripts. No person reviews them" in page
    assert "not part of the SymPy project" in page
    assert "confirmed 3" in page and "already-fixed 1" in page and "not-a-bug-report 1" in page
    assert f"last updated on 2026-12-16, with a measurement on SymPy commit {c2[:10]}" in page
    assert f"last re-run on SymPy commit {c2[:10]}" in page


def test_now_passing(site):
    _, out, _, _, c2 = site
    page = text(read(out, "now-passing.html"))
    # 109 passes completely, so it comes before 102 (2 of 4).
    assert page.index("Issue 109") < page.index("Issue 102") < page.index("Already fixed when triaged")
    # 102: add 2 3 still fails; mul 2 3 and mul 0 3 changed to OK, and add 0 0 always passed.
    assert "1 of 1 checks now pass (all)" in page and "3 of 4 checks now pass." in page
    assert f"mul 2 3 {c2[:10]} 2026-12-16" in page and "add 2 3" not in page
    assert "Issue 103" in page.split("Already fixed when triaged")[1]


def test_cross_fixes(site):
    _, out, _, c1, _ = site
    page = text(read(out, "cross-fixes.html"))
    measured, claimed = page.split("Claimed by the model")
    for row in ["102/add.diff issue 120 add 1 1", "102/combined.diff issue 109 mul 0 3",
                "102/mul.diff issue 109 mul 0 3", "120/add-sign.diff issue 102 add 2 3"]:
        assert f"{row} {c1[:10]}" in measured
    assert "102/add.diff issue 102" not in measured  # a fix of the same entry is not listed here
    assert "model's opinion" in claimed
    assert "issue 102 issue 109 mul with a zero argument supported by a measurement" in claimed
    assert "issue 120 issue 102 add 2 3 supported by a measurement" in claimed
    assert "issue 120 issue 99999 an issue with no entry the other issue has no entry" in claimed


def test_all_issues(site):
    _, out, _, _, _ = site
    html = read(out, "issues.html")
    page = Page(html)
    assert {"not-a-bug-report", "confirmed", "already-fixed"} <= page.ids
    page = text(html)
    assert "102 entry wrong-result 1 / 4 3 2026-12-15" in page
    assert "109 entry 0 / 1 2026-12-15" in page
    assert "101 entry 2026-12-15" in page
    assert 'href="https://github.com/sympy/sympy/issues/120"' in html


def test_entry_page(site):
    _, out, _, c1, c2 = site
    html = read(out, "102.html")
    page = text(html)
    assert "Verdict: confirmed add subtracts and mul adds; 3 of 4 checks fail" in page
    assert f"add 2 3 BUG wrong-result gave -1, expected 5 {c1[:10]}" in page
    assert f"mul 0 3 OK {c2[:10]}" in page
    assert "The cause is in: sympy" in page and "issue 109 : mul with a zero argument (supported" in page
    assert "Make mul multiply. mul added its arguments" in page  # the description of mul.diff
    assert "Makes pass: add 2 3, 120/add 1 1 ." in page
    assert "Makes pass: mul 2 3, mul 0 3, 109/mul 0 3 ." in page
    assert html.count("<details>") == 3 and "-    return a - b" in html
    assert ("triage gpt-test high triage-v1 4 min 39 s input 10,000 (of which cached 8,000), "
            "output 2,345 (of which reasoning 1,000)") in page
    assert "cause gpt-test high cause-v1 not recorded not recorded" in page
    assert f"2026-12-16 {c2[:10]} rerun mul 2 3 OK" in page
    assert "Checks" not in text(read(out, "101.html"))


def test_empty_catalogue_and_command_line(tmp_path):
    root = tmp_path / "empty"
    (root / "entries").mkdir(parents=True)
    out = tmp_path / "out"
    titles = tmp_path / "titles.json"
    titles.write_text("not json")
    tool = [sys.executable, str(TOOLS / "build_site.py"), "--root", str(root), "--out", str(out)]
    run = subprocess.run([*tool, "--titles", str(titles)], capture_output=True, text=True)
    assert run.returncode == 0 and "building without titles" in run.stderr
    assert "The log has no measurements yet." in read(out, "index.html")
    assert "No entries yet." in read(out, "issues.html")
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
