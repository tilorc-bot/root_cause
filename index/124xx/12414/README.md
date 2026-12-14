# 12414: solve system of equations involving Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12414](https://github.com/sympy/sympy/issues/12414) |
| **State** | open |
| **Labels** | `functions`, `solvers` |
| **Opened** | 2017-03-25 |
| **Updated** | 2020-04-29 |

## Body

Although a single Piecewise can be solved, even if it is part of a larger expression, a system of equations involving Piecewise is not solved:

```
>>> solve((Piecewise((y**2-x+1,x>0),(nan,True)),y-x/2))
[]

But I was expecting the same result as

>>> solve((y**2-x+1,y-x/2))
[{x: 2, y: 1}]
```

So the approach would likely involve returning the union of solutions obtained from all combinations of equations represented with consideration of the constraints of each piece. e.g. for `Piecewise((e1, c1), (e2, c2))` and `Piecewise((E1, C1), (E2, C2))` the union of solutions for `solve((e1, E1))`, `solve((e1, E2))`, `solve((e2, E1))`, and `solve((e2, E2))` that satisfy both original Piecewise equations should be reported.
