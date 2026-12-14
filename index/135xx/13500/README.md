# 13500: Holonomic module should use Poly instead of lower level objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13500](https://github.com/sympy/sympy/issues/13500) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2017-10-20 |
| **Updated** | 2017-10-21 |

## Body

The problem is that the lower level polys objects do not handle automatic domain creation. So if you want to add a new symbolic term, it's not easy (the easiest way is to create a Poly, then use the `.rep`). 

See discussion at https://github.com/sympy/sympy/issues/12955 and https://github.com/sympy/sympy/pull/12989.
