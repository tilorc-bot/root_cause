import html
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path

import pytest
from catalogue import build, run_id, run_line
from conftest import FIXTURES, TOOLS

import build_site
from build_site import Catalogue, Site, fix_areas, label_color, one_line_cause, render_markdown
from fetch_issues import issue_data, issues

FIX_PAGES = ["fix-102-add.html", "fix-102-combined.html", "fix-102-mul.html", "fix-120-add-sign.html"]
PAGES = ["index.html", "fixes.html", "shared-causes.html", "about.html", "closable.html", "issues.html",
         "now-passing.html", "cross-fixes.html", *FIX_PAGES, "101.html", "102.html", "103.html", "105.html", "108.html",
         "109.html", "120.html"]
TRACKER = {
    "102": {"title": "add and mul give wrong results", "state": "open", "created": "2026-12-10T08:00:00Z",
            "labels": [{"name": "Wrong Result", "color": "E11D21"}, {"name": "core <b>", "color": "red;x:1"}],
            "comments": 3, "prs": [{"number": 5, "state": "open"}, {"number": 6, "state": "merged"}]},
    "120": "add(1, 1) <b>is</b> 0",
    "99999": {"title": "zero case", "state": "closed", "created": "not a date", "labels": [], "comments": -1,
              "prs": "x"},
}
VOID = {"meta", "link", "br", "hr", "img", "input"}
# Words of the catalogue's own that readers should not meet outside the About page and the collapsed section.
INTERNAL = ["entry", "entries", "verdict", "triaged", "provenance", "same_cause_as", "cross-check", "wrong-result",
            "not-a-bug-report", "missing-feature", "expected-behaviour", "named by", "named back", "the model"]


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


def internal_wording(root):
    """Issue 109's report starts in the catalogue's own words; the preview line must not show them."""
    report = root / "entries" / "109" / "report.md"
    report.write_text(report.read_text().replace("# 109: mul(0, 3) raises\n\n",
                                                 "# 109: mul(0, 3) raises\n\nIn 1 failing check this entry fails.\n\n"))


def format_2(root):
    """Entry 120 in entry format 2: it names 102 as a duplicate and 99999 with the same root cause."""
    (root / "entries" / "120" / "cause.json").write_text(json.dumps({"cause_in": "sympy", "same_cause_as": [
        {"issue": 102, "part": "add 2 3", "kind": "duplicate"},
        {"issue": 99999, "part": "the same zero case", "kind": "same-cause"}]}))


@pytest.fixture(scope="module")
def site(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("site")
    root, _, c1, c2 = build(tmp)
    format_2(root)
    internal_wording(root)
    out = tmp / "site"
    Site(Catalogue(root), out).build()
    titled = tmp / "titled"
    Site(Catalogue(root, TRACKER), titled).build()
    return root, out, titled, c1, c2


def read(out, name):
    return (out / name).read_text(encoding="utf-8")


def text(html):
    """The words of some HTML, without the small links to an analysis after an issue (tested on their own)."""
    html = re.sub(r' <span class="analysis">\(<a href="\d+\.html">analysis</a>\)</span>', "", html)
    return " ".join(re.sub(r"<[^>]+>", " ", html).split())


def data(out):
    """The rows embedded in issues.html."""
    raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', read(out, "issues.html"), re.S)
    return {r["n"]: r for r in json.loads(raw.group(1))}


def small_catalogue(tmp_path, issues_=(102, 120), log=(), causes=None, reports=None, entry_format=1):
    """A catalogue of fixture entries with a hand-written log, for the rules of the site; entry format 2 for links
    with a kind."""
    root = tmp_path / "cat"
    for issue in issues_:
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    for issue, cause in (causes or {}).items():
        (root / "entries" / str(issue) / "cause.json").write_text(json.dumps(cause))
    for issue, report in (reports or {}).items():
        (root / "entries" / str(issue) / "report.md").write_text(report)
    (root / "runs.jsonl").write_text("".join(json.dumps(dict(run_line(i, "c" * 40), format=entry_format)) + "\n"
                                             for i in issues_))
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log))
    return root


def line(check, result="bug", fix=None, job="check"):
    issue = int(check.split("/")[0])
    out = {"commit": "c" * 40, "date": "2026-12-16", "job": job, "check": check, "run": run_id(issue)}
    if fix:
        out.update(with_fix=fix, fix_run=run_id(int(fix.split("/")[0])))
    out["result"] = result
    if result == "bug":
        out.update(kind="wrong-result", detail="gave 0")
    return out


def test_every_page_builds_and_parses(site):
    _, out, titled, _, _ = site
    for folder in (out, titled):
        assert sorted(p.name for p in folder.iterdir()) == sorted(PAGES + ["style.css", "app.js", "fixes-diffs.json"])
        for name in PAGES:
            page = Page(read(folder, name))
            assert page.problems == [], name
            scripts = [attrs for tag, attrs in page.tags if tag == "script"]
            # Only the two lists have scripts: app.js and their data; and the front page the few lines that send an
            # old address of the list on to it.
            data_id = {"issues.html": "data", "fixes.html": "fixdata"}.get(name)
            assert scripts == ([{"src": "app.js"}, {"id": data_id, "type": "application/json"}]
                               if data_id else [{}] if name == "index.html" else []), name


def test_internal_links_resolve(site):
    _, out, _, _, _ = site
    pages = {name: Page(read(out, name)) for name in PAGES}
    for name, page in pages.items():
        for link in page.links:
            if re.match(r"https://github\.com/(sympy/sympy/(issues/\d+|commit/[0-9a-f]{40})|tilorc-bot/root_cause"
                        r"(/tree/main/suggestions/\d{4}-\d\d-\d\d)?)\Z", link):
                continue
            if link.startswith("data:image/svg+xml,"):  # the favicon, inline
                continue
            if re.match(r"https://raw\.githubusercontent\.com/tilorc-bot/root_cause/main/entries/\d+/fixes/"
                        r"[a-z0-9-]+\.diff\Z", link):
                continue
            assert not re.match(r"[a-z]+:", link), (name, link)
            target, _, fragment = link.partition("#")
            target = target.split("?")[0] or name
            assert (out / target).is_file(), (name, link)
            if fragment:
                assert fragment in pages[target].ids, (name, link)


def test_no_internal_words_for_readers(site):
    """Reader-facing text uses the tracker's words; the system's own appear only on About and at the bottom."""
    _, out, titled, _, _ = site
    for folder in (out, titled):
        for name in PAGES:
            if name == "about.html":
                continue
            html = read(folder, name)
            # Codex's own texts are left out: the report, a fix's description and the patch itself.
            for pattern in (r'<details class="produced">.*?</details>', r'<div class="report">.*?</div>',
                            r"<script.*?</script>", r'<div class="fixdesc">.*?</div>',
                            r'<section class="dfile".*?</section>', r'<pre class="cmd"><code>.*?</code></pre>'):
                html = re.sub(pattern, " ", html, flags=re.S)
            visible = text(html).lower()
            for word in INTERNAL:
                assert not re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", visible), (name, word)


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
    html = render_markdown("# Top\n\n<div onclick=x>hi</div> [a](JavaScript:x) [b](https://x.org) ![i](data:x)\n\n"
                           "## Related issues\n\nx\n")
    assert html.startswith('<h3 id="r-top">Top</h3>') and '<h4 id="r-related-issues">' in html
    assert "<div" not in html and 'href="https://x.org"' in html
    assert "JavaScript" not in html and "data:" not in html
    monkeypatch.setitem(sys.modules, "markdown", None)
    assert render_markdown("<b>x</b>") == "<pre>&lt;b&gt;x&lt;/b&gt;</pre>"


def test_tracker_data_is_checked_and_optional(site):
    _, out, titled, _, _ = site
    rows, plain = data(titled), data(out)
    assert rows[102]["labels"] == [["Wrong Result", "e11d21"], ["core <b>", None]]  # a colour must be 6 hex digits
    assert (rows[102]["created"], rows[102]["comments"], rows[102]["prs"], rows[102]["prs_open"]) == (
        "2026-12-10T08:00:00Z", 3, 2, 1)
    assert (rows[99999]["created"], rows[99999]["comments"], rows[99999]["prs"]) == (None, None, 0)
    assert rows[120]["title"] == "add(1, 1) <b>is</b> 0" and rows[120]["prs"] is None
    assert {k: plain[102][k] for k in ("title", "state", "created", "labels", "comments", "prs")} == {
        "title": "", "state": None, "created": None, "labels": [], "comments": None, "prs": None}
    assert "<h1>Issue 102</h1>" in read(out, "102.html")
    assert "<h1>Issue 102: add and mul give wrong results</h1>" in read(titled, "102.html")
    assert "add(1, 1) &lt;b&gt;is&lt;/b&gt; 0" in read(titled, "issues.html")  # the table without JavaScript
    assert "core &lt;b&gt;" in read(titled, "issues.html")
    assert label_color("0000FF") == "0000ff" and label_color("#00f") is None and label_color(None) is None


def test_rows_of_the_list(site):
    _, out, _, _, _ = site
    rows = data(out)
    assert list(rows) == [99999, 120, 109, 108, 105, 103, 102, 101]  # newest issue first
    r = rows[120]
    assert (r["claim"], r["samefix"], r["repro"], r["dups"], r["linked"]) == (
        "duplicate", "yes", "yes", 2, [102, 99999])
    assert (r["fix"], r["fix_text"], r["fix_score"]) == ("passes", "fix: 1 of 1 failing tests pass", [1, 1])
    assert r["cause"] == "add in sympy/adding.py subtracts its second argument instead of adding it."
    assert (r["area"], r["symptom"], r["status"], r["checknames"]) == (
        ["sympy"], ["wrong-result"], "failing", ["add 1 1"])
    # 102: named by 120 as a duplicate (format 2); its own claims have no kind (format 1).
    r = rows[102]
    assert (r["claim"], r["samefix"], r["repro"], r["fix_text"]) == (
        "duplicate", "yes", "yes", "fix: 3 of 3 failing tests pass")
    assert [[a, part, kind, [i[:5] for i in items], tool] for a, part, kind, items, tool in r["named_by"]] == [
        [120, "add 2 3", "duplicate", [["add 2 3", None, None, "in-part", None]], "Codex"]]
    # 109 passes on master since mul was fixed: 102's fix made its test pass once, but covers none of its
    # current failures, so there is no same-fix link; it was compared, so "no". No fix (cause outside SymPy).
    r = rows[109]
    assert (r["claim"], r["samefix"], r["repro"], r["fix"], r["fix_text"], r["area"], r["linked"]) == (
        "same-cause", "no", "no-longer", "none", "no fix", [], [102, 99999])
    # Its report starts in the catalogue's own words, so the preview is the reason.
    assert r["cause"] == "mul(0, 3) raises ValueError"
    r = rows[99999]  # named by two analyses, not analysed itself
    assert (r["entry"], r["claim"], r["samefix"], r["repro"]) == (False, "same-cause", None, None)
    plain = [None, None, None, None, None]
    assert r["named_by"] == [[109, "the zero case", "same-cause", [["the zero case", *plain]], "Codex"],
                             [120, "the same zero case", "same-cause", [["the same zero case", *plain]], "Codex"]]
    assert (rows[103]["repro"], rows[103]["claim"]) == ("no-longer", None)
    assert all(rows[n]["claim"] is None and rows[n]["repro"] is None for n in (101, 105, 108))


def test_claim_and_same_fix_chips(tmp_path):
    """The claim chip is Codex's judgement, the same-fix chip a measurement; a row has at most one of each."""
    causes = {102: {"cause_in": "sympy", "same_cause_as": [{"issue": 120, "part": "p", "kind": "duplicate"},
                                                           {"issue": 103, "part": "q"}]},
              120: {"cause_in": "sympy", "same_cause_as": [{"issue": 102, "part": "r", "kind": "same-cause"}]},
              109: {"cause_in": "mpmath", "same_cause_as": []}}
    log = [line("102/add 2 3"), line("102/mul 2 3"), line("103/add 0 0", "ok"), line("120/add 1 1"),
           line("109/mul 0 3"),
           line("109/mul 0 3", "ok", "120/add-sign.diff", "cross-check"),  # all of 109's failing tests
           line("102/add 2 3", "ok", "120/add-sign.diff", "cross-check")]  # one of 102's two
    c = Catalogue(small_catalogue(tmp_path, (102, 103, 109, 120), log, causes))
    chips = {n: (c.claim(n), c.samefix(n)) for n in (102, 103, 109, 120)}
    assert chips == {
        102: ("duplicate", "part"),     # the stronger claim wins; a fix makes some of its tests pass
        103: ("same-cause", None),      # format 1: no kind means same root cause
        109: (None, "yes"),             # same fix only, no claim
        120: ("duplicate", "yes"),      # both, the strongest of each
    }
    assert (c.claim_kind(102, 120), c.claim_kind(102, 103), c.evidence(109, 120), c.evidence(102, 120)) == (
        "duplicate", "same-cause", "yes", "part")


