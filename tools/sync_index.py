#!/usr/bin/env python3
"""Fetch SymPy issue metadata from the GitHub API and write index records.

Deterministic, no LLM. Writes only the machine-owned files

    index/<shard>/<number>/issue.json   metadata, including the body
    index/<shard>/<number>/README.md    the same, rendered for browsing

and never touches catalogue/ or clusters/. Re-running overwrites the two
files with the current upstream state, so a sync never conflicts with
LLM- or human-written files.

Usage:
    tools/sync_index.py --issue 31760 [--issue N ...]   one or more issues
    tools/sync_index.py --all-open                       every open issue (backfill)
    tools/sync_index.py --list-missing                   print open issues that the index
                                                         lacks or records as closed

--list-missing walks every open issue (about 50 API pages), so it also finds
issues below the newest indexed number that were never indexed or have been
reopened since, not only issues newer than the newest one.

A token in GITHUB_TOKEN or GH_TOKEN is used if set (read-only access is enough).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rclib.common import ISSUE_URL, dump_json, index_dir, iter_index_dirs  # noqa: E402

API = "https://api.github.com/repos/sympy/sympy"
ROOT = Path(__file__).resolve().parent.parent


def _get(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "root_cause-sync",
               "X-GitHub-Api-Version": "2022-11-28"}
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return json.load(r), r.headers.get("Link", "")
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 502, 503) and attempt < 4:
                time.sleep(10 * (attempt + 1))
                continue
            raise


def record_of(issue: dict) -> dict:
    """The machine-owned metadata. The issue author is deliberately not stored."""
    return {
        "number": issue["number"],
        "title": issue["title"],
        "state": issue["state"],
        "state_reason": issue.get("state_reason"),
        "labels": sorted(l["name"] for l in issue.get("labels", [])),
        "created_at": issue["created_at"],
        "updated_at": issue["updated_at"],
        "closed_at": issue.get("closed_at"),
        "comments": issue.get("comments", 0),
        "url": ISSUE_URL.format(n=issue["number"]),
        "body": (issue.get("body") or "").replace("\r\n", "\n"),
    }


def render(rec: dict) -> str:
    labels = ", ".join(f"`{l}`" for l in rec["labels"]) or "none"
    closed = f" (closed {rec['closed_at'][:10]})" if rec["closed_at"] else ""
    return (
        f"# {rec['number']}: {rec['title']}\n\n"
        "> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search\n"
        "> material and makes no claim about the issue. Do not edit: the next sync overwrites it.\n\n"
        "| | |\n| --- | --- |\n"
        f"| **Issue** | [sympy/sympy#{rec['number']}]({rec['url']}) |\n"
        f"| **State** | {rec['state']}{closed} |\n"
        f"| **Labels** | {labels} |\n"
        f"| **Opened** | {rec['created_at'][:10]} |\n"
        f"| **Updated** | {rec['updated_at'][:10]} |\n\n"
        "## Body\n\n"
        f"{rec['body']}\n"
    )


def write(issue: dict) -> bool:
    rec = record_of(issue)
    d = index_dir(ROOT, rec["number"])
    old = d / "issue.json"
    before = old.read_text(encoding="utf-8") if old.exists() else None
    dump_json(rec, old)
    (d / "README.md").write_text(render(rec), encoding="utf-8", newline="\n")
    return before != old.read_text(encoding="utf-8")


def fetch_one(n: int) -> dict:
    issue, _ = _get(f"{API}/issues/{n}")
    if "pull_request" in issue:
        raise SystemExit(f"{n} is a pull request, not an issue")
    return issue


def iter_open():
    url = f"{API}/issues?state=open&per_page=100&sort=created&direction=desc"
    while url:
        page, link = _get(url)
        for it in page:
            if "pull_request" not in it:
                yield it
        url = None
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part[part.index("<") + 1: part.index(">")]


def indexed_states() -> dict[int, str]:
    out = {}
    for d in iter_index_dirs(ROOT):
        try:
            out[int(d.name)] = json.loads((d / "issue.json").read_text(encoding="utf-8")).get("state", "")
        except (OSError, ValueError):
            out[int(d.name)] = ""
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--issue", type=int, action="append")
    g.add_argument("--all-open", action="store_true")
    g.add_argument("--list-missing", action="store_true")
    a = ap.parse_args(argv)
    if a.list_missing:
        known = indexed_states()
        for it in iter_open():
            if known.get(it["number"]) != "open":
                print(it["number"])
        return
    if a.all_open:
        n = changed = 0
        for it in iter_open():
            changed += write(it)
            n += 1
        print(f"wrote {n} open issues ({changed} changed)", file=sys.stderr)
        return
    for num in a.issue:
        print(f"{num}: {'changed' if write(fetch_one(num)) else 'unchanged'}", file=sys.stderr)


if __name__ == "__main__":
    main()
