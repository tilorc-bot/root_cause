# 12527: solveset mishandles domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12527](https://github.com/sympy/sympy/issues/12527) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2017-04-11 |
| **Updated** | 2023-12-11 |

## Body

Giving an explicit domain gives no solution:
```
>>> solveset(1/tan(x),x,Interval(1,10))
EmptySet()
```

whereas giving no domain and intersecting the result gives solutions

```
>>> solveset(1/tan(x),x).intersect(Interval(1,10))
{pi/2, 3*pi/2, 5*pi/2}
```

