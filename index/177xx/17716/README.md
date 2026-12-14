# 17716: Clean up branches on this repo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17716](https://github.com/sympy/sympy/issues/17716) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2019-10-09 |
| **Updated** | 2019-10-11 |

## Body

There are a lot of extra branches on this repo. We should clean them up. Pull requests should be done from forks, not from branches on this repo. Unfortunately, in some cases, the branches are created automatically by GitHub, e.g., when you revert a PR. If a branch has an open PR, it won't be possible to switch it to a fork without opening a new PR. If the PR is closed, the branch should be deleted. 
