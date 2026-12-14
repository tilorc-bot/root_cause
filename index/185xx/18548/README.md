# 18548: Enable squash merging in the sympy repo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18548](https://github.com/sympy/sympy/issues/18548) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2020-02-02 |
| **Updated** | 2025-12-14 |

## Body

Why is squash merging disabled on the sympy repo?

It can be useful when a PR has commits that are subsequently reverted e.g. #18043.

Currently almost every file in the repo is showing on github as being last modified by a commit in #18488. I think that wouldn't have happened if the PR had been squash merged.

Also I think squash merging means that reviewers can improve the commit messages. For larger diffs with well organised commits and reasonable commit messages I don't think we should squash but a lot of the PRs that get merged probably should be.
