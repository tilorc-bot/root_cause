#!/usr/bin/env python3
"""Fetch the tracker data of the catalogue's issues from GitHub, for build_site.py --titles.

    GITHUB_TOKEN=... python fetch_issues.py OUT [--root DIR]

Asks the GitHub GraphQL API (100 numbers per request) about every issue that
has an entry folder or is named in an entry's cause.json (same_cause_as, or candidates in format 3), and
every number an entry's reason cites (an issue or a pull request), and every
issue named in suggestions.jsonl (to close, to keep, or kept open), and writes
to OUT a JSON object mapping each number to

    {"type": "issue" or "pull", "title": ..., "state": "open" or "closed", "created": "YYYY-MM-DDTHH:MM:SSZ",
     "closed": "YYYY-MM-DDTHH:MM:SSZ" or null, "reason": "completed", "not_planned", "duplicate", ... or null,
     "labels": [{"name": ..., "color": "rrggbb"}, ...], "comments": <count>,
     "prs": [{"number": ..., "state": "open", "closed" or "merged"}, ...]}

where "reason" is why an issue was closed (the tracker's state reason; null for
a pull request), and "prs" are the pull requests linked to the issue as
closing it (a merged pull request counts as closed for "state"). No authors, assignees or
milestones. Issues the API does not return are left out. The key "fetched"
holds when the data was fetched (UTC, "YYYY-MM-DDTHH:MM:SSZ"), only when the
API returned any. This is public
data; any token that can read public data will do. (fetch_titles.py is the
old name of this tool.)

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com/graphql"


FIELDS = "title state createdAt closedAt comments { totalCount } labels(first: 30) { nodes { name color } }"
ISSUE_FIELDS = (FIELDS + " stateReason closedByPullRequestsReferences(first: 30, includeClosedPrs: true) "
                "{ nodes { number state } }")


def issue_data(value):
    """One issue's data from the API's answer, in the form written to OUT."""
    nodes = lambda key: ((value.get(key) or {}).get("nodes") or [])  # noqa: E731
    return {"type": "pull" if value.get("__typename") == "PullRequest" else "issue",
            "title": value["title"], "state": "open" if value.get("state") == "OPEN" else "closed",
            "created": value.get("createdAt"), "closed": value.get("closedAt"),
            "reason": value["stateReason"].lower() if isinstance(value.get("stateReason"), str) else None,
            "labels": [{"name": n["name"], "color": n.get("color")} for n in nodes("labels")],
            "comments": (value.get("comments") or {}).get("totalCount"),
            "prs": [{"number": n["number"], "state": str(n.get("state", "")).lower()}
                    for n in nodes("closedByPullRequestsReferences")]}


def fetch(numbers, token):
    titles = {}
    for start in range(0, len(numbers), 100):
        chunk = numbers[start:start + 100]
        fields = " ".join(f"i{n}: issueOrPullRequest(number: {n}) {{ __typename ... on Issue {{ {ISSUE_FIELDS} }} "
                          f"... on PullRequest {{ {FIELDS} }} }}" for n in chunk)
        query = f'{{ repository(owner: "sympy", name: "sympy") {{ {fields} }} }}'
        request = urllib.request.Request(API, data=json.dumps({"query": query}).encode(),
                                         headers={"Authorization": f"bearer {token}"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response).get("data") or {}
        for key, value in (data.get("repository") or {}).items():
            if value and isinstance(value.get("title"), str):
                titles[key[1:]] = issue_data(value)
    return titles


def issues(root):
    """The issues with an entry folder, the issues named in the entries' same_cause_as or candidates, the
    numbers their reasons cite, read as the site reads them, and the issues named in suggestions.jsonl."""
    from build_site import citations
    from check_suggestions import named_issues
    entries = Path(root) / "entries"
    numbers = set()
    for folder in (entries.iterdir() if entries.is_dir() else []):
        if folder.is_dir() and folder.name.isdigit():
            numbers.add(int(folder.name))
            cause = folder / "cause.json"
            if cause.is_file():
                data = json.loads(cause.read_text(encoding="utf-8"))
                numbers |= {c["issue"] for c in data.get("same_cause_as", data.get("candidates", []))}
            triage = folder / "triage.json"
            if triage.is_file():
                reason = json.loads(triage.read_text(encoding="utf-8")).get("reason", "")
                numbers |= {n for n, _, _, _ in citations(reason, int(folder.name), 9_999_999)}
    suggestions = Path(root) / "suggestions.jsonl"
    for line in (suggestions.read_text(encoding="utf-8").splitlines() if suggestions.is_file() else []):
        try:
            record = json.loads(line)
        except ValueError:
            continue  # tools/check_suggestions.py reports it
        if isinstance(record, dict):
            numbers |= named_issues(record)
    return sorted(numbers)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", metavar="OUT", help="the JSON file to write")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    numbers = issues(args.root)
    titles = fetch(numbers, os.environ["GITHUB_TOKEN"]) if numbers else {}
    if titles:  # stamped only when the API returned data (an error answer is empty)
        titles["fetched"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    Path(args.out).write_text(json.dumps(titles, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(titles) - ('fetched' in titles)} of {len(numbers)} issues and pull requests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