def test_link_marks(tmp_path):
    """Slot 3 (duplicate: a link covers the whole issue) and slot 4 (related): outlined for Codex's judgement or a
    partial confirmation, filled when a fix confirms a link, filled for a same fix that no analysis links."""
    causes = {102: {"cause_in": "sympy", "same_cause_as": [{"issue": 120, "part": "p", "kind": "duplicate",
                                                            "own_part": "The whole issue "},
                                                           {"issue": 103, "part": "q"}]},
              120: {"cause_in": "sympy", "same_cause_as": [{"issue": 102, "part": "r", "kind": "same-cause"}]},
              109: {"cause_in": "mpmath", "same_cause_as": [{"issue": 99999, "part": "the whole issue",
                                                             "kind": "duplicate"}]}}
    log = [line("102/add 2 3"), line("102/mul 2 3"), line("103/add 0 0", "ok"), line("120/add 1 1"),
           line("109/mul 0 3"),
           line("109/mul 0 3", "ok", "120/add-sign.diff", "cross-check"),  # all of 109's failing tests
           line("102/add 2 3", "ok", "120/add-sign.diff", "cross-check")]  # one of 102's two
    c = Catalogue(small_catalogue(tmp_path, (102, 103, 109, 120), log, causes))
    marks = {n: c.link_marks(n) for n in (102, 103, 109, 120, 99999)}
    assert {n: (m["dup"], m["rel"]) for n, m in marks.items()} == {
        102: ("judged", "judged"),     # all of 102 duplicates 120; confirmed only in part, so outlined
        103: (None, "judged"),         # named by 102
        109: (None, "confirmed"),      # a duplicate without own_part counts as related; a same fix with 120
        120: (None, "confirmed"),      # 102 duplicates a part of it: related
        99999: ("judged", None),       # not analysed: 109's link covers the whole of it
    }
    assert marks[102]["dup_tip"] == "Likely duplicate of issue 120 (Codex's judgement; a fix confirms it in part)"
    assert marks[109]["rel_tip"] == (
        "Same or related root cause as 2 issues: issue 120 (one fix covers both; measured, Codex did not link them); "
        "issue 99999 (judged a duplicate, how much of this issue is not recorded; Codex's judgement)")
    assert marks[103]["rel_tip"] == "Same or related root cause as issue 102 (Codex's judgement)"
    assert marks[99999]["dup_tip"] == "Likely duplicate of issue 109 (Codex's judgement)"
    assert marks[120]["rel_tip"] == ("Same or related root cause as 2 issues: issue 109 (one fix covers both; "
                                     "measured, Codex did not link them); issue 102 (Codex's judgement; a fix "
                                     "confirms it in part)")  # 120 calls 102 related, 102 calls 120 a duplicate
    # A fix that makes all of 102's failing tests pass confirms the duplicate: filled, for both issues.
    log.append(line("102/mul 2 3", "ok", "120/add-sign.diff", "cross-check"))
    c = Catalogue(small_catalogue(tmp_path / "b", (102, 103, 109, 120), log, causes))
    assert (c.link_marks(102)["dup"], c.link_marks(120)["dup"]) == ("confirmed", None)
    assert c.link_marks(102)["dup_tip"] == "Likely duplicate of issue 120 (Codex's judgement; a fix confirms it)"
    # The strongest link first, and a count. (Issue 130 is not in this catalogue: no tool to name.)
    found = [(130, "same-cause", "yes"), (103, "same-cause", "part"), (105, None, "yes"), (106, "same-cause", "no"),
             (107, "same-cause", "no")]
    assert c.link_tip(102, "rel", found) == (
        "Same or related root cause as 5 issues: issue 130 (the analyses' judgement; a fix confirms it); issue 103 "
        "(Codex's judgement; a fix confirms it in part); issue 105 (one fix covers both; measured, Codex did not "
        "link them); and 2 more")
    # The marks on the issue page's heading of its links.
    out = tmp_path / "site"
    Site(c, out).build()
    h2 = read(out, "102.html").split('<h2 id="duplicates">')[1].split("</h2>")[0]
    assert h2.startswith('<svg class="icon dup confirmed"') and '<svg class="icon rel confirmed"' in h2
    assert h2.endswith("Duplicates and related issues")
    rows = data(out)
    assert (rows[109]["rel"], rows[109]["rel_tip"]) == ("confirmed", marks[109]["rel_tip"])

    def ref(n):
        return f'<a href="https://github.com/sympy/sympy/issues/{n}">issue {n}</a>' + ANALYSIS.format(n)

    assert (rows[102]["dup_extents"], rows[102]["dup_whole"]) == (
        ["whole"], [[120, "out", "likely duplicate of " + ref(120) + ", p"]])
    assert (rows[120]["dup_extents"], rows[120]["dup_whole"]) == (["part"], [])
    assert (rows[109]["dup_extents"], rows[99999]["dup_whole"]) == (
        ["unknown"], [[109, "in", "the analysis of " + ref(109) + " lists this issue as a likely duplicate"]])


def test_what_codex_said_about_a_measured_link(tmp_path):
    """Codex also linked them, considered and ruled one out, mentioned it without linking, or said nothing."""
    reports = {109: "# 109\n\nThe cause.\n\n## What is wrong\n\nThe same function appears in issue 102.\n\n"
                    "## Related issues\n\nCandidates checked and excluded:\n\n- #120 looks similar.\n"}
    causes = {120: {"cause_in": "sympy", "same_cause_as": [{"issue": 102, "part": "add 2 3"}]},
              109: {"cause_in": "mpmath", "same_cause_as": []}, 102: {"cause_in": "sympy", "same_cause_as": []}}
    log = [line("102/add 2 3"), line("109/mul 0 3"), line("120/add 1 1"),
           line("102/add 2 3", "ok", "120/add-sign.diff", "cross-check"),
           line("109/mul 0 3", "ok", "120/add-sign.diff", "cross-check"),
           line("109/mul 0 3", "ok", "102/mul.diff", "cross-check")]
    c = Catalogue(small_catalogue(tmp_path, (102, 109, 120), log, causes, reports))
    assert c.model_view(120, 102) == ("names", "add 2 3")
    assert c.model_view(109, 120) == ("ruled-out", "r-related-issues")
    assert c.model_view(109, 102) == ("mentions", "r-what-is-wrong")
    assert c.model_view(102, 109) == ("silent", None)
    assert (c.claimed_by_model(120, 102), c.claimed_by_model(120, 109), c.claimed_by_model(102, 109)) == (
        "yes", "considered and ruled out", "mentioned, not linked")
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "109.html"))
    assert ("Same fix (measured): the fix for issue 120 makes the failing test of this issue pass. Codex did not "
            "link the two: its report discusses issue 120 and rules it out.") in page
    assert ("Same fix (measured): the fix for issue 102 makes the failing test of this issue pass. Codex did not "
            "link the two: its report mentions issue 102 but does not list it as sharing a cause.") in page
    assert 'href="109.html#r-related-issues"' in read(tmp_path / "site", "109.html")
    assert 'href="109.html#r-what-is-wrong"' in read(tmp_path / "site", "109.html")
    page = text(read(tmp_path / "site", "102.html"))
    assert ("Codex did not link the two: this issue's report does not mention issue 109 , and the report on it "
            "mentions this issue but does not list it as sharing a cause.") in page
    # The other issue links to SymPy and to its analysis; the word "report" alone links to the passage.
    html = read(tmp_path / "site", "102.html")
    sympy = '<a href="https://github.com/sympy/sympy/issues/{}">issue {}</a>' + ANALYSIS
    assert ("Same fix (measured): the fix for " + sympy.format(120, 120, 120) + " makes the failing test of this "
            "issue pass.") in html
    assert ("this issue's report does not mention " + sympy.format(109, 109, 109) + ', and the <a '
            'href="109.html#r-what-is-wrong">report</a> on it mentions this issue') in html
    html = read(tmp_path / "site", "109.html")
    assert ('its <a href="109.html#r-related-issues">report</a> discusses ' + sympy.format(120, 120, 120)
            + " and rules it out.") in html
    summary = text(read(tmp_path / "site", "shared-causes.html"))
    assert "Did the analyses also link them?" in summary
    assert "120/add-sign.diff issue 109 all 1 of 1 mul 0 3" in summary and "considered and ruled out" in summary
    assert "102/mul.diff issue 109 all 1 of 1 mul 0 3 cccccccccc mentioned, not linked" in summary


def test_the_list_without_javascript(site):
    _, out, titled, _, c2 = site
    html = read(titled, "issues.html")
    page = text(html.split('<main class="page wrap nojs">')[1].split("</main>")[0])
    assert "without feature requests and questions (1 more)" in page
    # The first cell: the number as on the list, #N with the external-link glyph, linked to the SymPy issue.
    numbers = [int(n) for n in re.findall(r'<tr><td><a class="inum" href="https://github.com/sympy/sympy/issues/(\d+)" '
                                          r'aria-label="open issue \1 on GitHub" title="Open issue \1 on GitHub">#\1'
                                          r'<svg class="ext"[^>]*aria-hidden="true">.*?</svg></a></td>', html)]
    assert numbers == [99999, 120, 109, 108, 105, 103, 102]
    assert ("Issue Title Reproduces Opened Labels State Assessment Duplicate Related Tests fixed PRs Root cause"
            in page)
    assert "#99999 zero case (not analysed yet) closed yes #120" in page  # Duplicate: empty; Related: yes
    assert "#102 add and mul give wrong results yes 2026-12-10 Wrong Result, core &lt;b&gt; open confirmed bug " \
           "confirmed 3 of 3 2" in page  # 102's duplicate link does not say how much of 102: related only
    assert "#109 analysis no longer confirmed bug yes no fix mul(0, 3) raises ValueError" in \
        text(read(out, "issues.html"))
    header = text(html.split("</header>")[0])
    assert "Unofficial. Written by an AI model and checked by scripts, not reviewed by a person." in header
    assert f"The catalogue's latest measurement: SymPy master {c2[:10]} , 2026-12-16." in text(html.split("<footer")[1])
    assert "claim:duplicate" in header and "samefix:yes" in header and "show:all" in header  # the search syntax
    legend = html.split('<details class="legend"')[1].split("</details>")[0]
    # One line: each mark with two or three words; the sentence on outlined marks is in the help.
    assert text(legend) == ('id="legend" open> Legend open closed reproduces No longer reproduces on SymPy master '
                            "no longer reproduces likely duplicate related filled: confirmed by a fix label on SymPy")
    assert "outlined" not in legend
    help_ = unescape(text(html.split('<div id="help"')[1].split("</div>")[0]))
    assert ("marks outlined: the judgement of an analysis, or a fix that covers only part; filled: a fix covers the "
            "whole issue or a whole example") in help_
    assert "duplicate:yes|confirmed|no" in help_ and "related:yes|confirmed|no" in help_
    summary = unescape(text(read(out, "shared-causes.html")))
    assert ("same or related root cause; outlined: the judgement of an analysis, or a fix that covers only part; "
            "filled: a fix covers the whole issue or a whole example.") in summary
    assert [m.group(1) for m in re.finditer(r'<svg class="icon (dup|rel) (?:judged|confirmed)"', legend)] == [
        "dup", "rel", "dup", "rel"]
    assert legend.count(" judged\"") == 2 and legend.count(" confirmed\"") == 2
    for chip in ('class="lbl claim"', 'class="lbl measured"'):
        assert chip not in legend


SUMMARY = ("Issues that could be closed as duplicates (the analyses' judgement) 0 "  # no link covers a whole issue
           "Matches between parts of two issues (the analyses' judgement), pairs of issues 1 "
           "Same or related root cause (the analyses' judgement), pairs of issues 4 "  # 102 and 120: both kinds
           "Same fix (measured), pairs of issues 1 Same fix, in part (measured), pairs of issues 0 "
           "Issues listed in more than one report 1 Confirmed bugs whose report lists other issues 3 of 3 "
           "Issues those reports list 4 , of which 1 not analysed yet")


def test_summary_page(site):
    _, out, _, c1, _ = site
    html = read(out, "shared-causes.html")
    page = text(html)
    assert ("some of the listed issues are analysed by an AI coding agent (which agent, model and version, at the "
            "bottom of each issue's page)") in page
    assert "a script ran the tests" in page
    summary, closable, duplicates, contradicted, same_cause, same_fix, several = (
        text(part) for part in html.split("<h2")[1:])
    assert contradicted.startswith('id="contradicted">Duplicate claims contradicted by the tests') and "None." in \
        contradicted
    assert summary.startswith('id="summary">Summary') and SUMMARY in summary
    assert closable.startswith('id="closable">Issues that could be closed as duplicates')
    assert "None: no duplicate link covers a whole issue yet." in closable
    assert duplicates.startswith('id="duplicates">Matches between parts of two issues (the analyses\' judgement) The '
                                 "analyses' judgement, not measured: a part of one issue is the same bug as a part of "
                                 "the other.")
    assert "the same bug is reported again" not in page
    # Each match: how much of each issue it covers, and which (if any) could be closed as a duplicate.
    assert ("The analysis of its part lists as matching that issue's part Could be closed as a duplicate Same fix "
            "(measured) Issue 120 not recorded Issue 102 add 2 3 neither same fix") in duplicates
    assert "Issue 102 related root cause" not in duplicates
    assert "Issue 102 related root cause Issue 120 add(1, 1) same fix" in same_cause
    assert same_cause.startswith('id="same-cause">Same or related root cause The analyses\' judgement, not measured')
    assert "Issue 102 related root cause Issue 109 mul with a zero argument" in same_cause
    assert "Issue 120 related root cause Issue 99999 the same zero case" in same_cause
    assert same_fix.startswith('id="same-fix">Same fix Measured:')
    assert ("The counts show how many of the other issue's failing tests pass with this patch. The two issues may "
            "still have different causes.") in same_fix and "settles" not in same_fix
    for row in ["102/add.diff issue 120 all 1 of 1 add 1 1", "120/add-sign.diff issue 102 all 1 of 1 add 2 3"]:
        assert f"{row} {c1[:10]} yes" in same_fix
    assert "issue 109" not in same_fix  # 102's fixes cover none of 109's current failures
    # Each section counts distinct pairs, as its rows do; no Pair column (both issues are linked in their own).
    assert "Pair" not in duplicates and " and 120 " not in duplicates
    found = re.findall(r"Issue (\d+)[^:]*? related root cause Issue (\d+)", same_cause)
    assert len({tuple(sorted(p)) for p in found}) == 4
    assert several.startswith('id="several">Issues listed in more than one report')
    assert "Issue 99999 , not analysed yet listed in the analysis of Issue 109 : the zero case" in several


def test_nothing_measured_yet(tmp_path):
    root = small_catalogue(tmp_path)
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [run_id(102)], "rerun_commit": None}))
    Site(Catalogue(root), tmp_path / "site").build()
    page = text(read(tmp_path / "site", "shared-causes.html"))
    assert "None found yet. For 1 of 2 issues, the fix has not yet been tried on the other issues' tests." in page
    assert data(tmp_path / "site")[120]["claim"] == "same-cause" and data(tmp_path / "site")[120]["samefix"] is None


def test_old_pages_link_to_the_list(site):
    _, out, _, _, _ = site
    assert 'href="issues.html?q=tests:passing+type:confirmed-bug,already-fixed"' in read(out, "closable.html")
    assert 'href="issues.html?q=tests:passing+type:confirmed-bug,already-fixed"' in read(out, "now-passing.html")
    assert 'href="shared-causes.html"' in read(out, "cross-fixes.html")


