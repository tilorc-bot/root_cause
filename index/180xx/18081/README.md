# 18081: Incorrect result for Intersection; `diophantine` should handle simple cases with no solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18081](https://github.com/sympy/sympy/issues/18081) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-12-19 |
| **Updated** | 2026-12-10 |

## Body

`imageset(Lambda(n, n*log(2)), S.Integers).intersection(S.Integers)` should give {0}, but it doesn't.
