#!/usr/bin/env python3
"""Fetch the titles of the catalogue's issues from GitHub, for build_site.py --titles.

    GITHUB_TOKEN=... python fetch_titles.py OUT [--root DIR]

Asks the GitHub GraphQL API for the title of every issue with an entry
folder (100 per request) and writes a JSON object mapping issue numbers to
titles to OUT. Issues the API does not return are left out. Titles are
public; any token that can read public data will do.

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
        fields = " ".join(f"i{n}: issueOrPullRequest(number: {n}) {{ ... on Issue {{ title }} "
                          f"... on PullRequest {{ title }} }}" for n in chunk)
        query = f'{{ repository(owner: "sympy", name: "sympy") {{ {fields} }} }}'
        request = urllib.request.Request(API, data=json.dumps({"query": query}).encode(),
                                         headers={"Authorization": f"bearer {token}"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response).get("data") or {}
        for key, value in (data.get("repository") or {}).items():
            if value and isinstance(value.get("title"), str):
                titles[key[1:]] = value["title"]
    return titles


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", metavar="OUT", help="the JSON file to write")
    parser.add_argument("--root", default=str(ROOT), help="the catalogue repository (default: %(default)s)")
    args = parser.parse_args(argv)
    entries = Path(args.root) / "entries"
    numbers = sorted(int(p.name) for p in entries.iterdir() if p.is_dir() and p.name.isdigit()) \
        if entries.is_dir() else []
    titles = fetch(numbers, os.environ["GITHUB_TOKEN"]) if numbers else {}
    Path(args.out).write_text(json.dumps(titles, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(titles)} of {len(numbers)} titles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
