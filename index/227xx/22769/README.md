# 22769: Normalize symbol names

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22769](https://github.com/sympy/sympy/issues/22769) |
| **State** | open |
| **Labels** | `Needs Decision` |
| **Opened** | 2021-12-31 |
| **Updated** | 2021-12-31 |

## Body

Possibly, it is a good idea to normalize symbol names, because `Symbol('a1')==Symbol('a_1')` and `Symbol('a_1')==Symbol('a_{1}')` are both `False` but their representation in latex is same.
