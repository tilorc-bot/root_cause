# 11657: Solve: request symbol + multiples var + eqs + ineq return non sense

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11657](https://github.com/sympy/sympy/issues/11657) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, it feels its little strong say non sense, but this don't have it, when we have this conditions the system don't is solved and returns the same value to all requested vars:

```
>>> solve([Eq(x+y,0), Eq(x-y, 0), x>0], x)
And(0 < x, Eq(x, -y), Eq(x, y), x < oo)
>>> solve([Eq(x+y,0), Eq(x-y, 0), x>0], y)
And(0 < x, Eq(y, -x), Eq(y, x), x < oo)
```

Thx. Cya.

