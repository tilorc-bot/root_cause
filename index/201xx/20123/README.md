# 20123: Faster invertability check

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20123](https://github.com/sympy/sympy/issues/20123) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-09-21 |
| **Updated** | 2020-09-23 |

## Body

Currently the invertability check is done by calculating determinant. But in https://github.com/sympy/sympy/pull/18647 we came to know that in inverse using LU decomposition we can check invertability while computing inverse. Perhaps similar thing can be followed in other methods. or invertability check can be done via check rank of rows/columns instead of calculating determinant