def test_issue_page(site):
    _, out, _, c1, c2 = site
    html = read(out, "102.html")
    page = text(html)
    assert "<h1>Issue 102</h1>\n<p><a" in html
    sections = re.findall(r'<h2 id="([a-z-]+)">', html)
    assert sections == ["duplicates", "assessment", "tests", "report", "cause", "fixes", "history"]
    links = text(html.split('<h2 id="duplicates">')[1].split("Fixes tried")[0])
    assert ("Same or related root cause (Codex's judgement, not measured): issue 109 , mul with a zero "
            "argument.") in links and "issue 109 pass" not in links
    assert "The analysis of issue 120 says that issue 120 matches part of this issue (Codex's judgement): add 2 3." \
        in links
    assert "Same fix (measured): the fix for issue 120 makes the failing test of this issue pass." in links
    assert "Assessment Confirmed bug, Codex judged: add subtracts and mul adds" in page
    assert f"add 2 3 fails : wrong result gave -1, expected 5 {c1[:10]}" in page
    assert f"mul 0 3 passes {c2[:10]}" in page
    assert "Root cause In SymPy (module: sympy)." in page
    # A short block per fix, linking to the fix's own page; no patch on the issue's page.
    assert ('mul.diff Make mul multiply. sympy/multiplying.py · 1 file · +1 −3 · 2 of 3 failing tests pass · the '
            "patch, file by file") in page
    assert 'href="fix-102-mul.html"' in html and "-    return a - b" not in html and "<details>" not in html
    assert "add.diff sympy/adding.py · 1 file · +1 −1 · 1 of 3 failing tests pass" in page
    assert "Also makes the failing test of issue 120 pass." in page
    assert f"2026-12-16 {c2[:10]} on a newer SymPy mul 2 3 passes" in page
    produced = text(html.split('<details class="produced">')[1].split("</details>")[0])
    assert "Step Model Reasoning level Prompt version Time Tokens" in produced
    assert ("is it a bug gpt-test high triage-v1 4 min 39 s input 10,000 (of which cached 8,000), "
            "output 2,345 (of which reasoning 1,000)") in produced
    assert "Record id: 102-20261215-120000" in produced and "Codex version codex-cli 1.0" in produced
    assert "Tests" not in text(read(out, "101.html")).split("How this was produced")[0]
    assert ("None: Codex linked no other issue to this one, and no fix tried between this issue and the others "
            "works for both.") in text(read(out, "103.html"))
    produced = text(read(out, "101.html").split('<details class="produced">')[1].split("</details>")[0])
    assert ("analysed the issue in 2 steps (is it a bug, and if so tests that show it; the root cause, and which "
            "other issues it duplicates or relates to). This analysis has the assessment.") in produced
    produced = text(read(out, "102.html").split('<details class="produced">')[1].split("</details>")[0])
    assert ("This analysis has the assessment, tests, a report on the root cause and 3 fixes. Scripts ran the "
            "tests on SymPy master, with and without each fix.") in produced
    assert "Root cause Outside SymPy, in mpmath ." in text(read(out, "109.html"))


def test_other_analyses_and_the_engine(tmp_path):
    """The collapsed section names the tool that ran the session, and lists the issue's other analyses, each linking
    to its folder in analyses/ on GitHub; an issue analysed once has no such list. The default analysis is the one
    entries/<issue>/run.json names, not the last line."""
    root = small_catalogue(tmp_path, (102, 120))
    first = dict(run_line(102, "c" * 40), id="102-20261214-090000", date="2026-12-14")
    second = dict(run_line(102, "c" * 40, n=1), date="2026-12-15",
                  steps={"triage": dict(run_line(102, "c" * 40)["steps"]["triage"], model="gpt-other", effort="low"),
                         "cause": run_line(102, "c" * 40)["steps"]["cause"]})
    current = dict(run_line(102, "c" * 40, n=2), date="2026-12-20", engine="claude", codex="2.1.354 (Claude Code)")
    current["steps"] = {k: dict(v, model="claude-opus-5-6", effort="medium") for k, v in current["steps"].items()}
    (root / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in (
        first, run_line(120, "c" * 40), second, current)))
    out = tmp_path / "site"
    Site(Catalogue(root), out).build()
    produced = read(out, "102.html").split('<details class="produced">')[1].split("</details>")[0]
    assert text(produced).startswith("How this was produced Claude Code, Anthropic's coding agent, analysed the issue")
    assert "Claude Code version 2.1.354 (Claude Code)" in text(produced) and "Codex" not in text(produced).split(
        "Other analyses")[0]
    assert ("Other analyses of this issue (not shown on this site): 2026-12-15 : is it a "
            "bug: gpt-other, reasoning level low; root cause: gpt-test, reasoning level high (Codex) 2026-12-14 : "
            "gpt-test, reasoning level high (Codex)") in text(produced)
    # What the reader sees first names the tool too: the assessment, and each fix's page; About names every tool.
    assert "Assessment Confirmed bug, Claude Code judged: add subtracts" in text(read(out, "102.html"))
    assert "Codex judged" not in text(read(out, "102.html"))
    assert "add.diff · written by Claude Code, not reviewed by a person" in text(read(out, "fix-102-add.html"))
    assert "written by Codex" in text(read(out, "fix-120-add-sign.html"))
    about = html.unescape(text(read(out, "about.html")))
    assert ("Each analysis is made by an AI coding agent: Codex, OpenAI's coding agent, or Claude Code, Anthropic's "
            "coding agent; each issue's page says which.") in about
    assert "Codex's judgement" not in about and "the Codex version" not in about
    links = re.findall(r'<a href="([^"]+)">', produced.split("Other analyses")[1])
    assert links == ["https://github.com/tilorc-bot/root_cause/tree/main/analyses/102/102-20261215-120100",
                     "https://github.com/tilorc-bot/root_cause/tree/main/analyses/102/102-20261214-090000"]
    produced = text(read(out, "120.html").split('<details class="produced">')[1].split("</details>")[0])
    assert "Other analyses" not in produced and produced.startswith(
        "How this was produced Codex, OpenAI's coding agent, analysed the issue") and "Codex version" in produced
    # The default is the analysis that entries/102/run.json names: here the second, not the last line.
    (root / "entries" / "102" / "run.json").write_text(json.dumps(second) + "\n")
    Site(Catalogue(root), tmp_path / "site2").build()
    produced = text(read(tmp_path / "site2", "102.html").split('<details class="produced">')[1].split("</details>")[0])
    assert "Record id: 102-20261215-120100" in produced and "Codex version" in produced
    assert "Assessment Confirmed bug, Codex judged" in text(read(tmp_path / "site2", "102.html"))
    assert "add.diff · written by Codex" in text(read(tmp_path / "site2", "fix-102-add.html"))
    assert ("Other analyses of this issue (not shown on this site): 2026-12-20 : claude-opus-5-6, reasoning level "
            "medium (Claude Code) 2026-12-14 : gpt-test, reasoning level high (Codex)") in produced

    # A sentence on one link names the tool of the analysis that makes the claim: here a Claude Code analysis (102)
    # and a Codex analysis (120) each link the other, so each page has both, and so does every tooltip.
    causes = {102: {"cause_in": "sympy", "same_cause_as": [
                  {"issue": 120, "part": "add 1 1", "kind": "duplicate", "own_part": "the whole issue"},
                  {"issue": 120, "part": "the sign", "kind": "duplicate", "own_part": "add 0 0"},
                  {"issue": 120, "part": "q", "kind": "duplicate", "own_part": "Not reported in this issue: a crash"},
                  {"issue": 120, "part": "r", "kind": "duplicate"},
                  {"issue": 99999, "part": "the zero case", "kind": "same-cause"}]},
              120: {"cause_in": "sympy", "same_cause_as": [
                  {"issue": 102, "part": "add 2 3", "kind": "duplicate", "own_part": "the whole issue"},
                  {"issue": 102, "part": "p", "kind": "duplicate", "own_part": "Not reported in this issue: a hang"},
                  {"issue": 102, "part": "s", "kind": "same-cause"}]},
              109: {"cause_in": "mpmath", "same_cause_as": []}}
    log = [line("102/control, positive", "ok"), line("102/example 1: negative", "ok"), line("102/add 2 3"),
           line("120/add 1 1"), line("109/mul 0 3"), line("109/mul 0 3", "ok", "102/mul.diff", "cross-check")]

    def claude(root, *issues):
        """The catalogue with the runs of these issues made by Claude Code."""
        runs = [json.loads(x) for x in (root / "runs.jsonl").read_text().splitlines()]
        (root / "runs.jsonl").write_text("".join(json.dumps(dict(r, engine="claude") if r["issue"] in issues else r)
                                                 + "\n" for r in runs))
        return Catalogue(root)

    c = claude(small_catalogue(tmp_path / "pair", (102, 109, 120), log, causes, entry_format=2), 102)
    out = tmp_path / "pair-site"
    Site(c, out).build()
    page_102, page_120, page_109 = (unescape(text(read(out, f"{n}.html"))) for n in (102, 120, 109))
    for sentence in (  # 102's own claims, by Claude Code; 120's claims about 102, by Codex
            "Likely duplicate (Claude Code's judgement, not measured): issue 120 , add 1 1. It covers the whole of",
            "Part of this issue duplicates issue 120 : add 0 0 is the same bug as the sign there (Claude Code's "
            "judgement).",
            "A failure Claude Code found while analysing this issue, which the issue does not report (a crash), "
            "duplicates issue 120 , q.",
            "Claude Code judged this a duplicate of issue 120 , r; whether that covers the whole of this issue is not",
            "Same or related root cause (Claude Code's judgement, not measured): issue 99999 , the zero case.",
            "The analysis of issue 120 says that issue 120 matches part of this issue (Codex's judgement): add 2 3.",
            "While analysing issue 120 , Codex found a failure that issue 120 does not report (a hang); it matches "
            "part of this issue (Codex's judgement): p.",
            "The analysis of issue 120 lists this issue as having the same or related root cause (Codex's "
            "judgement): s.",
            "Same fix (measured): this issue's fix makes the failing test of issue 109 pass. Neither Claude Code, "
            "analysing this issue, nor Codex, analysing issue 109, linked the two: this issue's report does not "
            "mention issue 109 .",
            "Tests that pass are usually controls that Claude Code added itself",
            "see the tests marked below and Claude Code's reason."):
        assert sentence in page_102, sentence
    for sentence in (  # and the other way round on 120's page
            "Likely duplicate (Codex's judgement, not measured): issue 102 , add 2 3. It covers the whole of",
            "A failure Codex found while analysing this issue, which the issue does not report (a hang), duplicates",
            "Same or related root cause (Codex's judgement, not measured): issue 102 , s.",
            "The analysis of issue 102 says that issue 102 matches part of this issue (Claude Code's judgement): add 1",
            "The analysis of issue 102 says that a part of issue 102 (add 0 0) matches part of this issue (Claude "
            "Code's judgement): the sign.",
            "While analysing issue 102 , Claude Code found a failure that issue 102 does not report (a crash); it "
            "matches part of this issue (Claude Code's judgement): q."):
        assert sentence in page_120, sentence
    assert ("Same fix (measured): the fix for issue 102 makes the failing test of this issue pass. Neither Codex, "
            "analysing this issue, nor Claude Code, analysing issue 102, linked the two: this issue's report does not "
            "mention issue 102 .") in page_109
    assert "Did the analyses also link them?" in page_109 and "Did Codex" not in page_102
    # A tooltip covers both directions of a link: both tools when both linked, neither when neither did.
    assert c.link_marks(102)["dup_tip"] == "Likely duplicate of issue 120 (Codex's and Claude Code's judgement)"
    assert c.link_marks(102)["rel_tip"] == (
        "Same or related root cause as 3 issues: issue 109 (one fix covers both; measured, neither analysis linked "
        "them); issue 120 (Codex's and Claude Code's judgement); issue 99999 (Claude Code's judgement)")
    assert c.link_marks(99999)["rel_tip"] == "Same or related root cause as issue 102 (Claude Code's judgement)"
    # The pane of an issue without an analysis, and the list's columns, get the tool from the rows.
    rows = data(out)
    assert [x[0::4] for x in rows[99999]["named_by"]] == [[102, "Claude Code"]]
    assert (rows[102]["tool"], rows[120]["tool"]) == ("Claude Code", "Codex")
    assert {(r["id"], r["tool"]) for r in json.loads(re.search(
        r'<script id="fixdata" type="application/json">(.*?)</script>', read(out, "fixes.html"), re.S).group(1))} == {
        ("102/add.diff", "Claude Code"), ("102/mul.diff", "Claude Code"), ("102/combined.diff", "Claude Code"),
        ("120/add-sign.diff", "Codex")}
    # A duplicate judged by both and contradicted by the tests (every test of 120 passes now).
    log.append(line("120/add 1 1", "ok", job="rerun"))
    c = claude(small_catalogue(tmp_path / "contra", (102, 109, 120), log, causes, entry_format=2), 102)
    assert c.contradicted_tip(102, 120) == ("Codex and Claude Code judged a duplicate, but at least one test of this "
                                            "issue fails on SymPy master while every test of issue 120 passes")
    # Sentences about all analyses, or several, name no tool: the summary page, and the list's header, legend and
    # help (its marks' tooltips are about one link each).
    Site(c, tmp_path / "contra-site").build()
    listing = read(tmp_path / "contra-site", "issues.html")
    for part in (read(tmp_path / "contra-site", "shared-causes.html"), listing.split("</header>")[0],
                 listing.split('<details class="legend"')[1].split("</details>")[0],
                 listing.split('<div id="help"')[1].split("</div>")[0]):
        assert "Codex" not in part and "Claude" not in part
    # An issue whose analysis links no other.
    c = claude(small_catalogue(tmp_path / "alone", (102,), [line("102/add 2 3")],
                               {102: {"cause_in": "sympy", "same_cause_as": []}}), 102)
    Site(c, tmp_path / "alone-site").build()
    assert "None: Claude Code linked no other issue to this one" in text(read(tmp_path / "alone-site", "102.html"))


