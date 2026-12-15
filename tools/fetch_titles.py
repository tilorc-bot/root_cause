#!/usr/bin/env python3
"""Fetch the titles and states of the catalogue's issues from GitHub, for build_site.py --titles.

    GITHUB_TOKEN=... python fetch_titles.py OUT [--root DIR]

Asks the GitHub GraphQL API (100 issues per request) about every issue that
has an entry folder or is named in an entry's cause.json (same_cause_as),
and writes to OUT a JSON object mapping each issue number to {"title": ...,
"state": "open" or "closed"} (a merged pull request counts as closed).
Issues the API does not return are left out. This is public data; any
token that can read public data will do.

--root is the catalogue repository (default: the folder above tools/).
"""

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com/graphql"


def fetch(numbers, token):
    titles = {}
    for start in range(0, len(numbers), 100):
        chunk = numbers[start:start + 100]
        fields = " ".join(f"i{n}: issueOrPullRequest(number: {n}) {{ ... on Issue {{ title state }} "
                          f"... on PullRequest {{ title state }} }}" for n in chunk)
        query = f'{{ repository(owner: "sympy", name: "sympy") {{ {fields} }} }}'
        request = urllib.request.Request(API, data=json.dumps({"query": query}).encode(),
                                         headers={"Authorization": f"bearer {token}"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response).get("data") or {}
        for key, value in (data.get("repository") or {}).items():
            if value and isinstance(value.get("title"), str):
                state = "open" if value.get("state") == "OPEN" else "closed"
                titles[key[1:]] = {"title": value["title"], "state": state}
    return titles


def issues(root):
    """The issues with an entry folder, and the issues named in the entries' same_cause_as."""
    entries = Path(root) / "entries"
    numbers = set()
    for folder in (entries.iterdir() if entries.is_dir() else []):
        if folder.is_dir() and folder.name.isdigit():
            numbers.add(int(folder.name))
            cause = folder / "cause.json"
            if cause.is_file():
                numbers |= {c["issue"] for c in json.loads(cause.read_text(encoding="utf-8"))["same_cause_as"]}
    return sorted(numbers)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", metavar="OUT", help="the JSON file to write")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    numbers = issues(args.root)
    titles = fetch(numbers, os.environ["GITHUB_TOKEN"]) if numbers else {}
    Path(args.out).write_text(json.dumps(titles, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(titles)} of {len(numbers)} issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
