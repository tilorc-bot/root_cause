# 17579: Solveset doesn't use domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17579](https://github.com/sympy/sympy/issues/17579) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-09-05 |
| **Updated** | 2021-09-08 |

## Body

`solveset(sin(log(x)), x, Interval(0,1, True, False))` returns `e**(pi*n)|n in Z`, but n should be also non-positive.

Looking into source code, I noticed, that there is no check against domain.