def test_fix_states(tmp_path):
    """A fix makes every failing test pass, some of them (the best fix counts), or there is no fix."""
    log = [line("102/add 2 3"), line("102/mul 2 3"), line("102/add 0 0", "ok"),
           line("102/add 2 3", "ok", "102/add.diff"), line("102/add 2 3", "ok", "102/combined.diff"),
           line("102/mul 2 3", "ok", "102/mul.diff"), line("109/mul 0 3"), line("120/add 1 1"),
           line("120/add 1 1", "ok", "120/add-sign.diff")]
    root = small_catalogue(tmp_path, (102, 109, 120), log)
    c = Catalogue(root)
    assert (c.fix_state(120), c.fix_state(102), c.fix_state(109)) == ("passes", "partial", "none")
    assert c.best_fix(102) == (1, 2, "combined.diff")  # a tie between add.diff and combined.diff
    assert c.fix_text(102) == "best fix: 1 of 2 failing tests pass" and c.fix_text(109) == "no fix"
    # A fix that makes none of the failing tests pass; and an issue whose results have not arrived yet.
    (root / "measurements.jsonl").write_text("".join(json.dumps(m) + "\n" for m in log[6:8]))
    c = Catalogue(root)
    assert (c.fix_state(120), c.fix_text(120)) == ("nothing", "fix: 0 of 1 failing tests pass")
    assert (c.fix_state(102), c.fix_text(102)) == (None, "fix: results pending")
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
    assert "No measurements yet." in read(out, "issues.html")
    assert '<script id="data" type="application/json">[]</script>' in read(out, "issues.html")
    titles.write_text(json.dumps(["not", "a", "map"]))
    assert subprocess.run([*tool, "--titles", str(titles)], capture_output=True).returncode == 0
    assert subprocess.run([*tool[:2], "--help"], capture_output=True).returncode == 0


def test_repository_site_builds(tmp_path):
    Site(Catalogue(Path(build_site.ROOT)), tmp_path / "site").build()
    assert (tmp_path / "site" / "index.html").is_file()


def test_what_a_fix_does_to_other_tests(tmp_path):
    """A test that fails with a fix is "made to fail" only when it passed without the fix."""
    log = [line("102/add 2 3", job="cross-check"), line("102/add 0 0", "ok", job="cross-check"),
           line("102/mul 2 3", job="cross-check"),
           dict(line("102/add 2 3", fix="120/add-sign.diff", job="cross-check"), kind="exception"),
           line("102/add 0 0", fix="120/add-sign.diff", job="cross-check"),
           line("102/mul 2 3", "ok", "120/add-sign.diff", "cross-check")]
    Site(Catalogue(small_catalogue(tmp_path, log=log)), tmp_path / "site").build()
    page = text(read(tmp_path / "site", "fix-120-add-sign.html"))
    assert "Also makes 1 of the 2 failing tests of issue 102 pass" in page
    assert "Makes these tests fail (they pass without it): issue 102: add 0 0 ." in page
    assert "These tests fail differently with this fix: issue 102: add 2 3 ." in page
    assert "Makes 1 test fail that pass without it" in text(read(tmp_path / "site", "120.html"))


def test_a_time_out_with_a_fix_is_not_its_effect(tmp_path):
    """Even when the log has them, with-fix lines of kind timeout are not shown as what a fix does."""
    hang = {"kind": "timeout", "detail": "time limit"}
    log = [line("102/add 2 3", job="cross-check"), line("102/add 0 0", "ok", job="cross-check"),
           line("102/mul 2 3", job="cross-check"),
           line("102/mul 2 3", "ok", "120/add-sign.diff", "cross-check"),  # measured earlier, then a time-out
           dict(line("102/add 2 3", fix="120/add-sign.diff", job="cross-check"), **hang),
           dict(line("102/add 0 0", fix="120/add-sign.diff", job="cross-check"), **hang),
           dict(line("102/mul 2 3", fix="120/add-sign.diff", job="cross-check"), **hang)]
    catalogue = Catalogue(small_catalogue(tmp_path, log=log))
    Site(catalogue, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "fix-120-add-sign.html"))
    assert "fail (they pass" not in page and "fail differently" not in page
    assert "Also makes 1 of the 2 failing tests of issue 102 pass" in page  # the last line that is not a time-out
    assert [m.get("kind") for m in catalogue.fix_effects] == [None]


def test_area_and_one_line_cause():
    def file(old, new):
        return f"diff --git a/{old} b/{new}\n--- a/{old}\n+++ b/{new}\n@@ -1 +1 @@\n-a\n+b\n"

    diff = (file("sympy/integrals/meijerint.py", "sympy/integrals/meijerint.py")
            + file("sympy/core/expr.py", "sympy/core/expr.py") + file("sympy/core/tests/test_expr.py",
                                                                      "sympy/core/tests/test_expr.py")
            + file("doc/src/x.rst", "doc/src/x.rst") + file("sympy/__init__.py", "sympy/__init__.py"))
    assert fix_areas(diff) == {"integrals", "core", "sympy"}  # two packages, and a file directly in sympy/
    assert fix_areas(file("sympy/solvers/tests/test_solvers.py", "sympy/solvers/tests/test_solvers.py")) \
        == set()  # only tests
    # A removed line that looks like a file header names no module.
    assert fix_areas("diff --git a/sympy/core/mul.py b/sympy/core/mul.py\n--- a/sympy/core/mul.py\n"
                     "+++ b/sympy/core/mul.py\n@@ -1,2 +1,2 @@\n--- a/sympy/phantom/x.py\n+++ b/sympy/phantom/y.py\n"
                     " c\n") == {"core"}
    report = ("# 1: title\n\n> A note.\n\n## What is wrong\n\n```python\nx = 1\n```\n\n"
              "`Expr._eval_interval` in **sympy/core/expr.py** misses a [pole](https://x.org) inside\n"
              "*erf(1/x)*. It checks the denominator only. Then a third sentence.\n\nSecond paragraph.\n")
    assert one_line_cause(report) == ("Expr._eval_interval in sympy/core/expr.py misses a pole inside erf(1/x). "
                                      "It checks the denominator only.")
    long = "word " * 100
    assert one_line_cause(long) == ("word " * 39).strip() + "..." and len(one_line_cause(long)) <= 200
    assert one_line_cause("A list follows:\n\n- one\n") == "A list follows."


def test_fetch_issues(tmp_path):
    root = tmp_path / "cat"
    for issue in (101, 102, 109, 120):
        shutil.copytree(FIXTURES / str(issue), root / "entries" / str(issue))
    assert issues(root) == [101, 102, 109, 120, 99999]
    assert subprocess.run([sys.executable, str(TOOLS / "fetch_titles.py"), "--help"],
                          capture_output=True).returncode == 0  # the old name still works
    answer = {"title": "t", "state": "OPEN", "createdAt": "2026-12-13T20:52:18Z", "comments": {"totalCount": 2},
              "labels": {"nodes": [{"name": "core", "color": "0000FF"}]},
              "closedByPullRequestsReferences": {"nodes": [{"number": 7, "state": "MERGED"}]}}
    assert issue_data(answer) == {"type": "issue", "title": "t", "state": "open", "created": "2026-12-13T20:52:18Z",
                                  "closed": None, "reason": None,
                                  "labels": [{"name": "core", "color": "0000FF"}], "comments": 2,
                                  "prs": [{"number": 7, "state": "merged"}]}
    closed = issue_data(dict(answer, state="CLOSED", closedAt="2026-12-16T02:08:29Z", stateReason="DUPLICATE"))
    assert (closed["state"], closed["closed"], closed["reason"]) == ("closed", "2026-12-16T02:08:29Z", "duplicate")
    assert issue_data({"title": "pr", "state": "MERGED"})["state"] == "closed"
    assert issue_data({"__typename": "PullRequest", "title": "pr"})["type"] == "pull"
    # The numbers a reason cites are asked about too, but not those of another repository.
    (root / "entries" / "101" / "triage.json").write_text(json.dumps({"verdict": "not-a-bug-report", "reason": (
        "See #27949, PR 103 and [mpmath issue #43](https://github.com/mpmath/mpmath/issues/43), mpmath/mpmath#44.")}))
    assert issues(root) == [101, 102, 103, 109, 120, 27949, 99999]
    # And every issue that suggestions.jsonl names: to close, to keep, first suggested, or kept open; a line that is
    # not JSON is skipped (tools/check_suggestions.py reports it).
    record = {"close": [7001], "keep": 7002, "found": {"suggested": {"close": [7001, 7003], "keep": 7004}},
              "checked": {"keep_open": [{"issue": 7003, "why": "w"}, {"issue": 7005, "why": "w"}]}}
    (root / "suggestions.jsonl").write_text(json.dumps(record) + "\nnot json\n" + json.dumps({"close": [7006]}) + "\n")
    assert issues(root) == [101, 102, 103, 109, 120, 7001, 7002, 7003, 7004, 7005, 7006, 27949, 99999]
    # A record with fields of the wrong type does not stop the others from being fetched.
    bad = {"close": [{}], "keep": [7007], "found": {"suggested": {"close": [7008]}}, "checked": {"keep_open": 5}}
    (root / "suggestions.jsonl").write_text(json.dumps(bad) + "\n" + json.dumps({"close": [7006]}) + "\n")
    assert issues(root) == [101, 102, 103, 109, 120, 7006, 7008, 27949, 99999]


def test_untrusted_text_in_the_embedded_data(tmp_path):
    root = tmp_path / "cat"
    shutil.copytree(FIXTURES / "120", root / "entries" / "120")
    (root / "runs.jsonl").write_text(json.dumps(run_line(120, "c" * 40)) + "\n")
    title = "Document the syntax <!-- <script> in code </script> & examples"
    Site(Catalogue(root, {"120": title, "102": "a > b"}), tmp_path / "site").build()
    html = read(tmp_path / "site", "issues.html")
    raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1)
    assert "<" not in raw and ">" not in raw and "&" not in raw
    rows = {r["n"]: r for r in json.loads(raw)}
    assert rows[120]["title"] == title and rows[102]["title"] == "a > b"


def test_an_issue_named_twice_keeps_each_part_and_kind(tmp_path):
    causes = {120: {"cause_in": "sympy", "same_cause_as": [{"issue": 102, "part": "add 2 3"},
                                                           {"issue": 99999, "part": "x"},
                                                           {"issue": 102, "part": "add 0 0", "kind": "duplicate",
                                                            "own_part": "the whole issue"}]}}
    c = Catalogue(small_catalogue(tmp_path, causes=causes))
    assert c.claims[120] == [(102, "add 2 3; add 0 0"), (99999, "x")]
    assert c.kinds[120, 102] == "duplicate"  # the stronger kind of the two
    assert c.summary()["links"] == 4
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "120.html")).split("Duplicates and related issues")[-1]
    assert ("Same or related root cause (Codex's judgement, not measured): issue 102 , add 2 3. "
            "Likely duplicate (Codex's judgement, not measured): issue 102 , add 0 0. It covers the whole of this "
            "issue.") in page
    # Both marks, for the same other issue; and both directions in the pane of the issue that is linked.
    marks = c.link_marks(120)
    assert (marks["dup"], marks["rel"]) == ("judged", "judged")
    assert marks["rel_tip"] == ("Same or related root cause as 2 issues: issue 102 (Codex's judgement); issue 99999 "
                                "(Codex's judgement)")
    assert (c.link_marks(102)["dup"], c.link_marks(102)["rel"]) == (None, "judged")  # 120 duplicates part of it
    named = [x[:3] for x in data(tmp_path / "site")[102]["named_by"]]
    assert named == [[120, "add 2 3", "same-cause"], [120, "add 0 0", "duplicate"]]
    assert c.claim_pairs("duplicate") == [(102, 120)]
    assert (102, 120) in c.claim_pairs("same-cause") and (120, 99999) in c.claim_pairs("same-cause")
    assert c.claim(120) == "duplicate"  # the stronger kind, for the claim: qualifier


def test_report_images_and_inline_code():
    pytest.importorskip("markdown")
    html = render_markdown("See ![a plot](https://example.org/x.png) and [a link](https://example.org).")
    assert "<img" not in html and "example.org/x.png" not in html and "[image: a plot]" in html
    assert '<a href="https://example.org">a link</a>' in html
    assert one_line_cause("`Range.__getitem__` in **range.py** misses __this__.") == \
        "Range.__getitem__ in range.py misses this."
    assert ".report table { display: block; overflow-x: auto; max-width: 100%; }" in \
        (TOOLS / "site" / "style.css").read_text()


def test_about_page(site):
    _, out, _, _, _ = site
    page = text(read(out, "about.html"))
    assert "Only some of the listed issues have an analysis" in page
    assert "Only for a confirmed bug does it go on" in page
    assert "records the first results and every later change of a result, not every run" in page
    assert "nobody reviews the suggestions or the analyses" in page and "not part of the SymPy project" in page
    assert '"Measured" always means that a script ran the tests' in page
    # The suggestions on the front page: the reading step, the second look, the three statuses, what agreed means.
    about = page.split("The suggestions on the front page")[1]
    for words in ("one AI model (Codex) reads across the whole catalogue", "a different AI model (Claude Opus) "
                  "checks each suggestion on its own: it reruns the examples", "agreed : both models agree",
                  "disputed : the first model suggested it and the second did not agree",
                  "unchecked : no second model has looked at it yet", "It does not mean that a person has checked it",
                  "An issue that is closed on the tracker is listed at the end of the front page, under \u201cNow "
                  "closed on the tracker\u201d, whether it was closed before or after it was suggested"):
        assert words in about, words


def test_reproduces_follows_the_latest_results(tmp_path):
    """An already-fixed issue whose test fails again shows that it reproduces."""
    log = [line("103/add 0 0", "ok"), line("103/add 0 0", job="rerun")]
    c = Catalogue(small_catalogue(tmp_path, (103,), log))
    assert c.reproduces(103) == "yes" and c.record(103)["repro"] == "yes"
    log = [line("103/add 0 0", "ok")]
    c = Catalogue(small_catalogue(tmp_path / "b", (103,), log))
    assert c.reproduces(103) == "no-longer"


