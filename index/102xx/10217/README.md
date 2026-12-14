# 10217: solveset doesn't solve some nested expessions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10217](https://github.com/sympy/sympy/issues/10217) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2015-12-09 |
| **Updated** | 2026-12-11 |

## Body

``` python
>>> eq=cos((sin(x)+1))-1
>>> solve(eq)
[-pi/2, 3*pi/2]
>>> solveset(eq,domain=S.Reals)
ConditionSet(x, Eq(cos(sin(x) + 1) - 1, 0), (-oo, oo))
```

