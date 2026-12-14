# 25466: tags not being merged into master

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25466](https://github.com/sympy/sympy/issues/25466) |
| **State** | open |
| **Labels** | `Releasing` |
| **Opened** | 2023-08-02 |
| **Updated** | 2023-08-07 |

## Body

It appears that ever since SymPy 1.7, the release tags haven't been merged into `master`. I think we should continue to this, and look into retroactively merging the existing tags. Not having them in there breaks things like `git describe`. 
