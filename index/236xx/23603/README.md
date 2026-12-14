# 23603: solve() does not use inverse() when there aren't symbolic constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23603](https://github.com/sympy/sympy/issues/23603) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-06-09 |
| **Updated** | 2022-06-09 |

## Body

```py
>>> class f(Function):
...     pass
>>> class g(Function):
...     def inverse(self, argindex=1):
...         return f
>>> solve(g(x) - y, x)
[f(y)]
>>> solve(g(x) - 1, x)
[]
```

The last result should be `[f(1)]`. 