def test_missing_results_are_pending_not_negative(tmp_path):
    """Between an issue's merge and its results, and before it is compared with the others, nothing is shown as
    a negative result."""
    root = small_catalogue(tmp_path, (102, 120), [line("120/add 1 1")])  # 102's own results not in yet
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [run_id(120)], "rerun_commit": None}))
    c = Catalogue(root)
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "102.html"))
    assert "Tests Results pending." in page and "test results pending" in page
    assert "Makes no test pass" not in page
    assert c.record(102)["fix_text"] == "fix: results pending"
    # 120 was compared with the others and no shared fix was found; 102 never was.
    assert (c.samefix(120), c.samefix(102)) == ("no", None)
    causes = {120: {"cause_in": "sympy", "same_cause_as": []}, 102: {"cause_in": "sympy", "same_cause_as": []}}
    root = small_catalogue(tmp_path / "b", (102, 120), [line("120/add 1 1"), line("102/add 2 3")], causes)
    (root / "state.json").write_text(json.dumps({"cross_checked_runs": [run_id(120)], "rerun_commit": None}))
    Site(Catalogue(root), tmp_path / "b" / "site").build()
    assert "no shared fix recorded yet" in text(read(tmp_path / "b" / "site", "102.html"))
    assert "no fix tried between this issue and the others works for both" in \
        text(read(tmp_path / "b" / "site", "120.html"))


def test_a_fix_that_covers_no_current_failure_links_nothing(tmp_path):
    """A fix made another issue's test pass once, but that test passes on master now: no link, no chip."""
    log = [line("102/add 2 3"), line("120/add 1 1"), line("102/add 2 3", "ok", "120/add-sign.diff", "cross-check"),
           line("102/add 2 3", "ok", job="rerun")]
    causes = {120: {"cause_in": "sympy", "same_cause_as": []}, 102: {"cause_in": "sympy", "same_cause_as": []}}
    c = Catalogue(small_catalogue(tmp_path, (102, 120), log, causes))
    assert (c.fix_cover(120, 102), c.evidence(102, 120), c.linked(102), c.samefix(102)) == (None, "no", set(), None)
    assert c.measured_pairs() == [] and c.shared_effects() == []
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "102.html"))
    assert "Same fix" not in page.split("Test results over time")[0]
    assert "120/add-sign.diff passes" in page  # the history still shows the old measurement


def test_fix_records(site):
    root, out, titled, c1, _ = site
    records = {r["id"]: r for r in Site(Catalogue(root, TRACKER), titled).fixes}
    assert sorted(records) == ["102/add.diff", "102/combined.diff", "102/mul.diff", "120/add-sign.diff"]
    r = records["102/combined.diff"]
    assert (r["files"], r["modules"], r["added"], r["removed"]) == (
        ["sympy/adding.py", "sympy/multiplying.py"], ["sympy"], 2, 4)
    assert (r["tests"], r["passes"], r["still"], r["combined"], r["several"]) == ([3, 3], "all", [], True, 3)
    assert r["others"] == [[120, 1, 1, []]] and r["also"] is True  # 109's test passes on master now
    assert (r["overlap"], r["tests_files"], r["commit"], r["page"]) == ([120], False, c1, "fix-102-combined.html")
    assert r["line"] == "" and r["title"] == "add and mul give wrong results"
    r = records["102/mul.diff"]
    assert (r["tests"], r["passes"], r["still"], r["others"], r["overlap"]) == ([2, 3], "some", ["add 2 3"], [], [])
    assert r["line"] == "Make mul multiply."
    assert records["120/add-sign.diff"]["others"] == [[102, 1, 1, []]]
    assert records["120/add-sign.diff"]["overlap"] == [102]


def test_fix_page(site):
    _, out, titled, c1, _ = site
    html = read(titled, "fix-102-mul.html")
    page = text(html)
    assert "<h1>Fix for issue 102: add and mul give wrong results</h1>" in html
    assert "mul.diff · written by Codex, not reviewed by a person" in page
    assert "Make mul multiply. mul added its arguments and raised ValueError when the first was zero." in page
    assert f"Written for SymPy commit {c1[:10]} ." in page
    assert (f"Makes 2 of the 3 failing tests of issue 102 pass (measured on SymPy {c1[:10]} , 2026-12-15). "
            "Tests it makes pass: mul 0 3, mul 2 3. Still failing with it: add 2 3.") in page
    assert "One of 3 fixes for issue 102; combined.diff is all of them together." in page
    assert 'href="fix-102-combined.html"' in html
    raw = "https://raw.githubusercontent.com/tilorc-bot/root_cause/main/entries/102/fixes/mul.diff"
    assert f'href="{raw}"' in html and f"git checkout {c1} &amp;&amp; curl -L {raw} | git apply</code>" in html
    assert "Files changed 1 file, +1 −3" in page and 'href="#file-1"' in html and 'id="file-1"' in html
    assert '<tr class="del"><td class="ln">3</td><td class="ln"></td><td class="code">-    if a == 0:</td></tr>' in html
    page = text(read(out, "fix-102-combined.html"))
    assert (f"Makes all 3 failing tests of issue 102 pass (measured on SymPy {c1[:10]} , 2026-12-15). Tests it "
            "makes pass: add 2 3, mul 0 3, mul 2 3.") in page
    assert f"Also makes the failing test of issue 120 pass (measured on SymPy {c1[:10]} , 2026-12-15). Those " \
           "tests: add 1 1." in page
    assert "One of 3 fixes for issue 102: this one is all of them together." in page
    assert "Shares files with fixes for issue 120 ." in page
    assert "<h1>Fix for issue 120: add(1, 1) &lt;b&gt;is&lt;/b&gt; 0</h1>" in read(titled, "fix-120-add-sign.html")


def test_fixes_list_without_javascript_and_its_data(site):
    _, out, _, _, _ = site
    html = read(out, "fixes.html")
    page = text(html.split('<main class="page wrap nojs">')[1].split("</main>")[0])
    assert "Issue Fix What it does Modules Size Own failing tests that pass Also fixes tests of" in page
    assert "120 add-sign.diff Use + in add. sympy +1 −1 1 of 1 102" in page
    assert "102 combined.diff sympy +2 −4 3 of 3 120" in page
    rows = json.loads(re.search(r'<script id="fixdata" type="application/json">(.*?)</script>', html, re.S).group(1))
    assert [r["id"] for r in rows] == ["102/add.diff", "102/combined.diff", "102/mul.diff", "120/add-sign.diff"]
    assert all("description" not in r for r in rows)  # the long texts are fetched for searching
    texts = json.loads(read(out, "fixes-diffs.json"))
    assert "mul added its arguments" in texts["102/mul.diff"] and "    return a * b" in texts["102/mul.diff"]
    assert "sympy/multiplying.py" not in texts["102/mul.diff"].split("\n", 3)[-1]
    header = text(html.split("</header>")[0])
    assert "file:sympy/core/mul.py" in header and "overlap:yes|no" in header and "sort:newest" in header


def test_results_per_example(tmp_path):
    """Tests named after their example are grouped, and a fix that completes an example is a same fix."""
    log = [line("120/example 1: a"), line("120/example 1: b"), line("120/example 2: c"),
           line("120/example 2: d", "ok"), line("102/add 2 3"),
           line("120/example 1: a", "ok", "102/add.diff", "cross-check"),
           line("120/example 1: b", "ok", "102/add.diff", "cross-check"),
           line("120/example 1: a", "ok", "102/mul.diff", "cross-check"),
           line("120/example 2: c", "ok", "102/combined.diff", "cross-check")]
    causes = {120: {"cause_in": "sympy", "same_cause_as": []}, 102: {"cause_in": "sympy", "same_cause_as": []}}
    c = Catalogue(small_catalogue(tmp_path, log=log, causes=causes))
    assert c.has_examples(120) and not c.has_examples(102)
    assert c.cover_detail(102, 120, "102/add.diff")["examples"] == [("example 1", 2)]
    assert c.cover_detail(102, 120, "102/mul.diff")["examples"] == []
    assert c.cover_detail(102, 120)["fix"] == "102/add.diff"  # the fix that completes an example is the best
    assert (c.fix_level(102, 120), c.evidence(102, 120), c.samefix(120)) == ("full", "yes", "yes")
    Site(c, tmp_path / "site").build()
    page = text(read(tmp_path / "site", "120.html"))
    assert ("Same fix (measured): the fix for issue 102 makes all 2 failing tests of example 1 of this issue pass "
            "(2 of its 3 failing tests).") in page
    assert "example 1: 2 of 2 tests fail" in page and "example 2: 1 of 2 tests fail" in page
    tests = text(read(tmp_path / "site", "120.html").split('<h2 id="tests">')[1].split("</table>")[0])
    assert tests.index("example 1: 2 of 2") < tests.index("example 1: a") < tests.index("example 2: 1 of 2")
    fix_page = text(read(tmp_path / "site", "fix-102-mul.html"))
    # Completes no example: in part, with the example it covers partly.
    assert ("Also makes 1 of 2 in example 1 of issue 120 pass (1 of its 3 failing tests)" in fix_page
            and "Those tests: example 1: a." in fix_page)
    # Without prefixes, nothing is grouped.
    assert "tests fail" not in text(read(tmp_path / "site", "102.html")).split("Test results over time")[0]


def test_example_names_are_escaped_and_split_on_the_first_colon(tmp_path):
    """A test name is model-written: its example prefix is escaped wherever it is shown."""
    log = [line("120/example <br>: a"), line("120/example <br>: b"), line("120/example 2:c"),
           line("120/example 2:d"), line("102/add 2 3"),
           line("120/example <br>: a", "ok", "102/add.diff", "cross-check"),
           line("120/example 2:c", "ok", "102/mul.diff", "cross-check"),
           line("120/example 2:d", "ok", "102/mul.diff", "cross-check")]
    causes = {120: {"cause_in": "sympy", "same_cause_as": []}, 102: {"cause_in": "sympy", "same_cause_as": []}}
    c = Catalogue(small_catalogue(tmp_path, log=log, causes=causes))
    assert build_site.example_of("example 1:a") == "example 1" and build_site.example_of("x") is None
    assert c.cover_detail(102, 120, "102/mul.diff")["examples"] == [("example 2", 2)]  # "example 2:c" groups
    Site(c, tmp_path / "site").build()
    for name in ("120.html", "fix-102-add.html", "fix-102-mul.html", "fixes.html"):
        assert "<br>" not in read(tmp_path / "site", name), name
    for name in ("120.html", "fix-102-add.html"):
        assert "example &lt;br&gt;" in read(tmp_path / "site", name), name
    page = text(read(tmp_path / "site", "fix-102-add.html"))
    assert "Also makes 1 of 2 in example &lt;br&gt; of issue 120 pass (1 of its 4 failing tests)" in page


def test_no_longer_reproduces_is_an_x(site):
    _, out, _, _, _ = site
    # 109's test passes on master now; 102's still fails.
    page = read(out, "109.html")
    h1 = page.split("<h1>")[1].split("</h1>")[0]
    assert '<span class="gone-note"><svg class="icon gone"' in h1
    assert h1.endswith("no longer reproduces on SymPy master</span>")
    assert "<title>No longer reproduces on SymPy master</title>" in h1 and page.count('class="icon gone"') == 1
    assert "gone" not in read(out, "102.html") and "nolonger" not in page
    html = read(out, "issues.html")
    legend_html = html.split('<details class="legend"')[1].split("</details>")[0]
    assert "reproduces on SymPy master no longer reproduces likely duplicate" in text(legend_html)
    assert legend_html.count('<svg class="icon gone"') == 1 and "nolonger" not in html
    help_ = unescape(text(html.split('<div id="help"')[1].split("</div>")[0]))
    assert ("no longer reproduces (an X in place of the check): every test written for this issue now passes on SymPy "
            "master; it failed when the issue was analysed, or on the version it was reported for.") in help_
    assert ("columns on the right of each row: linked issues; tests fixed (4/4: the issue's fix makes 4 of the issue's "
            "4 failing tests pass); linked pull requests; comments") in help_
    table = text(html.split('<main class="page wrap nojs">')[1].split("</main>")[0])
    assert "109 analysis no longer" in table and "102 analysis yes" in table
    assert "Duplicate Related Tests fixed PRs" in table
    style = (out / "style.css").read_text()
    assert style.count("--mark-gone:") == 1 and ".mark.gone, .icon.gone { color: var(--mark-gone); }" in style
    # The note beside the X wraps inside the pane's bar, and its colour is not the X's.
    note = re.search(r"\.gone-note \{([^}]*)\}", style).group(1)
    assert "nowrap" not in note
    assert ".dbar .grow { min-width: 0; overflow-wrap: anywhere; }" in style
    assert not re.search(r"\.gone(?!-note)[^{]*\{[^}]*color: var\(--muted\)", style)


def test_the_favicon_is_an_inline_svg(site):
    _, out, _, _, _ = site
    for name in PAGES:
        page = read(out, name)
        links = re.findall(r'<link rel="icon" href="([^"]*)">', page)
        assert len(links) == 1 and "favicon.ico" not in page, name
        assert links[0].startswith("data:image/svg+xml,") and not set(links[0]) & set('"<> '), name
        svg = ET.fromstring(urllib.parse.unquote(links[0].split(",", 1)[1]))
        assert svg.tag == "{http://www.w3.org/2000/svg}svg" and svg.get("viewBox") == "0 0 16 16"
        assert {child.get("stroke") for child in svg} == {"#0969da"}


def test_citations_in_a_reason():
    cite = build_site.citations
    text_ = ("See #12, issue 34, Issue #35, issues 36, PR #56, PR 57, pull request 78, Pull Requests #79; "
             "comment 90 and SymPy 1.14 are not citations, nor &#39; or #0, nor issue 7 (its own), "
             "nor #" + "9" * 5000 + " or #101.")
    assert [(n, kind) for n, kind, _, _ in cite(text_, 7, 100)] == [
        (12, None), (34, "issue"), (35, "issue"), (36, "issue"), (56, "pull"), (57, "pull"), (78, "pull"),
        (79, "pull")]
    assert build_site.cited("#12 and pull request 12, #12", 7, 100) == [[12, "pull"]]
    html = build_site.cite_html("<b> see PR #56 & #12 (issue 7)", 7, 100)
    assert html == ('&lt;b&gt; see <a href="https://github.com/sympy/sympy/pull/56">PR #56</a> &amp; '
                    '<a href="https://github.com/sympy/sympy/issues/12">#12</a> (issue 7)')
    assert build_site.shorten("word " * 50, 160, "\u2026") == ("word " * 31).strip() + "\u2026"
    assert len(build_site.shorten("word " * 50, 160, "\u2026")) <= 160


