# 24110: Proposal how to cleanup and manage open PRs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24110](https://github.com/sympy/sympy/issues/24110) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2022-10-04 |
| **Updated** | 2022-10-21 |

## Body

In LFortran I started marking all PRs that need PR author's response (whether discussion or code) as Draft, and when ready, the PR author clicks the "Ready for review" button. So PRs that are waiting for review are:

https://github.com/lfortran/lfortran/pulls?q=is%3Apr+is%3Aopen+draft%3Afalse

And all other PRs that are waiting for author's response are:

https://github.com/lfortran/lfortran/pulls?q=is%3Apr+is%3Aopen+draft%3Atrue

This seems like a very simple system that solves the problem of having too many PRs and not sure which one the repository maintainers should focus on.
