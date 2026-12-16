"""The front page: the issues that could probably be closed, built from suggestions.jsonl and the tracker data."""

import json
import re

from test_build_site import INTERNAL, PAGES, Page, read, small_catalogue, text

import build_site
from build_site import Catalogue, Site

HOSTILE_TITLE = "<img src=x onerror=alert(1)> `x<y`"
HOSTILE_SUMMARY = "<script>alert(1)</script> Same as #102 & issue 120."


def record(id_, action, close, status="agreed", keep=None, suggested=None, keep_open=(), **extra):
    r = {"id": id_, "action": action, "close": close, "status": status, "summary": f"summary {id_}",
         "found": {"by": "model-a", "date": "2026-12-16",
                   "suggested": suggested or dict({"close": close}, **({"keep": keep} if keep else {})),
                   "reason": f"reason {id_}", "evidence": f"evidence {id_}", "doubts": f"doubts {id_}"},
         **({"keep": keep} if keep else {}), **extra}
    if status != "unchecked":
        r["checked"] = {"by": "model-b", "date": "2026-12-17", "verdict": "disagree" if status == "disputed" else
                        "agree-in-part" if keep_open else "agree", "note": f"note {id_}",
                        "keep_open": [{"issue": i, "why": f"why {i}"} for i in keep_open],
                        "already_known": id_ == 5}
    return r


RECORDS = [
    # An agreed group, all open; 7001 is missing from the tracker data.
    record(1, "duplicate", [120, 7001], keep=102, summary=HOSTILE_SUMMARY, before_closing="Relink the <b>PR</b>."),
    # A group partly closed upstream.
    record(2, "duplicate", [7011, 7012], keep=7010),
    # A group whose issue to keep was closed.
    record(3, "duplicate", [7021], keep=7020),
    record(4, "fixed", [7030], before_closing="Add a test."),
    record(5, "not-a-bug", [7040]),
    record(6, "fixed", [7050], status="disputed", keep_open=[7050]),
    record(7, "duplicate", [7061], status="unchecked", keep=7060),
    # Agreed in part: the first model wanted 7070, 7071 and 7072 closed against 7073.
    record(8, "duplicate", [7071], keep=7070, suggested={"close": [7070, 7071, 7072], "keep": 7073},
           keep_open=[7070, 7072]),
    # Closed upstream since: an unchecked one and an agreed one.
    record(9, "duplicate", [7081], status="unchecked", keep=7080),
    record(10, "fixed", [7090]),
]
CLOSED = {7012: ("duplicate", "2026-12-17T08:00:00Z"), 7020: ("completed", "2026-12-17T09:00:00Z"),
          7081: ("duplicate", "2026-12-16T02:08:29Z"), 7090: (None, None)}


def tracker():
    numbers = {102, 120} | {i for r in RECORDS for i in [*r["close"], r.get("keep") or 0, 7072, 7073] if i}
    data = {"fetched": "2026-12-17T10:00:00Z"}
    for n in sorted(numbers - {7001}):
        state = {"title": HOSTILE_TITLE if n == 120 else f"title {n}", "state": "open"}
        if n in CLOSED:
            state.update(state="closed", reason=CLOSED[n][0], closed=CLOSED[n][1])
        data[str(n)] = state
    return data


