# 11047: Solve misses solution with 1/ln(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11047](https://github.com/sympy/sympy/issues/11047) |
| **State** | open |
| **Labels** | `Needs Decision`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2016-04-24 |
| **Updated** | 2020-03-13 |

## Body

```
>>> solve(1/ln(x),x)
[] #should be [0]

>>> solveset(1/ln(x),x)
EmptySet() #should be {0}

>>> 1/ln(0)
0
```

