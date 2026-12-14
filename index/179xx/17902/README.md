# 17902: Incomplete solution involving abs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17902](https://github.com/sympy/sympy/issues/17902) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-11-14 |
| **Updated** | 2019-11-17 |

## Body

`solveset(y-abs(y)-x, y, S.Reals)` returns `Intersection(x/2, x<0)`. But there is another solution `x=0, y>=0`. 
