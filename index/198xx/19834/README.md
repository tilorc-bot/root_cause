# 19834: Abs sum hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19834](https://github.com/sympy/sympy/issues/19834) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2020-07-24 |
| **Updated** | 2021-10-04 |

## Body

`Sum(1/Abs(x+9), (x, 7, oo)).n()` hangs.