def build(tmp_path, titles=None, records=RECORDS):
    root = small_catalogue(tmp_path, (102, 120))
    (root / "suggestions.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
    out = tmp_path / "site"
    Site(Catalogue(root, titles), out).build()
    return out


def section(html, anchor):
    """The HTML of one section of the front page, from its heading to the next."""
    return re.split(r"<h2 id=", html.split(f'<h2 id="{anchor}">')[1])[0].split("<footer")[0]


def item(html, id_):
    return html.split(f'id="{id_}">')[1].split('<li class="sugg"')[0]


def test_the_sections_and_the_count(tmp_path):
    html = read(build(tmp_path, tracker()), "index.html")
    assert re.findall(r'<h2 id="([a-z-]+)">', html) == [
        "duplicates", "fixed", "not-a-bug", "another-look", "unchecked", "not-agreed", "closed"]
    assert "<h1>SymPy issues that could probably be closed</h1>" in html
    lead = text(html.split('<p class="lead">')[1].split("</p>")[0])
    assert ("proposed by an AI model that read the whole catalogue" in lead and "A different AI model then checked "
            "it independently, running the examples again" in lead and "No person has reviewed them" in lead)
    # Agreed and still open: 120 and 7001, 7011, 7071, 7030 and 7040.
    assert '<p class="count"><b>6 issues</b> in <b>5 suggestions</b>.</p>' in html
    ids = lambda part: re.findall(r'<li class="sugg" id="([a-z0-9-]+)">', part)  # noqa: E731
    assert ids(section(html, "duplicates")) == ["s1", "s2", "s8"]
    assert ids(section(html, "fixed")) == ["s4"] and ids(section(html, "not-a-bug")) == ["s5"]
    assert ids(section(html, "another-look")) == ["s3"] and ids(section(html, "unchecked")) == ["s7"]
    # 7070, kept open by the second model, is the issue it chose to keep: not a disagreement.
    assert ids(section(html, "not-agreed")) == ["s6", "k8-7072"]
    # 7001 has no state in the tracker data: it counts as open, and the page says so.
    assert ('<p class="before">The state of <a href="https://github.com/sympy/sympy/issues/7001">#7001</a> could not '
            "be fetched for this build, so it is counted as open and may already be closed.</p>") in html
    assert "The issues' states could not be fetched" not in html


def test_a_group_and_its_details(tmp_path):
    html = read(build(tmp_path, tracker()), "index.html")
    one = item(html, "s1")
    issue = '<span class="iss">{}<a href="https://github.com/sympy/sympy/issues/{}">#{}{}</a></span>'
    # The issue to keep, then those to close: state, #N and title, linking to the SymPy issue; 7001 has no
    # tracker data, so no state and no title.
    open_ = build_site.ICONS["open"] + " "
    assert f'<div class="role">keep</div><div class="iss1">{issue.format(open_, 102, 102, " title 102")}</div>' in one
    assert issue.format(build_site.ICONS["open"] + " ", 120, 120,
                        " &lt;img src=x onerror=alert(1)&gt; <code>x&lt;y</code>") in one
    assert issue.format("", 7001, 7001, "") in one
    # The summary, escaped, with its citations linked; the note before closing set apart.
    assert ('<p class="said">&lt;script&gt;alert(1)&lt;/script&gt; Same as <a href="https://github.com/sympy/sympy/'
            'issues/102">#102</a> &amp; <a href="https://github.com/sympy/sympy/issues/120">issue 120</a>.</p>') in one
    assert '<p class="before"><b>Before closing:</b> Relink the &lt;b&gt;PR&lt;/b&gt;.</p>' in one
    details = text(one.split('<details class="why">')[1].split("</details>")[0])
    for words in ("Why, and how it was checked", "Proposed by model-a on 2026-12-16 .", "Reason reason 1",
                  "Evidence evidence 1", "Doubts doubts 1", "Checked by model-b on 2026-12-17 , who reran the "
                  "examples: agrees.", "Note note 1", "The scripts and logs both models wrote: suggestions/2026-12-16"
                  " , suggestions/2026-12-17 in the repository.",
                  "Codex's analyses on this site: issue 102 , issue 120 ."):
        assert words in details, words
    assert 'href="https://github.com/tilorc-bot/root_cause/tree/main/suggestions/2026-12-16"' in one
    assert 'href="102.html"' in one and 'href="120.html"' in one and 'href="7001.html"' not in one
    assert "Kept open" not in details and "Already known" not in details
    assert "The second model found this already said on the tracker." in item(html, "s5")
    # Nothing written into the page by a record or a title becomes markup.
    tags = Page(html).tags
    assert [attrs for tag, attrs in tags if tag == "script"] == [{}]
    assert not [t for t, _ in tags if t == "img"] and "<script>alert" not in html and "<b>PR" not in html


def test_live_states(tmp_path):
    html = read(build(tmp_path, tracker()), "index.html")
    # A group partly closed upstream shows the rest, and says which are closed.
    two = text(item(html, "s2"))
    assert "#7011 title 7011" in two and "#7012 title" not in two
    assert "Already closed: #7012 (closed as a duplicate on 2026-12-17 )." in two
    # A group whose issue to keep is closed is not suggested against it.
    look = text(section(html, "another-look"))
    assert ("The issue these were to be closed against has been closed, so they should not be closed against it."
            in look and "#7021 title 7021 Suggested as a duplicate of #7020 , which is now closed as completed on "
            "2026-12-17 ." in look)
    assert "7021" not in section(html, "duplicates")
    # Agreed in part: the agreed closure is a suggestion; the issues kept open are listed as not agreed.
    eight = text(item(html, "s8"))
    assert "keep" in eight and "#7070 title 7070" in eight and "#7071 title 7071" in eight and "7072 title" not in eight
    assert ("Proposed by model-a on 2026-12-16 , first to close #7070 , #7071 and #7072 as duplicates of #7073 ."
            in eight and "agrees in part" in eight and "Kept open #7070 : why 7070 #7072 : why 7072" in eight)
    assert "The first model had suggested keeping #7073 instead." in eight and 'id="k8-7070"' not in html
    assert ("#7072 title 7072 Suggested closing as a duplicate of #7073 . Not agreed: why 7072"
            in text(item(html, "k8-7072")))
    # A disputed record: one line with the reason for the disagreement (its summary), and the details.
    six = text(item(html, "s6"))
    assert "#7050 title 7050 Suggested closing as fixed. Not agreed: summary 6" in six and "does not agree" in six
    # Not checked yet.
    seven = text(item(html, "s7"))
    assert "#7061 title 7061" in section(html, "unchecked") and "Not yet checked by a second model." in seven
    # Its card says what it suggests, and the evidence is the first model's alone.
    assert "Suggested closing as a duplicate of #7060 ." in seven
    assert "The scripts and logs the first model wrote: suggestions/2026-12-16 in the repository." in seven
    assert "The first model had suggested keeping" not in seven
    # Now closed on the tracker: any record's issue that is closed now, with the tracker's reason. Whether it was
    # closed before or after it was suggested is not known.
    assert '<h2 id="closed">Now closed on the tracker</h2>' in html and "since they were suggested" not in html
    intro, closed = text(section(html, "closed")).split("some hours old. ")
    assert intro.endswith("Issues named in the suggestions above that are closed on the tracker now. Some may have "
                          "been closed before they were suggested: the first model works from a copy of the tracker "
                          "that can be ")
    assert closed == (
        "#7012 title 7012 : closed as a duplicate on 2026-12-17 . Suggested as a duplicate of #7010 (both models "
        "agreed). #7081 title 7081 : closed as a duplicate on 2026-12-16 . Suggested as a duplicate of #7080 (not "
        "yet checked by a second model). #7090 title 7090 : closed. Suggested as fixed (both models agreed).")
    assert build_site.ICONS["closed"] in section(html, "closed")
    assert "7090" not in section(html, "fixed") and "7081" not in section(html, "unchecked")


def test_an_issue_in_several_records_is_closed(tmp_path):
    # An unchecked duplicate, an agreed closure as fixed and a disputed one all name 7100, which is closed: one row
    # gives each distinct suggestion, in file order, whatever comes first.
    records = [record(1, "duplicate", [7100], status="unchecked", keep=7101), record(2, "fixed", [7100]),
               record(3, "fixed", [7100], status="disputed", keep_open=[7100]), record(4, "fixed", [7100, 7102],
                                                                                       status="unchecked")]
    data = {"fetched": "2026-12-17T10:00:00Z", "7100": {"title": "t", "state": "closed", "reason": "completed",
                                                        "closed": "2026-12-17T08:00:00Z"},
            "7101": {"title": "u", "state": "open"}, "7102": {"title": "v", "state": "open"}}
    html = read(build(tmp_path, data, records), "index.html")
    closed = section(html, "closed")
    assert closed.count("<li>") == 1
    assert text(closed).endswith(
        "#7100 t : closed as completed on 2026-12-17 . Suggested as a duplicate of #7101 (not yet checked by a "
        "second model); suggested as fixed (both models agreed); suggested as fixed (the second model did not "
        "agree); suggested as fixed (not yet checked by a second model).")
    # The unchecked record with 7102 still open; its action is said.
    assert "Suggested closing as fixed." in text(item(html, "s4")) and "Already closed: #7100" in text(item(html, "s4"))


def test_a_record_naming_a_pull_request_is_left_out(tmp_path, capsys):
    records = [record(1, "fixed", [7200]), record(2, "duplicate", [7210], keep=7211), record(3, "fixed", [7220]),
               record(4, "fixed", [7230], status="disputed", keep_open=[7230])]
    data = {"fetched": "2026-12-17T10:00:00Z", "7200": {"title": "a pull request", "state": "open", "type": "pull"},
            "7211": {"title": "a closed pull request", "state": "closed", "type": "pull"}}
    data |= {str(n): {"title": f"title {n}", "state": "open", "type": "issue"} for n in (7210, 7220, 7230)}
    out = build(tmp_path, data, records)
    html = read(out, "index.html")
    assert '<p class="count"><b>1 issue</b> in <b>1 suggestion</b>.</p>' in html
    for n in (7200, 7210, 7211):
        assert f"#{n}" not in html, n
    assert "#7220" in section(html, "fixed") and "#7230" in section(html, "not-agreed")
    root = tmp_path / "cat"
    assert Catalogue(root, data).suggestion_problems == [
        "suggestions.jsonl: record 1 left out: close names pull request 7200",
        "suggestions.jsonl: record 2 left out: keep names pull request 7211"]
    titles = tmp_path / "titles.json"
    titles.write_text(json.dumps(data))
    assert build_site.main(["--root", str(root), "--out", str(tmp_path / "site2"), "--titles", str(titles)]) == 0
    assert capsys.readouterr().err.splitlines() == Catalogue(root, data).suggestion_problems


def test_several_issues_without_a_state(tmp_path):
    data = {"fetched": "2026-12-17T10:00:00Z", "7300": {"title": "t", "state": "open"}}
    html = read(build(tmp_path, data, [record(1, "duplicate", [7300, 7301], keep=7302)]), "index.html")
    assert ("The states of #7301 and #7302 could not be fetched for this build, so they are counted as open and may "
            "already be closed.") in text(html)


def test_without_tracker_data(tmp_path):
    html = read(build(tmp_path), "index.html")
    assert ("The issues' states could not be fetched for this build, so some of these issues may already be "
            "closed.") in html
    # Every issue counts as open: 3 and 10 are suggestions again, and 9 is not checked yet.
    assert '<p class="count"><b>9 issues</b> in <b>7 suggestions</b>.</p>' in html
    sections = ["duplicates", "fixed", "not-a-bug", "unchecked", "not-agreed", "closed"]
    assert re.findall(r'<h2 id="([a-z-]+)">', html) == sections
    assert "<p>None.</p>" in section(html, "closed")
    assert '<a href="https://github.com/sympy/sympy/issues/7012">#7012</a>' in html  # the number alone
    assert 'class="icon open"' not in html


def test_no_suggestions(tmp_path):
    html = read(build(tmp_path, records=[]), "index.html")
    assert '<p class="count"><b>0 issues</b> in <b>0 suggestions</b>.</p>' in html
    assert html.count("<p>None at the moment.</p>") == 4 and "<p>None.</p>" in html


def test_the_page_reads_plainly_and_resolves(tmp_path):
    out = build(tmp_path, tracker())
    html = read(out, "index.html")
    assert Page(html).problems == []
    for link in Page(html).links:
        if not re.match(r"[a-z]+:", link):
            assert (out / link.split("#")[0]).is_file(), link
    # The page's own words use the tracker's words; the records' texts are shown as written.
    for pattern in (r'<p class="said">.*?</p>', r'<span class="said">.*?</span>', r'<p class="before">.*?</p>',
                    r'<details class="why">.*?</details>', r"<script.*?</script>"):
        html = re.sub(pattern, " ", html, flags=re.S)
    for word in INTERNAL:
        assert not re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", text(html).lower()), word
    # No marks, tabs, filters or search on it.
    for name in ('id="q"', 'class="tabs"', "app.js", 'class="marks"'):
        assert name not in read(out, "index.html"), name


def test_old_addresses_of_the_list_go_on_to_it(tmp_path):
    out = build(tmp_path, tracker())
    head = read(out, "index.html").split("</head>")[0]
    assert build_site.REDIRECT in head
    assert build_site.REDIRECT == (
        '<script>if (new URLSearchParams(location.search).has("q") || /^#\\d+$/.test(location.hash)) '
        'location.replace("issues.html" + location.search + location.hash);</script>')
    assert "location.replace" not in read(out, "issues.html")


def test_the_list_moved_and_every_page_points_to_it(tmp_path):
    out = build(tmp_path, tracker())
    issues = read(out, "issues.html")
    assert "<h1>All analysed issues</h1>" in issues and '<script id="data" type="application/json">' in issues
    assert '<a href="shared-causes.html">duplicates and related issues</a>' in issues
    nav = ('<div class="links"><a href="index.html">Suggestions</a><a href="issues.html">All analysed issues</a>'
           '<a href="fixes.html">Fixes</a><a href="about.html">About</a>'
           '<a href="https://github.com/tilorc-bot/root_cause">Repository</a></div>')
    for name in ("index.html", "issues.html", "fixes.html", "about.html", "102.html", "shared-causes.html",
                 "fix-120-add-sign.html", "closable.html"):
        assert nav in read(out, name), name
    # Links that expect the list go to issues.html; index.html is only ever the front page.
    for name in [p for p in PAGES if (out / p).is_file()]:
        for link in Page(read(out, name)).links:
            assert not link.startswith(("index.html?", "index.html#", "./")), (name, link)
    assert 'href="issues.html?q=shares:names"' in read(out, "shared-causes.html")
    assert 'href="issues.html?q=tests:passing+type:confirmed-bug,already-fixed"' in read(out, "closable.html")
