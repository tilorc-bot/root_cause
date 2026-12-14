# 10255: solving a Relational involving Piecewise fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10255](https://github.com/sympy/sympy/issues/10255) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-12-14 |
| **Updated** | 2022-08-22 |

## Body

``` python
>>> q=Piecewise((1, x < 1), (3, True)) > 1
>>> solve(q,x)
False  <---- should be (x >= 1)
>>> q.subs(x,1)  <-- for example, q is True when x is 1
True
```

