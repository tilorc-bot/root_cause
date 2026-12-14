# 29646: Close inactive PRs automatically

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29646](https://github.com/sympy/sympy/issues/29646) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-04 |
| **Updated** | 2026-05-03 |

## Body

Sympy has more than 1000 PR opened. I have checked, and I can see that the PR from 2012 is still open.
I think many PR are inactive for months. It will be difficult to manually track and close the PR.

I will suggest to add a work flow that uses actions/stale  that automatically tag inactive PR with stale label and warn author
and closes automatically if no response.

How many days of inactivity we mark as stale and warns author ?
After warning how many days we should wait to close PR if no response from user ?

see https://github.com/actions/stale