def test_citations_of_other_repositories_and_known_types():
    text_ = ("[mpmath issue #43](https://github.com/mpmath/mpmath/issues/43), mpmath/mpmath#44, see "
             "https://github.com/mpmath/mpmath/issues/45#x, [PR #46](https://github.com/sympy/sympy/pull/46), "
             "#47 and issue 48")
    assert build_site.cited(text_, 7, 100) == [[46, "pull"], [47, None], [48, "issue"]]
    # What the tracker data says a number is wins over the words; an unknown bare #N stays unknown.
    assert build_site.cited(text_, 7, 100, {47: "pull", 48: "pull"}) == [[46, "pull"], [47, "pull"], [48, "pull"]]
    html = build_site.cite_html(text_, 7, 100, {47: "pull"})
    assert html.startswith("[mpmath issue #43](https://github.com/mpmath/mpmath/issues/43), mpmath/mpmath#44")
    assert html.count("<a ") == 3 and "sympy/sympy/issues/43" not in html
    assert '<a href="https://github.com/sympy/sympy/pull/47">#47</a>' in html


def test_the_example_named_in_a_tooltip_is_of_the_issue_that_owns_it(tmp_path):
    causes = {102: {"cause_in": "sympy", "same_cause_as": [{"issue": 120, "part": "p", "kind": "duplicate",
                                                           "own_part": "the whole issue"}]}}
    log = [line("102/example 1: a"), line("102/example 1: b"), line("102/example 2: c"), line("120/add 1 1"),
           line("102/example 1: a", "ok", "120/add-sign.diff", "cross-check"),
           line("102/example 1: b", "ok", "120/add-sign.diff", "cross-check")]
    c = Catalogue(small_catalogue(tmp_path, (102, 120), log, causes))
    assert c.link_marks(102)["dup"] == "confirmed"
    assert c.link_marks(102)["dup_tip"] == ("Likely duplicate of issue 120, example 1 of this issue (Codex's "
                                            "judgement; a fix confirms it)")
    # 120 is not a duplicate of 102 (102 duplicates a part of it): the example shows in its related mark.
    assert c.link_marks(120)["dup"] is None
    assert c.link_marks(120)["rel_tip"] == ("Same or related root cause as 2 issues: issue 102, example 1 of issue 102 "
                                            "(Codex's judgement; a fix confirms it); issue 99999 (Codex's judgement)")


def test_a_row_without_tests_shows_its_reason_and_citations(tmp_path):
    root = small_catalogue(tmp_path, issues_=(102, 106, 120))
    reason = ("Works as documented: the result matches the docstring, which pull request 103 wrote after the "
              "discussion in #102 and issue 120; issue 106 is this one, #123456789 is not known, and the rest of "
              "this reason is long enough to be cut on the row.")
    triage = {"verdict": "expected-behaviour", "reason": reason}
    (root / "entries" / "106" / "triage.json").write_text(json.dumps(triage))
    out = tmp_path / "site"
    Site(Catalogue(root), out).build()
    rows = data(out)
    assert rows[106]["gist"] == ("Works as documented: the result matches the docstring, which pull request 103 "
                                 "wrote after the discussion in #102 and issue 120; issue 106 is this one\u2026")
    assert rows[106]["cites"] == [[103, "pull", False], [102, None, True], [120, "issue", True]]
    assert rows[102]["gist"] == "" and rows[120]["gist"] == ""  # rows with tests are unchanged
    page = read(out, "106.html")
    assert ('which <a href="https://github.com/sympy/sympy/pull/103">pull request 103</a> wrote after the '
            'discussion in <a href="https://github.com/sympy/sympy/issues/102">#102</a>' + ANALYSIS.format(102)
            + ' and <a href="https://github.com/sympy/sympy/issues/120">issue 120</a>' + ANALYSIS.format(120)
            + "; issue 106 is this one, #123456789 is not known") in page
    assert "cites:21634 issues whose assessment cites issue or pull request 21634" in text(read(out, "issues.html"))


def test_control_names():
    name = build_site.control_name
    assert name("control: split at the pole") == "split at the pole"
    assert name("Control, split at the pole") == "split at the pole"
    assert name("CONTROL split") == "split"
    assert name("example 4: control, split at the pole") == "example 4: split at the pole"
    assert name("example 4:Control: x") == "example 4: x"
    for other in ("controller: x", "example 4: controller", "example 4: the control case", "split", "controls: x",
                  "example 4: pole", "control"):
        assert name(other) is None, other
    assert build_site.example_of("control: x") is None
    assert build_site.example_of("example 4: control, x") == "example 4"
    assert build_site.example_of("control, x") is None and build_site.example_of("control, x: y") is None
    assert build_site.example_of("control x: y") is None and build_site.control_name("control, x: y") == "x: y"
    # A leading marker first: a control of no example, whatever follows.
    assert build_site.control_name("control: control, reference") == "control, reference"
    assert build_site.example_of("control: control, reference") is None


def test_an_example_of_only_controls_is_no_complete_example(tmp_path):
    """A fix that makes 102's failing control pass completes no example; with a real test of the example, it does."""
    log = [line("102/example 1: control, zero"), line("102/example 2: add"), line("120/add 1 1"),
           line("102/example 1: control, zero", "ok", "120/add-sign.diff", "cross-check")]
    c = Catalogue(small_catalogue(tmp_path, (102, 120), log))
    assert c.cover_detail(120, 102)["examples"] == [] and c.fix_level(120, 102) == "part"
    log = [line("102/example 1: control, zero"), line("102/example 1: one"), line("102/example 2: add"),
           line("120/add 1 1"), line("102/example 1: control, zero", "ok", "120/add-sign.diff", "cross-check"),
           line("102/example 1: one", "ok", "120/add-sign.diff", "cross-check")]
    c = Catalogue(small_catalogue(tmp_path / "b", (102, 120), log))
    assert c.cover_detail(120, 102)["examples"] == [("example 1", 2)] and c.fix_level(120, 102) == "full"
    # A control without an example ("control, x" or "control: x") joins no group.
    log = [line("102/control: zero"), line("102/control, one"), line("102/example 2: add"), line("120/add 1 1"),
           line("102/control: zero", "ok", "120/add-sign.diff", "cross-check"),
           line("102/control, one", "ok", "120/add-sign.diff", "cross-check")]
    c = Catalogue(small_catalogue(tmp_path / "c", (102, 120), log))
    assert c.cover_detail(120, 102)["examples"] == [] and c.fix_level(120, 102) == "part"


def the_tests_section(out, issue):
    return read(out, f"{issue}.html").split('<h2 id="tests">Tests</h2>')[1].split("<h2")[0]


def test_controls_and_passing_tests_in_the_tests_table(tmp_path):
    note = ("Tests that fail show the bug. Tests that pass are usually controls that Codex added itself, nearby "
            "inputs that work, to show where the problem stops; a passing test does not by itself mean the issue "
            "was wrong.")
    # Tests named with the convention: one of each kind of row.
    log = [line("102/example 1: control, positive", "ok"), line("102/control: zero"),
           line("102/example 1: negative", "ok"), line("102/example 2: big", "ok"), line("102/example 2: small"),
           line("102/example 3: half"), line("102/example 3: half", "ok", job="rerun"),
           line("102/example 4: tiny", "ok"), line("102/example 4: tiny", job="rerun")]
    out = tmp_path / "site"
    Site(Catalogue(small_catalogue(tmp_path, (102,), log)), out).build()
    tests = the_tests_section(out, 102)
    rows = {text(r).split(" passes")[0].split(" fails")[0]: text(r) for r in tests.split("<tr>")[2:]}
    assert unescape(text(tests)).startswith(note)
    assert ("3 things the issue reports as wrong worked when it was analysed: see the tests marked below and "
            "Codex's reason.") in unescape(text(tests))
    assert rows["example 1: positive"].startswith("example 1: positive passes control")
    assert rows["zero"].startswith("zero fails : wrong result control")
    assert '<td>zero</td><td><span class="bug">fails</span>' in tests and "control: zero" not in tests
    assert rows["example 1: negative"].startswith("example 1: negative passes claimed in the issue, did not fail")
    assert rows["example 2: big"].startswith("example 2: big passes claimed in the issue, did not fail")
    assert rows["example 3: half"].startswith("example 3: half passes now")
    # Passed at first, fails now: still counted, with the current failure.
    assert rows["example 4: tiny"].startswith("example 4: tiny fails : wrong result did not fail when first analysed")
    assert tests.count('<span class="ctag">control</span>') == 2
    assert tests.count('<span class="ctag warn">claimed in the issue, did not fail</span>') == 2
    # The tests fixed counts and the fixes are unaffected: they count failing tests only.
    assert data(out)[102]["failing"] == 3
    # Unmarked tests (every analysis so far): the note when one passes, and no tags.
    log = [line("102/add 1 2", "ok"), line("102/add 2 2")]
    out = tmp_path / "plain"
    Site(Catalogue(small_catalogue(tmp_path / "p", (102,), log)), out).build()
    tests = the_tests_section(out, 102)
    assert unescape(text(tests)).startswith(note) and "ctag" not in tests and "things the issue" not in tests
    assert "passes now" not in tests
    log = [line("102/add 2 2")]
    out = tmp_path / "failing"
    Site(Catalogue(small_catalogue(tmp_path / "f", (102,), log)), out).build()
    assert "Tests that fail show the bug" not in the_tests_section(out, 102)


ANALYSIS = ' <span class="analysis">(<a href="{}.html">analysis</a>)</span>'


def test_another_issue_links_to_sympy_and_then_to_its_analysis(site):
    """Every reference to another issue links to the SymPy issue; an analysed one is followed by a small link to its
    analysis here. Not analysed: 99999; analysed: 102, 109, 120."""
    _, out, _, _, _ = site
    sympy = 'href="https://github.com/sympy/sympy/issues/{}"'
    page = read(out, "102.html")
    links = page.split('<h2 id="duplicates">')[1].split("<h2")[0]
    assert f'<a {sympy.format(109)}>issue 109</a>' + ANALYSIS.format(109) in links
    assert f'The analysis of <a {sympy.format(120)}>issue 120</a>' + ANALYSIS.format(120) + " says" in links
    assert 'href="109.html">issue' not in links and 'href="120.html">issue' not in links
    links = read(out, "109.html").split('<h2 id="duplicates">')[1].split("<h2")[0]
    assert f"<a {sympy.format(99999)}>issue 99999</a>," in links and 'href="99999.html"' not in links
    summary = read(out, "shared-causes.html")
    assert f"<a {sympy.format(120)}>Issue 120" in summary and ANALYSIS.format(120) in summary
    assert f"<a {sympy.format(99999)}>" in summary and "99999.html" not in summary
    assert '<a href="120.html">' not in summary.replace(ANALYSIS.format(120), "")
    fix = read(out, "fix-120-add-sign.html")
    assert f"of <a {sympy.format(102)}>issue 102</a>" + ANALYSIS.format(102) in fix
    fixes = read(out, "fixes.html").split('<main class="page wrap nojs">')[1]
    assert f"<a {sympy.format(102)}>102</a>" + ANALYSIS.format(102) in fixes
    # The issue's own number still links to SymPy, and fix references still link to the fix page.
    assert f'<a {sympy.format(102)}>SymPy issue 102</a>' in page and 'href="fix-102-mul.html"' in page


def test_citations_link_to_sympy_and_to_an_analysis(tmp_path):
    root = small_catalogue(tmp_path, issues_=(102, 106, 120))
    triage = {"verdict": "expected-behaviour", "reason": "See #102 and pull request 110."}
    (root / "entries" / "106" / "triage.json").write_text(json.dumps(triage))
    out = tmp_path / "site"
    Site(Catalogue(root), out).build()
    page = read(out, "106.html")
    assert ('See <a href="https://github.com/sympy/sympy/issues/102">#102</a>' + ANALYSIS.format(102)
            + ' and <a href="https://github.com/sympy/sympy/pull/110">pull request 110</a>.') in page


def test_a_link_to_the_passage_of_a_part():
    passage = build_site.passage
    base = "https://github.com/sympy/sympy/issues/30844#"
    claim = {"issue": 30844, "part": "the srepr section"}
    # Neither key (every analysis so far): the part alone.
    assert passage(30844, claim) == {"part": "the srepr section", "quote": None, "url": None, "own_part": None}
    assert passage(30844, dict(claim, quote="  ", comment="x"))["url"] is None
    # A comment only, a quote only, both.
    assert passage(30844, dict(claim, comment=123456))["url"] == base + "issuecomment-123456"
    assert passage(30844, dict(claim, comment="123456"))["url"] == base + "issuecomment-123456"
    assert passage(30844, dict(claim, quote="Not evaluable"))["url"] == base + ":~:text=Not%20evaluable"
    assert passage(30844, dict(claim, quote="Not evaluable", comment=7))["url"] == (
        base + "issuecomment-7:~:text=Not%20evaluable")
    # Awkward characters are encoded, "-" too; only the first 8 words; the quote shown is one line, 200 characters.
    awkward = 'a "b" <c> d-e 100% été & f g h i j'
    p = passage(30844, dict(claim, quote=awkward))
    assert p["url"] == base + ":~:text=a%20%22b%22%20%3Cc%3E%20d%2De%20100%25%20%C3%A9t%C3%A9%20%26%20f"
    assert p["quote"] == awkward
    assert passage(30844, dict(claim, quote="x\ny " + "z" * 300))["quote"] == ("x y " + "z" * 300)[:200]
    # Shown escaped, the quote linked; without a quote, "this part".
    assert build_site.passages_html([p]) == (
        'the srepr section, beginning <a href="' + base + ':~:text=a%20%22b%22%20%3Cc%3E%20d%2De%20100%25%20'
        '%C3%A9t%C3%A9%20%26%20f">"a &quot;b&quot; &lt;c&gt; d-e 100% été &amp; f g h i j"</a>.')
    assert build_site.passages_html([passage(30844, dict(claim, comment=7))]) == (
        'the srepr section (<a href="' + base + 'issuecomment-7">this part</a>).')
    assert build_site.passages_html([passage(30844, claim)]) == "the srepr section."


