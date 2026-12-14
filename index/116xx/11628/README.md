# 11628: Option in Travis to run only the docstring tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11628](https://github.com/sympy/sympy/issues/11628) |
| **State** | open |
| **Labels** | `Travis` |
| **Opened** | 2016-09-19 |
| **Updated** | 2019-03-13 |

## Body

If a PR affects only docstrings (modifications, typos, etc), you can just run `bin/doctest` locally. But Travis runs all the tests. 

It would be really nice if we could somehow flag these PRs on github, so Travis can handle them differently. 

