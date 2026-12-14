# 22186: solveset with Ne and fraction is buggy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22186](https://github.com/sympy/sympy/issues/22186) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-09-30 |
| **Updated** | 2021-10-04 |

## Body

```py
x=Symbol('x')
solveset(Ne(1/x, 0), domain=S.Reals)
solveset(Ne(sqrt(1/x), 0), domain=S.Reals)
```
Both output `Reals`, but they should be `Union(Interval.open(-oo, 0), Interval.open(0, oo))` and `Interval.open(0, oo)` respectively.