def test_quotes_on_the_pages_that_show_parts(tmp_path):
    causes = {102: {"cause_in": "sympy", "same_cause_as": [
                  {"issue": 120, "part": "section 2", "kind": "duplicate", "quote": "add(1, 1) is 0", "comment": 99},
                  {"issue": 99999, "part": "the zero case"}]},
              120: {"cause_in": "sympy", "same_cause_as": [{"issue": 99999, "part": "x", "quote": "zero <here>"}]}}
    out = tmp_path / "site"
    Site(Catalogue(small_catalogue(tmp_path, (102, 120), causes=causes)), out).build()
    url = "https://github.com/sympy/sympy/issues/120#issuecomment-99:~:text=add%281%2C%201%29%20is%200"
    passage = f'section 2, beginning <a href="{url}">"add(1, 1) is 0"</a>'
    assert passage + "; whether that covers" in read(out, "102.html")  # the pane and the issue page
    assert f"says that issue 102 matches part of this issue (Codex's judgement): {passage}." in read(out, "120.html")
    assert f"<td>{passage}</td>" in read(out, "shared-causes.html")
    zero = 'x, beginning <a href="https://github.com/sympy/sympy/issues/99999#:~:text=zero%20%3Chere%3E">'
    assert zero + '"zero &lt;here&gt;"</a>' in read(out, "shared-causes.html")  # listed in more than one report
    assert "the zero case</li>" in read(out, "shared-causes.html")  # no quote: the part alone
    named = data(out)[99999]["named_by"]
    assert [102, "the zero case", "same-cause", [["the zero case", None, None, None, None, None]], "Codex"] in named
    assert [120, "x", "same-cause", [["x", "zero <here>", "https://github.com/sympy/sympy/issues/99999#:~:text="
                                      "zero%20%3Chere%3E", None, None, None]], "Codex"] in named
    # The issue number itself still links to the top of the issue.
    assert '<a href="https://github.com/sympy/sympy/issues/120">issue 120</a>' in read(out, "102.html")


def test_citations_in_prose():
    cite = build_site.cite_prose
    html = ('<p>See #12 and PR 13, not <code>#14</code>, not <a href="https://x.org">issue 15</a>, nor '
            "mpmath/mpmath#16, nor &#39;#17 in an entity&#39;.</p><pre><code>issue 18\n</code></pre>"
            "<p>`issue 19` and issue 20 (its own: issue 7)</p>")
    assert cite(html, 7, 100) == (
        '<p>See <a href="https://github.com/sympy/sympy/issues/12">#12</a> and '
        '<a href="https://github.com/sympy/sympy/pull/13">PR 13</a>, not <code>#14</code>, not '
        '<a href="https://x.org">issue 15</a>, nor mpmath/mpmath#16, nor &#39;'
        '<a href="https://github.com/sympy/sympy/issues/17">#17</a> in an entity&#39;.</p>'
        "<pre><code>issue 18\n</code></pre>"
        '<p>`issue 19` and <a href="https://github.com/sympy/sympy/issues/20">issue 20</a> (its own: issue 7)</p>')
    assert "analysis" not in cite("<p>issue 12</p>", 7, 100)


def test_prose_citations_on_the_pages(tmp_path):
    claim = {"issue": 120, "part": "the case of #109", "kind": "duplicate"}
    causes = {102: {"cause_in": "sympy", "same_cause_as": [claim]}}
    reports = {102: "# 102\n\nThe cause, as in issue 109 and `#120`.\n"}
    root = small_catalogue(tmp_path, (102, 109, 120), causes=causes, reports=reports)
    fix = root / "entries" / "120" / "fixes" / "add-sign.diff"
    fix.write_text(fix.read_text().replace("\n", " (see PR #110)\n", 1))
    out = tmp_path / "site"
    Site(Catalogue(root), out).build()
    sympy = '<a href="https://github.com/sympy/sympy/{}/{}">{}</a>'
    page = read(out, "102.html")
    assert "The cause, as in " + sympy.format("issues", 109, "issue 109") + " and <code>#120</code>." in page
    assert "the case of " + sympy.format("issues", 109, "#109") + "; whether" in page  # a link's part
    assert "(see " + sympy.format("pull", 110, "PR #110") + ")" in read(out, "fix-120-add-sign.html")
    assert "(see " + sympy.format("pull", 110, "PR #110") + ")" in read(out, "120.html")  # the fix's first line
    # The pane of a row: the part comes as HTML, escaped and with its citations linked.
    assert data(out)[120]["named_by"][0][3][0][:5] == ["the case of " + sympy.format("issues", 109, "#109"), None,
                                                       None, "in-part", None]


def test_the_measured_table_links_each_fix_to_its_page(site):
    _, out, _, _, _ = site
    for name in ("shared-causes.html", "102.html"):
        html = read(out, name)
        assert '<a href="fix-120-add-sign.html"><code>120/add-sign.diff</code></a>' in html, name
        assert 'href="120.html#fix-' not in html, name
    help_ = unescape(text(read(out, "issues.html").split('<div id="help"')[1].split("</div>")[0]))
    assert ("quoted part a linked issue's part may end with the first words of that passage in quotation marks; the "
            "link opens the issue at that passage where the browser and GitHub allow it; otherwise search the page "
            "for the quoted words") in help_


def test_the_duplicate_mark_needs_a_link_that_covers_the_whole_issue(tmp_path):
    dup = {"kind": "duplicate"}
    causes = {
        102: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=120, part="p", own_part=" The Whole Issue")]},
        109: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=120, part="p2", own_part="the mul part"),
                                                     dict(dup, issue=99998, part="the whole issue")]},
        120: {"cause_in": "sympy", "same_cause_as": [
            dict(dup, issue=99999, part="q", own_part="Not reported in this issue: a crash in add"),
            dict(dup, issue=109, part="the whole issue", own_part="not reported in this issue: a crash on zero")]}}
    tracker = {"120": {"title": "t", "state": "closed"}, "99998": {"title": "u", "state": "closed"}}
    c = Catalogue(small_catalogue(tmp_path, (102, 109, 120), causes=causes, entry_format=2), tracker)
    out = tmp_path / "site"
    Site(c, out).build()
    rows = data(out)
    marks = {n: (rows[n]["dup"], rows[n]["rel"], rows[n]["dup_extents"]) for n in (102, 109, 120, 99998, 99999)}
    assert marks == {
        102: ("judged", None, ["whole"]),                    # own_part: the whole issue (any case, trimmed)
        109: ("judged", "judged", ["part", "unknown", "whole"]),  # 120 names all of 109; and two partial links
        120: (None, "judged", ["part"]),                     # 102 and 109 match parts of it; a side finding
        99998: ("judged", None, ["whole"]),                  # incoming: 109's part is "the whole issue"
        99999: (None, "judged", ["part"]),                   # incoming: 120's part is not the whole issue
    }
    ref = '<a href="https://github.com/sympy/sympy/issues/{0}">issue {0}</a>'
    closed = ref + " (closed)"
    page = read(out, "109.html")
    assert ("Part of this issue duplicates " + closed.format(120) + ANALYSIS.format(120) + ": the mul part is the "
            "same bug as p2 there (Codex's judgement).") in page
    assert ("Codex judged this a duplicate of " + closed.format(99998) + ", the whole issue; whether that covers the "
            "whole of this issue is not recorded.") in page
    # Incoming, whole: the direction is the other analysis's, naming its own part.
    assert ("The analysis of " + closed.format(120) + ANALYSIS.format(120) + " lists this issue as a likely "
            "duplicate of one part of it: a failure that issue 120 does not report (a crash on zero) (Codex's "
            "judgement).") in page
    page = read(out, "120.html")
    assert ("A failure Codex found while analysing this issue, which the issue does not report (a crash in add), "
            "duplicates " + ref.format(99999) + ", q.") in page
    assert "says that issue 102 matches part of this issue (Codex's judgement): p." in page
    assert "says that a part of issue 109 (the mul part) matches part of this issue (Codex's judgement): p2." in page
    page = read(out, "102.html")
    assert ("Likely duplicate (Codex's judgement, not measured): " + closed.format(120) + ANALYSIS.format(120)
            + ", p. It covers the whole of this issue.") in page
    # The second line in the duplicates view, in the right direction.
    assert rows[102]["dup_whole"] == [[120, "out", "likely duplicate of " + closed.format(120) + ANALYSIS.format(120)
                                       + ", p"]]
    assert rows[99998]["dup_whole"] == [[109, "in", "the analysis of " + ref.format(109) + ANALYSIS.format(109)
                                         + " lists this issue as a likely duplicate"]]
    # A row not analysed: its pane gets the same sentence.
    assert [i[:5] for i in rows[99999]["named_by"][0][3]] == [["q", None, None, "in-part", "Not reported in this "
                                                              "issue: a crash in add"]]
    assert rows[99999]["named_by"][0][3][0][5] == (
        "While analysing " + closed.format(120) + ANALYSIS.format(120) + ", Codex found a failure that issue 120 "
        "does not report (a crash in add); it matches part of this issue (Codex's judgement): q.")
    # The claim: qualifier keeps the stronger kind of link.
    assert (rows[109]["claim"], rows[120]["claim"]) == ("duplicate", "duplicate")


def test_long_reports_and_the_default_view_without_javascript(tmp_path):
    whole = {"kind": "duplicate", "own_part": "the whole issue"}
    causes = {102: {"cause_in": "sympy", "same_cause_as": [dict(whole, issue=99999, part="item 3")]},
              109: {"cause_in": "sympy", "same_cause_as": [dict(whole, issue=120, part="p")]},
              130: {"cause_in": "sympy", "same_cause_as": [dict(whole, issue=99999, part="item 4"),
                                                           dict(whole, issue=31286, part="item 5")]}}
    root = small_catalogue(tmp_path, (102, 109, 120, 130), causes=causes, entry_format=2)
    (root / "long_reports.txt").write_text("# reports that list many separate defects\n99999  # a comment\n31286\n")
    c = Catalogue(root)
    assert c.long_reports == {99999, 31286} and c.long_report(99999) and not c.long_report(120)
    out = tmp_path / "site"
    Site(c, out).build()
    rows = data(out)
    # Left out only when every whole-issue duplicate link is with a listed report.
    assert (rows[102]["dup_long"], rows[109]["dup_long"], rows[130]["dup_long"]) == (True, False, True)
    static = read(out, "issues.html").split('<main class="page wrap nojs">')[1].split("</main>")[0]
    dups = static.split("<h2>Likely duplicates</h2>")[1].split("<h2>All issues</h2>")[0]
    assert re.findall(r'<tr><td><a class="inum" href="https://github.com/sympy/sympy/issues/(\d+)"', dups) == ["109"]
    # The counterpart is named, in the right direction, as on the row's second line.
    assert '<td>likely duplicate of issue <a href="https://github.com/sympy/sympy/issues/120">120</a>, p</td>' in dups
    assert "Left out: 2 matches against reports that list many separate defects (" in text(dups)
    assert "<h2>All issues</h2>" in static and build_site.NO_DUPLICATES not in static
    # No likely duplicate at all: all issues, and why.
    out = tmp_path / "none"
    Site(Catalogue(small_catalogue(tmp_path / "n", (102, 120))), out).build()
    static = read(out, "issues.html").split('<main class="page wrap nojs">')[1]
    assert f"<p>{escape(build_site.NO_DUPLICATES, quote=True)}</p>" in static
    assert "<h2>Likely duplicates</h2>" not in static
    assert build_site.NO_DUPLICATES in read(out, "app.js")  # the same words when JavaScript falls back
    assert build_site.LONG_TEXT in read(out, "app.js")


def test_the_repository_list_of_long_reports():
    numbers = build_site.read_long_reports(Path(TOOLS).parent)
    assert {31275, 31286, 31287, 30900, 30844, 31017, 30902} <= numbers and len(numbers) == 17
    header = (Path(TOOLS).parent / "long_reports.txt").read_text().split("\n3", 1)[0]
    assert "list many separate defects" in header and "default view" in header


def test_when_the_tracker_data_was_fetched(tmp_path):
    root = small_catalogue(tmp_path, (102,))
    out = tmp_path / "site"
    Site(Catalogue(root, {"fetched": "2026-12-16T10:23:45Z", "102": {"title": "t"}}), out).build()
    footer = read(out, "issues.html").split("<footer")[1]
    assert "Issue states, titles and labels as of 2026-12-16 10:23 UTC." in footer
    Site(Catalogue(root, {"fetched": "yesterday"}), tmp_path / "b").build()
    footer = read(tmp_path / "b", "issues.html").split("<footer")[1]
    assert "as of" not in footer
    assert "The issues' states, titles and labels could not be fetched for this build." in footer
    workflow = (Path(TOOLS).parent / ".github" / "workflows" / "site.yml").read_text()
    assert '- cron: "23 */6 * * *"' in workflow and "group: pages" in workflow


def test_fetch_issues_records_when(tmp_path, monkeypatch):
    import fetch_issues
    root = small_catalogue(tmp_path, (102,))
    monkeypatch.setattr(fetch_issues, "fetch", lambda numbers, token: {str(n): {"title": "t"} for n in numbers})
    monkeypatch.setenv("GITHUB_TOKEN", "x")
    fetch_issues.main([str(tmp_path / "out.json"), "--root", str(root)])
    written = json.loads((tmp_path / "out.json").read_text())
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", written["fetched"]) and written["102"] == {"title": "t"}
    assert Catalogue(root, written).fetched == written["fetched"]
    # An answer with nothing in it (an error): no time stamp, so the footer does not claim fresh data.
    monkeypatch.setattr(fetch_issues, "fetch", lambda numbers, token: {})
    fetch_issues.main([str(tmp_path / "empty.json"), "--root", str(root)])
    assert json.loads((tmp_path / "empty.json").read_text()) == {}


