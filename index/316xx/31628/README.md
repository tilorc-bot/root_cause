# 31628: update agents.md

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31628](https://github.com/sympy/sympy/issues/31628) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2026-12-08 |
| **Updated** | 2026-12-09 |

## Body

Perhaps the following would help new PRs to conform more to the PR guidance link that is part of the PR template:

```
## Before opening or updating a pull request

1. Read `.github/PULL_REQUEST_TEMPLATE.md`.
2. Read `doc/src/contributing/pull-request-guidelines.rst`.
3. Read `doc/src/contributing/ai-generated-code-policy.rst`.
4. Preserve every heading in the PR template.
5. Do not include issue numbers in the PR title.
6. Require the contributor to write the PR description.
7. Verify that AI usage is properly disclosed.
8. Do not open the PR until these requirements are satisfied.
```

In addition, could we get the bot to enforce "no issue number in title" and "all headings retained"?

<details>
<summary>Potential diff to make this change</summary>

````diff
diff --git a/sympy_bot/pr_template.py b/sympy_bot/pr_template.py
index 662c99a..9687ed7 100644
--- a/sympy_bot/pr_template.py
+++ b/sympy_bot/pr_template.py
@@ -1,11 +1,11 @@
 """
-Check that a pull request description follows the SymPy pull request template.
-
-Only the AI generation disclosure is checked. It is found by its heading alone,
-so this does not depend on the HTML comments in the template.
+Check that a pull request follows the SymPy pull request template.
 """
 import re
 
+PR_TEMPLATE_FILE = ".github/PULL_REQUEST_TEMPLATE.md"
+PR_GUIDELINES_URL = "https://docs.sympy.org/dev/contributing/pull-request-guidelines.html"
+
 AI_DISCLOSURE_HEADING = "#### AI Generation Disclosure"
 AI_POLICY_URL = "https://docs.sympy.org/dev/contributing/ai-generated-code-policy.html"
 
@@ -21,6 +21,35 @@ or `NO AI USE` if no AI was used. See the [policy on AI generated \
 code]({AI_POLICY_URL})."""
 
 
+def _get_headings(text):
+    """Yield template-style Markdown headings outside comments and code fences."""
+    fence = None
+    for line in _COMMENT_RE.sub('', text or '').splitlines():
+        match = re.match(r' {0,3}(`{3,}|~{3,})(.*)$', line)
+        if match:
+            marker, rest = match.groups()
+            if fence is None:
+                fence = marker
+            elif marker.startswith(fence) and not rest.strip():
+                fence = None
+        elif fence is None and re.match(r'^#{1,6}[ \t]+\S', line):
+            yield line.rstrip()
+
+
+def check_pr_template(title, pr_desc, template):
+    """Check the title and that every heading in the template is present."""
+    messages = []
+    if re.search(r'#\d+\b|\bissue\s+\d+\b|/issues/\d+\b', title, re.I):
+        messages.append("* Move the issue number from the title to the pull request description.")
+
+    headings = set(_get_headings(pr_desc))
+    for heading in _get_headings(template):
+        if heading not in headings:
+            messages.append(f"* Missing template heading: `{heading}`.")
+
+    return not messages, '\n'.join(messages)
+
+
 def check_ai_disclosure(pr_desc):
     """
     Check that ``pr_desc`` has a non-empty AI generation disclosure section.
diff --git a/sympy_bot/tests/test_pr_template.py b/sympy_bot/tests/test_pr_template.py
index 5e33d7d..38e7655 100644
--- a/sympy_bot/tests/test_pr_template.py
+++ b/sympy_bot/tests/test_pr_template.py
@@ -1,7 +1,7 @@
 from pytest import mark
 parametrize = mark.parametrize
 
-from ..pr_template import check_ai_disclosure
+from ..pr_template import check_ai_disclosure, check_pr_template
 
 # The instructions in the template, as HTML comments
 COMMENTED_TEMPLATE = """\
@@ -120,3 +120,25 @@ def test_disclosure_missing(desc):
 def test_only_the_ai_disclosure_is_checked():
     desc = "#### AI Generation Disclosure\n\nNO AI USE\n"
     assert check_ai_disclosure(desc) == (True, '')
+
+
+@parametrize('title', ['Fix #30374', '[Issue #30374] Fix integral',
+                      'Fix issue 30374', 'Fix https://github.com/sympy/sympy/issues/30374'])
+def test_issue_number_in_title(title):
+    template = "#### First section"
+    status, message = check_pr_template(title, template, template)
+    assert not status
+    assert "issue number" in message
+
+
+@line_endings
+def test_required_headings(line_ending):
+    template = "#### First section\n\n#### New section"
+    body = template.replace('\n', line_ending)
+    assert check_pr_template("Fix integration in 2 variables", body, template) == (True, '')
+    for body in ("#### First section",
+                 "#### First section\n<!--\n#### New section\n-->",
+                 "#### First section\n```md\n#### New section\n```"):
+        status, message = check_pr_template("Fix integration", body, template)
+        assert not status
+        assert "#### New section" in message
diff --git a/sympy_bot/tests/test_webapp.py b/sympy_bot/tests/test_webapp.py
index 3643fd0..e56c3e7 100644
--- a/sympy_bot/tests/test_webapp.py
+++ b/sympy_bot/tests/test_webapp.py
@@ -94,6 +94,9 @@ class FakeGH:
 
     async def getitem(self, url):
         self.getitem_urls.append(url)
+        if url == template_url and url not in self._getitem_return:
+            # Other webapp tests use a minimal template.
+            return {'content': base64.b64encode(b'#### AI Generation Disclosure\n')}
         return self._getitem_return[url]
 
     async def getiter(self, url):
@@ -128,6 +131,7 @@ def _assert_gh_is_empty(gh):
     assert gh.delete_urls == []
 
 def _event(data):
+    data['pull_request'].setdefault('title', 'Fix a bug')
     return sansio.Event(data, event='pull_request', delivery_id='1')
 
 version = '1.2.1'
@@ -135,6 +139,7 @@ release_notes_file = 'Release-Notes-for-1.2.1.md'
 comments_url = 'https://api.github.com/repos/sympy/sympy/pulls/1/comments'
 commits_url = 'https://api.github.com/repos/sympy/sympy/pulls/1/commits'
 contents_url = 'https://api.github.com/repos/sympy/sympy/contents/{+path}'
+template_url = contents_url.replace('{+path}', '.github/PULL_REQUEST_TEMPLATE.md')
 sha = 'a109f824f4cb2b1dd97cf832f329d59da00d609a'
 commit_url_template = 'https://api.github.com/repos/sympy/sympy/commits/{sha}'
 commit_url = commit_url_template.format(sha=sha)
@@ -377,7 +382,7 @@ async def test_status_good_new_comment(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -538,7 +543,7 @@ async def test_status_good_existing_comment(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     # Statuses data
     assert post_data == [{
@@ -696,7 +701,7 @@ async def test_closed_with_merging(mocker, action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter), getiter_urls
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     # Statuses data
     assert post_data == [{
@@ -866,7 +871,7 @@ async def test_closed_with_merging_no_entry(mocker, action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter), getiter_urls
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     # Statuses data
     assert post_data == [{
@@ -1031,7 +1036,7 @@ async def test_closed_with_merging_update_wiki_error(mocker, action, exception):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter), getiter_urls
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url, comments_url, statuses_url]
     # Statuses data
     assert len(post_data) == 3
@@ -1213,7 +1218,7 @@ async def test_closed_with_merging_bad_status_error(mocker, action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter), getiter_urls
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url, comments_url, statuses_url]
     # Statuses data
     assert len(post_data) == 3
@@ -1377,7 +1382,7 @@ async def test_status_bad_new_comment(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -1536,7 +1541,7 @@ async def test_status_bad_existing_comment(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     # Statuses data
     assert post_data == [{
@@ -1829,7 +1834,7 @@ async def test_header_in_message(action):
 
     # The rest is already tested in test_status_good_new_comment
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -1984,7 +1989,7 @@ async def test_bad_version_file(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -2132,7 +2137,7 @@ async def test_no_user_logins_in_commits(action, include_extra):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -2285,7 +2290,7 @@ async def test_status_good_new_comment_other_base(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [comments_url, statuses_url]
     assert len(post_data) == 2
     # Comments data
@@ -2526,7 +2531,7 @@ async def test_added_deleted_new_comment(action):
 
     # The rest is already tested in test_status_good_new_comment
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url, comments_url]
     assert patch_urls == [existing_comment_url]
     assert len(post_data) == 2
@@ -2774,7 +2779,7 @@ async def test_added_deleted_existing_comment(action):
     patch_data = gh.patch_data
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     assert patch_urls == list(patch)
     assert len(post_data) == 1
@@ -2931,7 +2936,7 @@ async def test_added_deleted_remove_existing_comment(action):
     delete_urls = gh.delete_urls
 
     assert set(getiter_urls) == set(getiter)
-    assert set(getitem_urls) == set(getitem)
+    assert set(getitem_urls) == set(getitem) | {template_url}
     assert post_urls == [statuses_url]
     assert patch_urls == list(patch)
     assert delete_urls == list(delete)
@@ -3336,3 +3341,44 @@ async def test_release_notes_file_from_tags():
 
     assert "https://github.com/sympy/sympy/wiki/Release-Notes-for-1.15." in gh.post_data[0]['body']
     assert gh.post_data[1]['state'] == 'success'
+
+
+@parametrize('title,body,expected', [
+    ('Fix a bug', valid_PR_description, ['#### New section']),
+    ('Fix #1234', valid_PR_description + "\n#### New section\n", ['issue number']),
+    ('Fix #1234', valid_PR_description, ['#### New section', 'issue number']),
+    ('Fix a bug', valid_PR_description + "\n#### New section\n", []),
+])
+async def test_pr_format(title, body, expected):
+    event = _ai_disclosure_event(body=body)
+    event.data['pull_request']['title'] = title
+    gh = _ai_disclosure_gh()
+    template = b'#### AI Generation Disclosure\n\n#### New section\n'
+    gh._getitem_return[template_url] = {'content': base64.b64encode(template)}
+
+    status, _, changelogs, _, _ = await pull_request_comment_release_notes(event, gh)
+
+    # Format violations must not stop the release notes from being recorded.
+    assert status and changelogs
+    assert template_url in gh.getitem_urls
+    assert _status(gh)['state'] == ('failure' if expected else 'success')
+    for message in expected:
+        assert message in gh.post_data[0]['body']
+
+
+async def test_pr_template_unavailable():
+    event = _ai_disclosure_event(body=valid_PR_description)
+    gh = _ai_disclosure_gh()
+    getitem = gh.getitem
+
+    async def getitem_or_404(url):
+        if url == template_url:
+            raise BadRequest(http.HTTPStatus.NOT_FOUND)
+        return await getitem(url)
+
+    gh.getitem = getitem_or_404
+    status, _, changelogs, _, _ = await pull_request_comment_release_notes(event, gh)
+
+    assert status and changelogs
+    assert _status(gh)['state'] == 'failure'
+    assert "Could not retrieve the PR template" in gh.post_data[0]['body']
diff --git a/sympy_bot/webapp.py b/sympy_bot/webapp.py
index 4d1bd80..baa4fc6 100644
--- a/sympy_bot/webapp.py
+++ b/sympy_bot/webapp.py
@@ -14,7 +14,8 @@ from .changelog import (get_changelog, update_release_notes,
                         get_release_notes_filename, BEGIN_RELEASE_NOTES,
                         END_RELEASE_NOTES, STATIC_VERSION_RE,
                         sort_tag_versions, get_version_from_tag)
-from .pr_template import check_ai_disclosure
+from .pr_template import (check_ai_disclosure, check_pr_template,
+                          PR_TEMPLATE_FILE, PR_GUIDELINES_URL)
 from .update_wiki import update_wiki
 
 router = routing.Router()
@@ -110,12 +111,22 @@ async def pull_request_comment_release_notes(event, gh):
             if "release notes entry" in comment['body']:
                 existing_comment_release_notes = comment
 
-    status, message, changelogs = get_changelog(event.data['pull_request']['body'])
+    pr = event.data['pull_request']
+    body = pr['body'] or ''
+    status, message, changelogs = get_changelog(body)
 
-    # The AI disclosure is reported in the same status and comment as the
-    # release notes, but does not affect the returned status, so that the
-    # release notes are still added to the wiki.
-    ai_disclosure_status, ai_disclosure_message = check_ai_disclosure(event.data['pull_request']['body'])
+    # PR format and disclosure failures must not prevent the release notes
+    # from being added to the wiki if the PR is merged.
+    ai_disclosure_status, ai_disclosure_message = check_ai_disclosure(body)
+    template_url = pr['base']['repo']['contents_url'].replace('{+path}', PR_TEMPLATE_FILE)
+    try:
+        template_file = await gh.getitem(template_url)
+    except BadRequest:
+        template_status = False
+        template_message = "* Could not retrieve the PR template. Please report this to the SymPy bot maintainers."
+    else:
+        template = base64.b64decode(template_file['content']).decode('utf-8')
+        template_status, template_message = check_pr_template(pr['title'], body, template)
 
     if status and header_in_message:
         status = False
@@ -166,10 +177,17 @@ There was an error processing the release notes, which most likely indicates a b
                 message += f'\n\nHere is what the release notes will look like:\n{updated_fake_release_notes}\n\nThis will be added to {release_notes_url}.'
 
     release_notes_message = f"""\
-{emoji_status[status] if status and ai_disclosure_status else ''}
+{emoji_status[status] if status and ai_disclosure_status and template_status else ''}
 
 Hi, I am the [SymPy bot](https://github.com/sympy/sympy-bot). I'm here to help you write a release notes entry. Please read the [guide on how to write release notes](https://github.com/sympy/sympy/wiki/Writing-Release-Notes).
 
+"""
+    if not template_status:
+        release_notes_message += f"""\
+{emoji_status[False]} The pull request format check did not pass. See the [pull request guidelines]({PR_GUIDELINES_URL}).
+
+{template_message}
+
 """
     if not ai_disclosure_status:
         release_notes_message += f"""\
@@ -187,7 +205,7 @@ Hi, I am the [SymPy bot](https://github.com/sympy/sympy-bot). I'm here to help y
 
 <details><summary>Click here to see the pull request description that was parsed.</summary>
 
-{textwrap.indent(event.data['pull_request']['body'], '    ')}
+{textwrap.indent(body, '    ')}
 
 </details><p>
 """
@@ -200,6 +218,9 @@ Hi, I am the [SymPy bot](https://github.com/sympy/sympy-bot). I'm here to help y
     if not ai_disclosure_status and gh_status == 'success':
         gh_status = 'failure'
         status_message = "The AI disclosure check failed"
+    if not template_status and gh_status == 'success':
+        gh_status = 'failure'
+        status_message = "The pull request format check failed"
 
     statuses_url = event.data['pull_request']['statuses_url']
     await gh.post(statuses_url, data=dict(
````

</details>

For #31624, the modified checker reports:
- Move the issue number from the title to the pull request description.
- Missing template heading: #### References to other Issues or PRs.
- Missing template heading: #### Brief description of what is fixed or changed.
- Missing template heading: #### Other comments.
- Missing template heading: #### Release Notes.