def test_the_second_line_combines_the_analyses_that_name_a_row(tmp_path):
    whole = {"kind": "duplicate", "part": "the whole issue"}
    causes = {n: {"cause_in": "sympy", "same_cause_as": [dict(whole, issue=99999)]} for n in (102, 109, 120, 130)}
    root = small_catalogue(tmp_path, (102, 109, 120, 130), causes=causes, entry_format=2)
    tracker = {"109": {"title": "t", "state": "closed"}}
    c = Catalogue(root, tracker)
    num = '<a href="https://github.com/sympy/sympy/issues/{0}">{0}</a>'
    # Four analyses: all numbers, no links to the analyses (the pane has them).
    assert c.duplicate_rows(99999)["dup_line"] == (
        "the analyses of issues " + num.format(102) + ", " + num.format(109) + " (closed), " + num.format(120)
        + " and " + num.format(130) + " list this issue as a likely duplicate")
    # More than four: four numbers, then how many more.
    line = c.duplicate_line([(n, "in", {"own_part": None}) for n in (1, 2, 3, 4, 5, 6)])
    assert line == ("the analyses of issues " + ", ".join(num.format(n) for n in (1, 2, 3, 4)) + " and 2 more list "
                    "this issue as a likely duplicate")
    # One: the singular form; outgoing: "likely duplicate of issue N, part", or of several issues.
    p = {"part": "item 3", "quote": None, "url": None, "own_part": "the whole issue"}
    assert c.duplicate_line([(102, "in", p)]) == (
        "the analysis of issue " + num.format(102) + " lists this issue as a likely duplicate")
    assert c.duplicate_line([(102, "out", p)]) == "likely duplicate of issue " + num.format(102) + ", item 3"
    assert c.duplicate_line([(102, "out", p), (109, "out", p), (120, "out", p)]) == (
        "likely duplicate of issues " + num.format(102) + ", " + num.format(109) + " (closed) and " + num.format(120))
    assert "analysis</a>" not in c.duplicate_rows(99999)["dup_line"]
    # Several parts of one issue: one issue (singular), and a part only when there is just one.
    q = dict(p, part="item 4")
    assert c.duplicate_line([(102, "out", p), (102, "out", q)]) == "likely duplicate of issue " + num.format(102)
    assert c.duplicate_line([(102, "out", p), (102, "out", p)]) == ("likely duplicate of issue " + num.format(102)
                                                                    + ", item 3")
    assert c.duplicate_line([(102, "out", p), (102, "out", q), (109, "out", p)]) == (
        "likely duplicate of issues " + num.format(102) + " and " + num.format(109) + " (closed)")
    sine, cosine = dict(p, own_part="the sine example"), dict(p, own_part="the cosine example")
    assert c.duplicate_line([(102, "in", sine)]) == (
        "the analysis of issue " + num.format(102) + " lists this issue as a likely duplicate of one part of it: the "
        "sine example")
    assert c.duplicate_line([(102, "in", sine), (102, "in", cosine)]) == (
        "the analysis of issue " + num.format(102) + " lists this issue as a likely duplicate")
    # The page without JavaScript: the issue number is the first column of both tables.
    out = tmp_path / "site"
    Site(c, out).build()
    for name in ("issues.html", "fixes.html"):
        static = read(out, name).split('<main class="page wrap nojs">')[1]
        heads = re.findall(r"<thead><tr><th[^>]*>([^<]*)</th>", static)
        assert heads and set(heads) == {"Issue"}, name


def test_the_tables_without_javascript_read_like_the_list(tmp_path):
    whole = {"kind": "duplicate", "part": "the whole issue"}
    five = (102, 109, 120, 130, 31760)
    causes = {n: {"cause_in": "sympy", "same_cause_as": [dict(whole, issue=99999)]} for n in five}
    root = small_catalogue(tmp_path, five, causes=causes, entry_format=2)
    out = tmp_path / "site"
    Site(Catalogue(root, {"109": {"title": "t", "state": "closed"}}), out).build()
    number = ('<a class="inum" href="https://github.com/sympy/sympy/issues/{0}" aria-label="open issue {0} on GitHub" '
              'title="Open issue {0} on GitHub">#{0}<svg class="ext" viewBox="0 0 16 16" width="11" height="11" '
              'aria-hidden="true"><path d="M9.5 2.5h4v4M13.5 2.5 7.5 8.5M11.5 9.5v3a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1v-7'
              'a1 1 0 0 1 1-1h3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
              'stroke-linejoin="round"/></svg></a>')
    num = '<a href="https://github.com/sympy/sympy/issues/{0}">{0}</a>'
    static = read(out, "issues.html").split('<main class="page wrap nojs">')[1].split("</main>")[0]
    dups = static.split("<h2>Likely duplicates</h2>")[1].split("<h2>All issues</h2>")[0]
    # Five analyses name the row: the number with its glyph, then the combined line, four numbers and "1 more".
    assert ("<tr><td>" + number.format(99999) + '</td><td><span class="muted"> (not analysed yet)</span></td><td>'
            "the analyses of issues " + num.format(102) + ", " + num.format(109) + " (closed), " + num.format(120)
            + ", " + num.format(130) + " and 1 more list this issue as a likely duplicate</td>") in dups
    assert "the analysis of issue" not in dups and "analysis</a>" not in dups
    # Every row of both tables starts with the number as on the list.
    rows = re.findall(r"<tr><td>(.*?)</td>", static)
    assert rows == [number.format(n) for n in (99999, 99999, 31760, 130, 120, 109, 102)]
    fixes = read(out, "fixes.html").split('<main class="page wrap nojs">')[1].split("</main>")[0]
    assert re.findall(r"<tr><td>(.*?)</td>", fixes) == [number.format(n) for n in (130, 130, 130, 120, 102, 102, 102)]
    assert number.format(99999) == app_js_number(out, 99999)  # the same as app.js draws it


def app_js_number(out, n):
    """The number as app.js draws it (numHTML), for comparison with the tables without JavaScript."""
    source = read(out, "app.js")
    glyph = re.search(r"const EXT = '([^']*)'", source).group(1)
    return (f'<a class="inum" href="https://github.com/sympy/sympy/issues/{n}" aria-label="open issue {n} on GitHub" '
            f'title="Open issue {n} on GitHub">#{n}{glyph}</a>')


def test_duplicate_links_that_the_tests_contradict(tmp_path):
    dup = {"kind": "duplicate"}
    quoted = dict(dup, issue=109, part="the whole issue", own_part="not reported in this issue: a crash in mul",
                  quote="z", comment=5)
    causes = {102: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=109, part="x", own_part="the whole issue"),
                                                           quoted]},
              109: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=102, part="the whole issue")]},
              120: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=102, part="the whole issue")]},
              130: {"cause_in": "sympy", "same_cause_as": [dict(dup, issue=102, part="y", own_part="the whole issue")]}}
    # 102 and 120 fail on master; every test of 109 passes; 130 has no results.
    log = [line("102/add 2 3"), line("109/mul 0 3", "ok"), line("120/add 1 1")]
    root = small_catalogue(tmp_path, (102, 109, 120, 130), log, causes, entry_format=2)
    c = Catalogue(root, {"120": {"title": "t", "state": "closed"}, "109": {"title": "u", "state": "closed"}})
    assert c.contradicted(102, 109) and c.contradicted(109, 102)
    assert not c.contradicted(102, 120)  # closed, but its test still fails: no contradiction
    assert not c.contradicted(102, 130)  # no tests: nothing is known
    out = tmp_path / "site"
    Site(c, out).build()
    rows = data(out)
    # A contradicted link never gives the duplicate mark; it counts as related.
    assert (rows[109]["dup"], rows[109]["rel"], rows[109]["dup_extents"]) == (None, "judged", ["contradicted"])
    assert (rows[102]["dup"], rows[102]["rel"]) == ("judged", "judged")  # 120's link (closed, still failing) holds
    assert "contradicted" in rows[102]["dup_extents"] and [w[0] for w in rows[102]["dup_whole"]] == [120]
    assert (rows[130]["dup"], rows[130]["dup_extents"]) == ("judged", ["whole"])
    # Each sentence keeps its direction, part and extent as for any duplicate link, then says what the tests say.
    ref = '<a href="https://github.com/sympy/sympy/issues/{0}">issue {0}</a>'
    passes_109 = (", but every test written for issue 109 passes on SymPy master, so the two are not the same bug as "
                  "it stands; they may share a cause.")
    passes_here = (", but every test written for this issue passes on SymPy master while issue 102 still fails; they "
                   "may share a cause.")
    page_102, page_109 = read(out, "102.html"), read(out, "109.html")
    assert ("Likely duplicate (Codex's judgement, not measured): " + ref.format(109) + " (closed)"
            + ANALYSIS.format(109) + ", x. It covers the whole of this issue" + passes_109) in page_102
    assert ("A failure Codex found while analysing this issue, which the issue does not report (a crash in mul), "
            "duplicates " + ref.format(109) + " (closed)" + ANALYSIS.format(109) + ', the whole issue, beginning <a '
            'href="https://github.com/sympy/sympy/issues/109#issuecomment-5:~:text=z">"z"</a>' + passes_109) in page_102
    assert ("The analysis of " + ref.format(109) + " (closed)" + ANALYSIS.format(109) + " lists this issue as a likely "
            "duplicate (Codex's judgement)" + passes_109) in page_102
    # Issue 102's analysis matched only a part of issue 109 ("x"): never a whole-issue claim on 109's page.
    assert ("The analysis of " + ref.format(102) + ANALYSIS.format(102) + " says that issue 102 matches part of this "
            "issue (Codex's judgement): x" + passes_here) in page_109
    assert ("The analysis of " + ref.format(102) + ANALYSIS.format(102) + " lists this issue as a likely duplicate of "
            "one part of it: a failure that issue 102 does not report (a crash in mul) (Codex's judgement)"
            + passes_here) in page_109
    assert ("Codex judged this a duplicate of " + ref.format(102) + ANALYSIS.format(102) + ", the whole issue; whether "
            "that covers the whole of this issue is not recorded" + passes_here) in page_109
    assert "lists this issue as a likely duplicate, but" not in page_109
    assert ("The analysis of " + ref.format(120) + " (closed)" + ANALYSIS.format(120) + " lists this issue as a "
            "likely duplicate (Codex's judgement).") in page_102
    summary = text(read(out, "shared-causes.html"))
    section = summary.split("Duplicate claims contradicted by the tests")[1].split("Same or related root cause")[0]
    assert "The analysis of lists as which part every test passes on SymPy master a test still fails" in section
    assert "Issue 102 Issue 109: u (closed) matching part x issue 109 issue 102" in section
    assert 'Issue 102 Issue 109: u (closed) a likely duplicate the whole issue, beginning "z" issue 109 issue 102' in \
        unescape(section)
    assert "Issue 109: u Issue 102 a likely duplicate the whole issue issue 109 issue 102" in section
    assert "Issue 120" not in section
    assert "Issue 102 the whole issue Issue 109: u (closed) x neither (contradicted by the tests)" in summary
    assert "duplicate:whole|part|unknown|contradicted" in unescape(text(read(out, "issues.html")))


def test_a_contradicted_duplicate_with_a_shared_fix(tmp_path):
    # 130 judges 102 a duplicate; every test of 130 passes, 102's fails, and 130's fix makes 102's test pass.
    causes = {130: {"cause_in": "sympy", "same_cause_as": [{"kind": "duplicate", "issue": 102,
                                                            "part": "the whole issue", "own_part": "the whole issue"}]}}
    log = [line("102/add 2 3"), line("130/add 1 2", "ok"),
           line("102/add 2 3", "ok", fix="130/add.diff", job="cross-check")]
    c = Catalogue(small_catalogue(tmp_path, (102, 130), log, causes, entry_format=2))
    assert c.contradicted(102, 130) and c.evidence(102, 130) == "yes"
    marks = {n: c.link_marks(n) for n in (102, 130)}
    # The related mark stays filled for the measured fix, but the tooltip never says that a fix confirms the
    # judgement the tests contradict: the shared fix is named on its own.
    assert (marks[102]["dup"], marks[102]["rel"], marks[130]["dup"], marks[130]["rel"]) == (
        None, "confirmed", None, "confirmed")
    assert (
        "issue 130 (Codex judged a duplicate, but at least one test of this issue fails "
        "on SymPy master while every test of issue 130 passes; separately, measured: the fix for issue 130 makes all "
        "failing tests of this issue pass)") in marks[102]["rel_tip"]
    assert (
        "issue 102 (Codex judged a duplicate, but every test of this issue passes on "
        "SymPy master while at least one test of issue 102 fails; separately, measured: this issue's fix makes all "
        "failing tests of issue 102 pass)") in marks[130]["rel_tip"]
    assert "confirms" not in marks[102]["rel_tip"].split("issue 130 (")[1].split(")")[0]


def test_format_3_candidates_are_related_links(tmp_path):
    """An entry in format 3 lists candidates: each is shown as a related link (Codex's judgement), with its why
    as the text; never as a duplicate. Without cause_in the cause is in SymPy."""
    log = [line("140/add 2 3"), line("140/add 0 0", "ok"), line("120/add 1 1")]
    root = small_catalogue(tmp_path, (120, 140), log)
    cause = json.loads((root / "entries" / "140" / "cause.json").read_text())
    whys = {c["issue"]: c["why"] for c in cause["candidates"]}
    c = Catalogue(root)
    assert c.claims[140] == [(109, whys[109]), (120, whys[120])]
    assert c.kinds[140, 120] == c.claim_kind(140, 120) == c.claim_kind(120, 140) == "same-cause"
    assert c.link_kinds(140, 109) == {"same-cause": whys[109]}
    out = tmp_path / "site"
    Site(c, out).build()
    for name in ("issues.html", "140.html", "120.html", "shared-causes.html"):
        assert Page(read(out, name)).problems == [], name
    page = text(read(out, "140.html"))
    assert "Root cause In SymPy (module: sympy)" in page
    assert f"Same or related root cause (Codex's judgement, not measured): issue 120 , {whys[120]}" in page
    assert "Likely duplicate" not in page
    assert (f"The analysis of issue 140 lists this issue as having the same or related root cause (Codex's "
            f"judgement): {whys[120]}") in text(read(out, "120.html"))
    rows = data(out)
    assert rows[140]["claim"] == rows[120]["claim"] == rows[109]["claim"] == "same-cause"
    assert [(rows[n]["dup"], rows[n]["rel"]) for n in (109, 120, 140)] == [(None, "judged")] * 3
    # The tracker data covers the candidates.
    assert issues(root) == [102, 109, 120, 140, 99999]  # 109 is named only by 140's candidates
